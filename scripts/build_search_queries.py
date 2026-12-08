#!/usr/bin/env python3
"""Write SEARCH_QUERIES.md from the logged registry search.

Every string, status and record count is read from
data/discovery/native/native_search_log.json, so the file shows exactly what
was submitted on the day of the search and cannot drift from the log.

Usage:
    python scripts/build_search_queries.py
"""

import json
from collections import OrderedDict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LOG = ROOT / 'data/discovery/native/native_search_log.json'
PRISMA = ROOT / 'data/discovery/native/prisma_counts.json'
OUT = ROOT / 'SEARCH_QUERIES.md'

NAMES = OrderedDict([
    ('openalex', 'OpenAlex'),
    ('crossref', 'Crossref (bibliographic field)'),
    ('crossref_title', 'Crossref (title field)'),
    ('arxiv', 'arXiv'),
    ('openaire', 'OpenAIRE'),
    ('pubmed', 'PubMed'),
    ('dblp', 'DBLP'),
    ('semanticscholar', 'Semantic Scholar'),
])
FAILED = {202: 'Failed: anti-bot challenge (HTTP 202)',
          429: 'Failed: too many requests (HTTP 429)'}


def status_of(q):
    return FAILED.get(int(q['http_status']), 'OK')


def log_note(q):
    """The interface's own count, as logged; failure pages are not copied."""
    if status_of(q) != 'OK':
        return None
    parts = [p.strip() for p in q.get('message', '').split(';')]
    parts = [p for p in parts if p and not p.startswith('member_allowlist')]
    return '; '.join(parts) or None


def common_block(strings):
    """Longest shared leading clause, ending just before an ' AND ', or None."""
    first, best, start = strings[0], None, 0
    while True:
        cut = first.find(') AND ', start)
        if cut == -1:
            return best
        head = first[:cut + 1]
        if all(s.startswith(head + ' AND ') for s in strings):
            best = head
        start = cut + 1


def main():
    log = json.loads(LOG.read_text(encoding='utf-8'))
    prisma = json.loads(PRISMA.read_text(encoding='utf-8'))
    queries = log['queries']
    by_source = OrderedDict((k, []) for k in NAMES)
    for q in queries:
        by_source.setdefault(q['source'], []).append(q)

    total = sum(int(q['records_returned'] or 0) for q in queries)
    assert total == log['records_total_with_duplicates'], 'log totals disagree'
    times = sorted(q['executed_utc'] for q in queries)
    day = times[0][:10]
    allow = ', '.join('%s (member %s)' % (name, mid)
                      for mid, name in log['crossref_member_allowlist'].items())

    md = [
        '# Search queries',
        '',
        'This file lists every query of the registry search of the survey '
        '"Reconfigurable Computing for Differential-Drive and Legged Robots: '
        'A Survey of Architectures and Demonstrated Evidence".',
        '',
        '- Executed on %s, between %s and %s UTC.' % (day, times[0][11:16], times[-1][11:16]),
        '- Publication window: %s to %s.' % (log['window']['from'], log['window']['to']),
        '- Crossref queries were restricted to these publishers: %s.' % allow,
        '- The queries returned %d records with duplicates, and %d unique records '
        'remained after duplicate removal.' % (total, prisma['unique']),
        '',
        '"Records returned" counts the records that a query retrieved, before duplicate '
        'removal. Some interfaces rank records by relevance and return only their first '
        'results. The totals that these interfaces report are given as logged, and they '
        'are not Boolean result counts.',
        '',
        '## Summary',
        '',
        '| Interface | Queries | Records returned | Status |',
        '|---|---:|---:|---|',
    ]
    for source, qs in by_source.items():
        if not qs:
            continue
        status = sorted({status_of(q) for q in qs})
        md.append('| %s | %d | %d | %s |' % (
            NAMES.get(source, source), len(qs),
            sum(int(q['records_returned'] or 0) for q in qs), '; '.join(status)))
    md.append('| **Total** | **%d** | **%d** | |' % (len(queries), total))

    for source, qs in by_source.items():
        if not qs:
            continue
        md += ['', '## %s' % NAMES.get(source, source), '']
        block = common_block([q['query'] for q in qs]) if len(qs) > 1 else None
        if block:
            md += ['All %s queries share this block of FPGA terms, followed by '
                   '`AND` and a topic clause:' % NAMES.get(source, source), '',
                   '```text', block, '```', '']
        for q in qs:
            md.append('### %s: %d records' % (q['query_id'], int(q['records_returned'] or 0)))
            md += ['', '```text', q['query'], '```', '']
            details = ['Request: `%s`' % q['request_url']]
            note = log_note(q)
            if note:
                details.append('Logged by the interface: `%s`' % note)
            if status_of(q) != 'OK':
                details.append(status_of(q) + '.')
            md.append('  \n'.join(details))
            md.append('')

    md += ['---', '',
           'Written by `scripts/build_search_queries.py` from '
           '`data/discovery/native/native_search_log.json`. Do not edit this file by hand.', '']
    OUT.write_text('\n'.join(md), encoding='utf-8')
    print('Wrote %s (%d queries)' % (OUT, len(queries)))


if __name__ == '__main__':
    main()
