"""Draw the search, screening and assessment flow as a horizontal pictogram band.

Every number is read from the audited data files, so the figure cannot drift
from the logs. The flow runs left to right in six stages; records that leave the
pipeline hang below the arrow that removed them, and the reports carried over
from the earlier corpus hang above it. Qualifications live in the caption rather
than inside the figure.
"""
import json
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import (Arc, Circle, Ellipse, FancyArrowPatch, Polygon,
                                Rectangle)

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'data'
FIG = ROOT / 'output/figures'

INK = '#253D5B'
ACCENT = '#32818A'
MUTED = '#8798A8'
HAIR = '#C7D0D8'


def savefig(fig, name):
    fig.savefig(FIG / (name + '.pdf'), bbox_inches='tight')
    fig.savefig(FIG / (name + '.png'), dpi=220, bbox_inches='tight')
    plt.close(fig)


# ----------------------------------------------------------------- pictograms
def icon_database(ax, x, y, s, c):
    """A single cylinder: top ellipse, two sides, and the front of the base."""
    w, h = s * 1.45, s * 1.5
    top, bottom = y + h / 2, y - h / 2
    ax.plot([x - w / 2, x - w / 2], [bottom, top], color=c, lw=1.3)
    ax.plot([x + w / 2, x + w / 2], [bottom, top], color=c, lw=1.3)
    ax.add_patch(Arc((x, bottom), w, s * 0.46, theta1=180, theta2=360,
                     edgecolor=c, linewidth=1.3))
    ax.add_patch(Ellipse((x, top), w, s * 0.46, facecolor='white', edgecolor=c, linewidth=1.3))


def icon_overlap(ax, x, y, s, c):
    r = s * 0.62
    ax.add_patch(Circle((x - r * 0.52, y), r, facecolor='none', edgecolor=c, linewidth=1.3))
    ax.add_patch(Circle((x + r * 0.52, y), r, facecolor='none', edgecolor=c, linewidth=1.3))


def icon_funnel(ax, x, y, s, c):
    w, h = s * 1.6, s * 1.25
    ax.add_patch(Polygon([[x - w / 2, y + h / 2], [x + w / 2, y + h / 2],
                          [x + s * 0.17, y - h * 0.12], [x + s * 0.17, y - h / 2],
                          [x - s * 0.17, y - h / 2], [x - s * 0.17, y - h * 0.12]],
                         closed=True, facecolor='none', edgecolor=c, linewidth=1.3,
                         joinstyle='round'))


def icon_lens(ax, x, y, s, c):
    r = s * 0.6
    ax.add_patch(Circle((x - s * 0.12, y + s * 0.12), r, facecolor='none', edgecolor=c,
                        linewidth=1.3))
    ax.plot([x + s * 0.3, x + s * 0.72], [y - s * 0.3, y - s * 0.72], color=c, lw=1.6,
            solid_capstyle='round')


def icon_documents(ax, x, y, s, c):
    w, h = s * 1.0, s * 1.3
    for off in (s * 0.26, 0.0, -s * 0.26):
        ax.add_patch(Rectangle((x - w / 2 + off, y - h / 2 - off * 0.55), w, h,
                               facecolor='white', edgecolor=c, linewidth=1.2))


def icon_chip(ax, x, y, s, c):
    w = s * 1.25
    ax.add_patch(Rectangle((x - w / 2, y - w / 2), w, w, facecolor='white',
                           edgecolor=c, linewidth=1.4))
    ax.add_patch(Rectangle((x - w / 5, y - w / 5), w * 0.4, w * 0.4,
                           facecolor=c, edgecolor='none', alpha=.25))
    for k in (-1, 0, 1):
        o = k * w * 0.3
        ax.plot([x + o, x + o], [y + w / 2, y + w / 2 + s * 0.28], color=c, lw=1.2)
        ax.plot([x + o, x + o], [y - w / 2, y - w / 2 - s * 0.28], color=c, lw=1.2)
        ax.plot([x - w / 2 - s * 0.28, x - w / 2], [y + o, y + o], color=c, lw=1.2)
        ax.plot([x + w / 2, x + w / 2 + s * 0.28], [y + o, y + o], color=c, lw=1.2)


