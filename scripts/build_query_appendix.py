#!/usr/bin/env python3
"""Write the appendix table of search queries from the logged registry search.

Every string, status and record count is read from
data/discovery/native/native_search_log.json, so the appendix shows exactly what
was submitted on the day of the search and cannot drift from the log.

Usage:
    python -X utf8 scripts/build_query_appendix.py
"""

import json
from collections import OrderedDict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LOG = ROOT / 'data/discovery/native/native_search_log.json'
GEN = ROOT / 'output/tables'

NAMES = OrderedDict([
    ('openalex', 'OpenAlex'),
    ('crossref', 'Crossref (bibliographic)'),
    ('crossref_title', 'Crossref (title)'),
    ('arxiv', 'arXiv'),
    ('openaire', 'OpenAIRE'),
    ('pubmed', 'PubMed'),
    ('dblp', 'DBLP'),
    ('semanticscholar', 'Semantic Scholar'),
])
FAILED = {202: 'failed: anti-bot challenge', 429: 'failed: HTTP 429'}


def tex(s):
    # the logged strings hold no backslashes or braces; these are the characters they do use
    for a, b in [('&', r'\&'), ('%', r'\%'), ('_', r'\_'), ('#', r'\#')]:
        s = s.replace(a, b)
    return s


def common_prefix(strings):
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
    by_source = OrderedDict((k, []) for k in NAMES)
    for q in log['queries']:
        by_source.setdefault(q['source'], []).append(q)

    lines = [r'\footnotesize',
             r'\begin{tabularx}{\textwidth}{@{}p{0.17\textwidth}rY@{}}\toprule',
             r'Interface (queries) & Records & Query strings \\ \midrule']
    for source, queries in by_source.items():
        if not queries:
            continue
        name = '%s (%d)' % (NAMES.get(source, source), len(queries))
        statuses = {q['http_status'] for q in queries}
        failed = [FAILED[s] for s in statuses if s in FAILED]
        records = str(sum(q.get('records_returned') or 0 for q in queries))
        strings = [q['query'] for q in queries]
        prefix = common_prefix(strings) if len(strings) > 1 else None
        if prefix:
            body = (r'\texttt{%s} AND one of: ' % tex(prefix)
                    + '; '.join(r'\texttt{%s}' % tex(s[len(prefix) + 5:]) for s in strings))
        else:
            body = '; '.join(r'\texttt{%s}' % tex(s) for s in strings)
        if failed:
            body = r'\emph{%s.} ' % failed[0].capitalize() + body
        lines.append(r'%s & %s & %s \\[2pt]' % (name, records, body))
    lines += [r'\bottomrule\end{tabularx}', r'\normalsize']

    GEN.mkdir(parents=True, exist_ok=True)
    (GEN / 'query_table.tex').write_text('\n'.join(lines) + '\n', encoding='utf-8')
    print('Wrote %s (%d queries from %s)' % (GEN / 'query_table.tex', len(log['queries']),
                                            log['executed_utc']))


if __name__ == '__main__':
    main()
