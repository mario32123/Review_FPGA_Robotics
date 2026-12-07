"""Derive every statistic, table and figure of the expanded review from the merged corpus."""
import csv
import json
import re
from collections import Counter, defaultdict
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'data'
FIG = ROOT / 'output/figures'
GEN = ROOT / 'output/tables'
COLORS = ['#253D5B', '#32818A', '#70A9A1', '#C69B43', '#9586B5', '#ADB8C6']
WEIGHTS = {'hardware': 15, 'timing': 15, 'power': 10, 'baseline': 10, 'reproducibility': 10}
PLATFORM_ORDER = ['Differential drive', 'Quadruped', 'Other legged', 'Other wheeled', 'Transferable']
TASK_ORDER = ['Perception', 'Localization', 'Planning', 'Control', 'Middleware']
LEVELS = [0, 1, 2, 3, 4]

# Display names for the device column. The extracted 'board' field keeps the wording
# found in each report; tables print a short, correctly capitalised name instead of
# cutting that wording at a fixed width (which produced labels such as "Nexys 4 DDR / Art.").
DEVICE_LABELS = {
    'ACU15EG / Zynq UltraScale+ XCZU15EG': 'ACU15EG',
    'Alhambra-II and ULX3S; additional synthesis comparisons on other devices': 'Alhambra-II/ULX3S',
    'Avnet Ultra96 / ZU3EG': 'Ultra96',
    'Cyclone II EP2C70F89618 synthesis target': 'Cyclone II',
    'Cyclone iv': 'Cyclone IV',
    'Cyclone v': 'Cyclone V',
    'DE10-Nano for evolution; DE0-Nano for robot deployment': 'DE10/DE0-Nano',
    'Digilent Zybo Z7-20 / XC7Z020': 'Zybo Z7-20',
    'Host-executed Verilated RTL, ROS 1 / Gazebo': 'Verilated RTL',
    'Kintex-7 XC7K410T': 'Kintex-7',
    'NI sbRIO-9631 / LabVIEW FPGA': 'NI sbRIO-9631',
    'Nexys 4 / Artix-7 XC7A100T-1CSG324C': 'Nexys 4',
    'Nexys 4 DDR / Artix-7 XC7A100T-1CSG324C': 'Nexys 4 DDR',
    'PYNQ-Z2 / Zynq XC7Z020': 'PYNQ-Z2',
    'PYNQ-Z2 / Zynq-7020': 'PYNQ-Z2',
    'Pynq-Z2 / Zynq-7020': 'PYNQ-Z2',
    'Terasic DE1-SoC / Cyclone V 5CSEMA5': 'DE1-SoC',
    'Zynq UltraScale+ XCZU7EV': 'Zynq UltraScale+',
    'Zynq-7000 ap soc': 'Zynq-7000 SoC',
    'Zynq-7000 developmen': 'Zynq-7000',
    'Zynq-7000 series xc7z0': 'Zynq-7000',
    'Zynq-7000 soc zc702 fp': 'ZC702',
    'Zynq-7000 soc zc706 fp': 'ZC706',
    'Zynq-7000 system': 'Zynq-7000',
    'Zynq-7020 fpga': 'Zynq-7020',
    'Zynq-7020 fpga and 65 ': 'Zynq-7020',
}
DEVICE_MAX = 17


def device_label(board):
    """Short device name for the tables; never a string cut in mid-word."""
    b = board or 'NR'
    if b in DEVICE_LABELS:
        return DEVICE_LABELS[b]
    b = re.split(r'[;,]', b)[0].strip()
    for vendor in ('Xilinx ', 'Digilent ', 'Avnet ', 'Terasic '):
        if b.startswith(vendor):
            b = b[len(vendor):]
    return b if len(b) <= DEVICE_MAX else b[:DEVICE_MAX - 1].rstrip() + '.'


# One author appears under three spellings in the publisher metadata ("G", "Vani",
# "Divya Vani"). The tables use the form printed in the reference list.
LABEL_FIXES = {
    'N131': 'Divya Vani et al. (2023)',
    'N002': 'Divya Vani et al. (2023)',
}


def report_label(r):
    return LABEL_FIXES.get(r['id'], r.get('short_label', r['id']))


def tex(s):
    for a, b in [('&', r'\&'), ('%', r'\%'), ('_', r'\_'), ('#', r'\#')]:
        s = str(s).replace(a, b)
    return s