def main():
    counts = json.loads((DATA / 'discovery/native/prisma_counts.json').read_text(encoding='utf-8'))
    screen = json.loads((DATA / 'native_screening_summary.json').read_text(encoding='utf-8'))
    intake = json.loads((DATA / 'expansion_intake.json').read_text(encoding='utf-8'))
    final = json.loads((DATA / 'expanded_summary.json').read_text(encoding='utf-8'))
    dec = screen['decisions']

    dup = counts['duplicates_removed_by_doi'] + counts['duplicates_removed_by_title']
    out_of_scope = counts['unique_records_screened'] - counts['retained_total']
    not_retrieved = len(intake['worklist_records_still_without_pdf'])
    carried_over = final['reports'] - (intake['matched_and_registered']
                                       - final['excluded_at_full_text'])
    nl = chr(10)

    plt.rcParams.update({'font.family': 'DejaVu Sans', 'pdf.fonttype': 42, 'ps.fonttype': 42})
    fig, ax = plt.subplots(figsize=(11.8, 3.55))
    ax.set_xlim(0, 11.8)
    ax.set_ylim(1.0, 4.55)   # the band below 1.0 held the footer, now in the caption
    ax.axis('off')

    stages = [
        (icon_database, counts['records_retrieved_with_duplicates'], 'retrieved', 'six interfaces'),
        (icon_overlap, counts['unique_records_screened'], 'unique', 'deduplicated'),
        (icon_funnel, counts['retained_total'], 'retained', 'automated triage'),
        (icon_lens, screen['records_screened'], 'screened', 'title, abstract'),
        (icon_documents, intake['matched_and_registered'], 'full texts', 'identity checked'),
        (icon_chip, final['reports'], 'assessed', '%d families' % final['families']),
    ]

    losses = {
        1: '-%d duplicates' % dup,
        2: '-%d out of scope' % out_of_scope,
        3: '-%d already%sregistered' % (counts['retained_already_in_ledger'], nl),
        4: '-%d excluded%s-%d context, -%d missing'
           % (dec['excluded'] + dec['duplicate_version'], nl,
              dec['background_context'], not_retrieved),
        5: '-%d on full text' % final['excluded_at_full_text'],
    }
    gains = {5: '+%d earlier corpus' % carried_over}

    x0, dx = 1.05, 1.94
    y_icon, y_num, y_lab, y_sub = 4.03, 3.13, 2.66, 2.30

    for i, (icon, number, label, sub) in enumerate(stages):
        x = x0 + i * dx
        icon(ax, x, y_icon, 0.355, ACCENT)
        ax.text(x, y_num, str(number), fontsize=26, color=INK, ha='center', va='center',
                fontweight='bold')
        ax.text(x, y_lab, label, fontsize=15, color=INK, ha='center', va='center')
        ax.text(x, y_sub, sub, fontsize=12.2, color=MUTED, ha='center', va='center')

        if i:
            xa, xb = x - dx + 0.64, x - 0.64
            ax.add_patch(FancyArrowPatch((xa, y_num), (xb, y_num), arrowstyle='-|>',
                                         mutation_scale=11, color=HAIR, linewidth=1.2))
            mid = (xa + xb) / 2
            note = losses.get(i)
            if note:
                ax.plot([mid, mid], [y_num - 0.34, 1.88], color=HAIR, lw=0.9)
                ax.text(mid, 1.78, note, fontsize=11.6, color=MUTED, ha='center', va='top')
            if i in gains:
                ax.text(mid, 1.06 if note else 1.78, gains[i], fontsize=11.6, color=ACCENT,
                        ha='center', va='top')

    # the search date and the meaning of the counts are stated in the caption, so the
    # figure does not repeat them in a footer

    savefig(fig, 'search_flow')
    print('Wrote output/figures/search_flow.pdf and .png')


if __name__ == '__main__':
    main()