def savefig(fig, name):
    fig.savefig(FIG / (name + '.pdf'), bbox_inches='tight')
    fig.savefig(FIG / (name + '.png'), dpi=220, bbox_inches='tight')
    plt.close(fig)


def norm_task(t):
    return {'Navigation': 'Planning', 'Navigation/planning': 'Planning'}.get(t, t)


def main():
    blob = json.loads((DATA / 'expanded_assessed_studies.json').read_text(encoding='utf-8'))
    rows = blob['records']
    for r in rows:
        r['primary_task'] = norm_task(r['primary_task'])
        r.setdefault('assessment_depth', 'read')

    read = [r for r in rows if r['assessment_depth'] == 'read']
    located = [r for r in rows if r['assessment_depth'] == 'located']
    families = {r['family'] for r in rows}
    physical = [r for r in rows if r['evidence_level'] >= 3]
    target_physical = [r for r in physical if r['platform'] in
                       ('Differential drive', 'Quadruped', 'Other legged')]
    power_measured = [r for r in rows if r.get('gap_flags', {}).get('measured_board_power')]
    public = [r for r in rows if r.get('gap_flags', {}).get('public_implementation')]

    summary = {
        'reports': len(rows),
        'families': len(families),
        'original_corpus': len(rows) - len([r for r in rows if r['corpus'] == 'expansion']),
        'expansion': len([r for r in rows if r['corpus'] == 'expansion']),
        'read_in_full': len(read),
        'located_only': len(located),
        'evidence_counts': {('E%d' % k): v for k, v in
                            sorted(Counter(r['evidence_level'] for r in rows).items())},
        'evidence_counts_read': {('E%d' % k): v for k, v in
                                 sorted(Counter(r['evidence_level'] for r in read).items())},
        'platform_counts': dict(Counter(r['platform'] for r in rows)),
        'task_counts': dict(Counter(r['primary_task'] for r in rows)),
        'physical_reports': len(physical),
        'target_physical_reports': len(target_physical),
        'measured_board_power': len(power_measured),
        'target_physical_with_measured_board_power': len(
            [r for r in target_physical if r.get('gap_flags', {}).get('measured_board_power')]),
        'public_implementation': len(public),
        'families_with_public_implementation': len({r['family'] for r in public}),
        'score_mean_read': round(float(np.mean([r['score'] for r in read])), 2),
        'score_mean_located': round(float(np.mean([r['score'] for r in located])), 2),
        'excluded_at_full_text': len(blob.get('excluded_at_full_text', [])),
        'search_cutoff': '2026-10-16',
        'coverage_statement': 'Registry search of 16 October 2026 plus the earlier structured '
                              'discovery; subscription platform exports were not obtained.',
    }
    (DATA / 'expanded_summary.json').write_text(json.dumps(summary, indent=2), encoding='utf-8')

    # ---------------- supplementary full table
    with (DATA / 'expanded_scores.csv').open('w', encoding='utf-8-sig', newline='') as fh:
        w = csv.writer(fh)
        w.writerow(['id', 'doi', 'title', 'year', 'publisher', 'platform', 'task', 'family',
                    'evidence_level', 'assessment_depth', 'hardware', 'timing', 'power',
                    'baseline', 'reproducibility', 'score', 'board', 'locator'])
        for r in sorted(rows, key=lambda r: (-r['evidence_level'], -r['score'])):
            w.writerow([r['id'], r['doi'], r.get('title', r.get('short_label', '')), r['year'],
                        r['publisher'], r['platform'], r['primary_task'], r['family'],
                        'E%d' % r['evidence_level'], r['assessment_depth'],
                        r['hardware'], r['timing'], r['power'], r['baseline'],
                        r['reproducibility'], r['score'], r.get('board', ''),
                        str(r.get('locator', ''))[:300]])

    # ---------------- counts macros
    GEN.mkdir(parents=True, exist_ok=True)
    macros = {
        'Nreports': summary['reports'], 'Nfamilies': summary['families'],
        'Nread': summary['read_in_full'], 'Nlocated': summary['located_only'],
        'Nphysical': summary['physical_reports'],
        'Ntargetphysical': summary['target_physical_reports'],
        'Npower': summary['measured_board_power'],
        'Npublic': summary['public_implementation'],
        'Nexpansion': summary['expansion'], 'Noriginal': summary['original_corpus'],
        'NEzero': summary['evidence_counts'].get('E0', 0),
        'NEone': summary['evidence_counts'].get('E1', 0),
        'NEtwo': summary['evidence_counts'].get('E2', 0),
        'NEthree': summary['evidence_counts'].get('E3', 0),
        'NEfour': summary['evidence_counts'].get('E4', 0),
        'Ndiff': summary['platform_counts'].get('Differential drive', 0),
        'Nquad': summary['platform_counts'].get('Quadruped', 0),
        'Nlegged': summary['platform_counts'].get('Quadruped', 0)
                   + summary['platform_counts'].get('Other legged', 0),
        'Nwheeled': summary['platform_counts'].get('Other wheeled', 0),
        'Ntransfer': summary['platform_counts'].get('Transferable', 0),
        'Nperception': summary['task_counts'].get('Perception', 0),
        'Nlocalization': summary['task_counts'].get('Localization', 0),
        'Nplanning': summary['task_counts'].get('Planning', 0),
        'Ncontrol': summary['task_counts'].get('Control', 0),
        'Nmiddleware': summary['task_counts'].get('Middleware', 0),
        'Nexcluded': summary['excluded_at_full_text'],
    }
    # device family counts, so the sentence that reports them cannot drift from the data
    def named(word):
        return sum(1 for r in rows if word in (r.get('board') or '').lower())
    macros.update({
        'Nzynq': named('zynq'),
        'Nultrascale': sum(1 for r in rows
                           if any(w in (r.get('board') or '').lower()
                                  for w in ('ultrascale', 'zcu'))),
        'Npynq': named('pynq'), 'Nkintex': named('kintex'), 'Nartix': named('artix'),
        'Ncyclone': named('cyclone'), 'Nkria': named('kria'),
        'Nnodevice': sum(1 for r in rows if (r.get('board') or 'NR') in ('NR', '')),
    })
    # search-flow counts, read from the logged files so the prose never carries a
    # number typed by hand
    prisma = json.loads((DATA / 'discovery/native/prisma_counts.json').read_text(encoding='utf-8'))
    macros.update({
        'Nretrieved': prisma['records_retrieved_with_duplicates'],
        'Nunique': prisma['unique'],
        'Nretained': prisma['retained_total'],
    })
    (GEN / 'counts.tex').write_text(
        '\n'.join(r'\newcommand{\%s}{%s}' % (k, v) for k, v in macros.items()) + '\n',
        encoding='utf-8')

    # ---------------- platform x level table
    lines = [r'\begin{tabular}{@{}lrrrrrr@{}}\toprule',
             r'Platform & E0 & E1 & E2 & E3 & E4 & Total \\ \midrule']
    for p in PLATFORM_ORDER:
        sub = [r for r in rows if r['platform'] == p]
        if not sub:
            continue
        c = Counter(r['evidence_level'] for r in sub)
        lines.append('%s & %s & %d \\\\' % (tex(p), ' & '.join(str(c.get(l, 0)) for l in LEVELS), len(sub)))
    c = Counter(r['evidence_level'] for r in rows)
    lines.append(r'\midrule')
    lines.append('Total & %s & %d \\\\' % (' & '.join(str(c.get(l, 0)) for l in LEVELS), len(rows)))
    lines.append(r'\bottomrule\end{tabular}')
    (GEN / 'platform_table.tex').write_text('\n'.join(lines) + '\n', encoding='utf-8')

    # ---------------- task x level table
    lines = [r'\begin{tabular}{@{}lrrrrrr@{}}\toprule',
             r'Primary function & E0 & E1 & E2 & E3 & E4 & Total \\ \midrule']
    for t in TASK_ORDER:
        sub = [r for r in rows if r['primary_task'] == t]
        if not sub:
            continue
        c = Counter(r['evidence_level'] for r in sub)
        lines.append('%s & %s & %d \\\\' % (tex(t), ' & '.join(str(c.get(l, 0)) for l in LEVELS), len(sub)))
    c = Counter(r['evidence_level'] for r in rows)
    lines.append(r'\midrule')
    lines.append('Total & %s & %d \\\\' % (' & '.join(str(c.get(l, 0)) for l in LEVELS), len(rows)))
    lines.append(r'\bottomrule\end{tabular}')
    (GEN / 'function_table.tex').write_text('\n'.join(lines) + '\n', encoding='utf-8')

    # ---------------- reports with a robot or plant in the loop (E2 and above)
    def short_platform(p):
        # the same label as the platform table, so the stratum has one name everywhere
        return {'Differential drive': 'Diff. drive'}.get(p, p)

    short_device = device_label

    lines = [r'\footnotesize', r'\begin{tabular}{@{}p{0.30\textwidth}lllc@{}}\toprule',
             r'Report & Platform & Function & Device & Level \\ \midrule']
    for r in sorted(physical + [x for x in rows if x['evidence_level'] == 2],
                    key=lambda r: (-r['evidence_level'], r['year'])):
        label = tex(report_label(r))
        lines.append('%s \\cite{%s} & %s & %s & %s & E%d \\\\' % (
            label, r['id'], tex(short_platform(r['platform'])),
            tex(r['primary_task']), tex(short_device(r.get('board'))), r['evidence_level']))
    lines.append(r'\bottomrule\end{tabular}')
    lines.append(r'\normalsize')
    (GEN / 'physical_table.tex').write_text('\n'.join(lines) + '\n', encoding='utf-8')

    # ---------------- reporting coverage by dimension
    def credited(key):
        return sum(1 for r in rows if r[key] == 1), sum(1 for r in rows if r[key] == 0.5)

    lines = [r'\begin{tabular}{@{}lrrr@{}}\toprule',
             r'Reporting dimension & Full credit & Partial & None \\ \midrule']
    for key, label in [('hardware', 'Architecture and resource use'),
                       ('timing', 'Timing characterization'),
                       ('power', 'Power or energy with a boundary'),
                       ('baseline', 'Task metrics and baselines'),
                       ('reproducibility', 'Reproducibility reporting')]:
        full, part = credited(key)
        lines.append('%s & %d & %d & %d \\\\' % (label, full, part, len(rows) - full - part))
    lines.append(r'\bottomrule\end{tabular}')
    (GEN / 'coverage_table.tex').write_text('\n'.join(lines) + '\n', encoding='utf-8')

    # ---------------- integration taxonomy, and its crossing with evidence
    pat_path = DATA / 'integration_patterns.json'
    if pat_path.exists():
        patterns = json.loads(pat_path.read_text(encoding='utf-8'))
        for r in rows:
            r['pattern'] = (patterns.get(r['doi']) or {}).get('pattern', 'Unclassified')
        order = ['Standalone fabric', 'Processor-coupled SoC', 'Host-attached',
                 'Hybrid multi-device', 'Middleware-coupled']
        lines = [r'\begin{tabular}{@{}lrrrrrr@{}}\toprule',
                 r'Integration pattern & E0 & E1 & E2 & E3 & E4 & Total \\ \midrule']
        for p in order:
            sub = [r for r in rows if r['pattern'] == p]
            if not sub:
                continue
            c = Counter(r['evidence_level'] for r in sub)
            lines.append('%s & %s & %d \\\\' % (tex(p), ' & '.join(str(c.get(l, 0)) for l in LEVELS),
                                                len(sub)))
        c = Counter(r['evidence_level'] for r in rows)
        lines.append(r'\midrule')
        lines.append('Total & %s & %d \\\\' % (' & '.join(str(c.get(l, 0)) for l in LEVELS), len(rows)))
        lines.append(r'\bottomrule\end{tabular}')
        (GEN / 'pattern_table.tex').write_text('\n'.join(lines) + '\n', encoding='utf-8')

        # ---------------- per-function evidence tables, one line per report
        flags = [('hardware', 'R'), ('timing', 'T'), ('power', 'P'),
                 ('baseline', 'B'), ('reproducibility', 'A')]
        for task in TASK_ORDER:
            sub = sorted([r for r in rows if r['primary_task'] == task],
                         key=lambda r: (-r['evidence_level'], r['year'], r['id']))
            if not sub:
                continue
            # the key is printed once, under the first function table; the others point to it
            if task == TASK_ORDER[0]:
                caption = ('%s: every report in the corpus, ordered by evidence level. '
                           'The Reporting code has one character per rubric dimension, in '
                           'the order R resources, T timing, P power, B baseline, and A '
                           'artifacts. An uppercase letter means full credit, a lowercase '
                           'letter partial credit, and a dash no credit.' % task)
            else:
                caption = ('%s: every report in the corpus, ordered by evidence level. '
                           'Reporting code as in Table~\\ref{tab:fn%s}.'
                           % (task, TASK_ORDER[0].lower()))
            out = [r'\footnotesize',
                   r'\begin{longtable}{@{}p{0.30\textwidth}rlcl@{}}',
                   r'\caption{%s}\label{tab:fn%s}\\' % (tex(caption), task.lower().replace(' ', '')),
                   r'\toprule Report & Year & Device & Level & Reporting \\ \midrule',
                   r'\endfirsthead',
                   r'\caption[]{%s (continued)}\\' % tex(task),
                   r'\toprule Report & Year & Device & Level & Reporting \\ '
                   r'\midrule \endhead',
                   r'\midrule \multicolumn{5}{r@{}}{\footnotesize continued on the next page} \\',
                   r'\endfoot',
                   r'\bottomrule \endlastfoot']
            for r in sub:
                # one character per dimension, always in the same position, so the
                # column can be read down as well as across
                mark = (chr(92)+',').join(f if r[k] == 1 else (f.lower() if r[k] == 0.5 else chr(45))
                               for k, f in flags)
                out.append('%s \\cite{%s} & %s & %s & E%d & \\texttt{%s} \\\\' % (
                    tex(report_label(r)), r['id'], r['year'],
                    tex(device_label(r.get('board'))), r['evidence_level'], mark))
            out.append(r'\end{longtable}')
            out.append(r'\normalsize')
            (GEN / ('function_%s.tex' % task.lower().replace(' ', '_'))).write_text(
                '\n'.join(out) + '\n', encoding='utf-8')

    # ---------------- gap agenda table, read from the audited agenda file
    gap_path = DATA / 'gap_agenda.csv'
    if gap_path.exists():
        with gap_path.open(encoding='utf-8-sig', newline='') as fh:
            gaps = list(csv.DictReader(fh))
        lines = [r'\footnotesize',
                 r'\begin{tabularx}{\textwidth}{@{}p{0.055\textwidth}YYY@{}}\toprule',
                 r'& \textbf{Gap and what the corpus shows} & \textbf{Experiment that would close it} '
                 r'& \textbf{Measurements to report} \\ \midrule']
        fill = {'reports': summary['reports'],
                'power': summary['measured_board_power'],
                'target_physical': summary['target_physical_reports'],
                'board': summary['evidence_counts'].get('E1', 0),
                'physical': summary['physical_reports'],
                'legged': summary['platform_counts'].get('Quadruped', 0)
                          + summary['platform_counts'].get('Other legged', 0)}
        for g in gaps:
            g['observed_evidence'] = g['observed_evidence'].format(**fill)
            lines.append(r'\textbf{%s} & \textbf{%s.} %s & %s & %s \\[2pt]' % (
                tex(g['gap_id']), tex(g['gap']), tex(g['observed_evidence']),
                tex(g['proposed_experiment']), tex(g['proposed_metrics'])))
        lines.append(r'\bottomrule\end{tabularx}')
        lines.append(r'\normalsize')
        (GEN / 'gap_table.tex').write_text('\n'.join(lines) + '\n', encoding='utf-8')

    # ---------------- figure: evidence map
    plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 11,
                         'pdf.fonttype': 42, 'ps.fonttype': 42})
    matrix = np.zeros((len(PLATFORM_ORDER), len(LEVELS)), dtype=int)
    for i, p in enumerate(PLATFORM_ORDER):
        for j, l in enumerate(LEVELS):
            matrix[i, j] = sum(1 for r in rows if r['platform'] == p and r['evidence_level'] == l)
    fig, ax = plt.subplots(figsize=(5.4, 3.6))
    ax.imshow(matrix, cmap='Blues', vmin=0, vmax=max(2, matrix.max()), aspect='auto')
    for i in range(len(PLATFORM_ORDER)):
        for j in range(len(LEVELS)):
            ax.text(j, i, str(matrix[i, j]), ha='center', va='center', fontsize=13,
                    color='white' if matrix[i, j] > matrix.max() * .5 else COLORS[0])
    ax.set_xticks(range(len(LEVELS)))
    ax.set_xticklabels(['E%d' % l for l in LEVELS])
    ax.set_yticks(range(len(PLATFORM_ORDER)))
    ax.set_yticklabels(PLATFORM_ORDER)
    ax.set_xlabel('Demonstrated evidence level')
    savefig(fig, 'evidence_map')

    # ---------------- figure: reporting coverage
    # Sized for a single column: the counts live in the coverage table, so the figure
    # carries the proportions and leaves the numbers to be read there.
    fig, ax = plt.subplots(figsize=(4.4, 3.0))
    labels, fulls, partials = [], [], []
    for key, label in [('hardware', 'Resource use'), ('timing', 'Timing'),
                       ('power', 'Power with boundary'), ('baseline', 'Baseline'),
                       ('reproducibility', 'Reproducibility')]:
        full, part = credited(key)
        labels.append(label)
        fulls.append(full)
        partials.append(part)
    y = np.arange(len(labels))
    ax.barh(y, [len(rows)] * len(labels), color='#E8EDF1', height=.6)
    ax.barh(y, np.array(fulls) + np.array(partials), color=COLORS[2], height=.6, label='Partial credit')
    ax.barh(y, fulls, color=COLORS[1], height=.6, label='Full credit')
    for i, (f, p) in enumerate(zip(fulls, partials)):
        ax.text(f + p + 3, i, '%d / %d' % (f, p), va='center', fontsize=9, color=COLORS[0])
    ax.set_yticks(y)
    ax.set_yticklabels(labels)
    ax.set_xlim(0, len(rows) * 1.22)
    # ticks stop at the corpus size: a gridline beyond n would invite misreading the scale
    ax.set_xticks([t for t in (0, 50, 100, 150) if t < len(rows) - 25] + [len(rows)])
    ax.invert_yaxis()
    ax.spines[['top', 'right']].set_visible(False)
    ax.legend(frameon=False, ncol=2, loc='lower right', bbox_to_anchor=(1.0, 1.0),
              borderaxespad=0.2, handlelength=1.4, columnspacing=1.6)
    ax.set_xlabel('Reports (n = %d)' % len(rows))
    savefig(fig, 'reporting_coverage')

    # ---------------- figure: score distribution by assessment depth and level
    fig, ax = plt.subplots(figsize=(4.5, 3.2))
    # every assessed report was read in full, so the second group is normally empty;
    # with one group the points sit on the tick itself and the legend, which would
    # carry a single entry and no information, is left out
    groups = [(g, lab, col) for g, lab, col in
              [(read, 'Read in full', COLORS[0]),
               (located, 'Evidence located', COLORS[2])] if g]
    # scores fall on a 2.5-point grid, so many reports share a value; a fixed-seed
    # horizontal jitter keeps every report visible and the figure reproducible
    rng = np.random.default_rng(7)
    for idx, (group, label, color) in enumerate(groups):
        shift = 0.0 if len(groups) == 1 else (idx - 0.5) * 0.26
        for l in LEVELS:
            vals = [r['score'] for r in group if r['evidence_level'] == l]
            if not vals:
                continue
            x = l + shift
            ax.scatter(x + rng.uniform(-0.17, 0.17, len(vals)), vals, s=16, color=color,
                       alpha=.55, linewidths=0,
                       label=label if l == LEVELS[0] or (l == 1 and idx == 1) else None)
            ax.plot([x - .24, x + .24], [np.median(vals)] * 2, color=COLORS[3], linewidth=2.4)
    n_level = Counter(r['evidence_level'] for r in rows)
    ax.set_xticks(LEVELS)
    ax.set_xticklabels(['E%d\n(n = %d)' % (l, n_level.get(l, 0)) for l in LEVELS])
    ax.set_xlabel('Demonstrated evidence level')
    ax.set_ylabel('Rubric score (0–100)')
    ax.spines[['top', 'right']].set_visible(False)
    if len(groups) > 1:
        handles, labels_ = ax.get_legend_handles_labels()
        seen = dict(zip(labels_, handles))
        ax.legend(seen.values(), seen.keys(), frameon=False, loc='upper left')
    savefig(fig, 'score_components')

    # ---------------- figure: deployment-weight sensitivity
    fig, ax = plt.subplots(figsize=(4.5, 3.1))
    for idx, w in enumerate([30, 40, 50]):
        scale = (100 - w) / 60.0
        means = []
        for l in LEVELS:
            vals = [r['evidence_level'] * (w / 4.0) +
                    sum(r[k] * WEIGHTS[k] * scale for k in WEIGHTS)
                    for r in rows if r['evidence_level'] == l]
            means.append(np.mean(vals) if vals else np.nan)
        ax.plot(LEVELS, means, marker=['o', 's', '^'][idx], color=[COLORS[1], COLORS[0], COLORS[3]][idx],
                label='%d%% deployment weight' % w, linewidth=1.8)
    ax.set_xticks(LEVELS)
    ax.set_xticklabels(['E%d' % l for l in LEVELS])
    ax.set_xlabel('Demonstrated evidence level')
    ax.set_ylabel('Mean rescaled score')
    ax.spines[['top', 'right']].set_visible(False)
    ax.legend(frameon=False)
    savefig(fig, 'weight_sensitivity')

    print(json.dumps(summary, indent=2))
    print('\nTables: %s' % ', '.join(sorted(p.name for p in GEN.glob('*.tex'))))
    print('Figures regenerated in %s' % FIG)


if __name__ == '__main__':
    main()
