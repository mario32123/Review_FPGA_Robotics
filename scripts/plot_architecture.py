"""Draw the conceptual architecture figure with a pictogram for every block.

Each block carries a small vector icon so the diagram can be read before it is
read word by word: the platform column shows the machines, the function column
shows what is being computed, and the compute column shows where it runs. The
icons are drawn from primitives, so the figure stays vector throughout and needs
no external assets.
"""
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.font_manager import FontProperties
from matplotlib.patches import (Arc, Circle, FancyArrowPatch, FancyBboxPatch,
                                Polygon, Rectangle, Wedge)
from matplotlib.textpath import TextPath

ROOT = Path(__file__).resolve().parents[1]
FIG = ROOT / 'output/figures'

INK = '#253D5B'       # titles
ACCENT = '#2C7079'    # function column
SOFT = '#246F67'      # reconfigurable fabric
SAND = '#8A6414'      # processor and middleware
MUTED = '#4C5F70'     # secondary text, dark enough to read at figure scale
HAIR = '#A9B6C2'      # connectors


def savefig(fig, name):
    fig.savefig(FIG / (name + '.pdf'), bbox_inches='tight')
    fig.savefig(FIG / (name + '.png'), dpi=220, bbox_inches='tight')
    plt.close(fig)


# ------------------------------------------------------------------ platforms
def icon_differential(ax, x, y, s, c):
    """Side view of a two-wheeled differential-drive robot."""
    bw, bh = s * 1.7, s * 0.78
    ax.add_patch(FancyBboxPatch((x - bw / 2, y - bh / 2 + s * 0.26), bw, bh,
                                boxstyle='round,pad=0.0,rounding_size=%f' % (s * 0.18),
                                facecolor='white', edgecolor=c, linewidth=1.4))
    for dx in (-bw * 0.28, bw * 0.28):
        ax.add_patch(Circle((x + dx, y - s * 0.38), s * 0.30, facecolor='white',
                            edgecolor=c, linewidth=1.4))
        ax.add_patch(Circle((x + dx, y - s * 0.38), s * 0.09, facecolor=c, edgecolor='none'))
    ax.plot([x, x], [y + bh / 2 + s * 0.24, y + bh / 2 + s * 0.52], color=c, lw=1.2)
    ax.add_patch(Circle((x, y + bh / 2 + s * 0.60), s * 0.09, facecolor=c, edgecolor='none'))


def icon_legged(ax, x, y, s, c):
    """Side view of a quadruped: body, head stub and two-segment legs."""
    bw, bh = s * 1.6, s * 0.62
    ax.add_patch(FancyBboxPatch((x - bw / 2, y + s * 0.05), bw, bh,
                                boxstyle='round,pad=0.0,rounding_size=%f' % (s * 0.16),
                                facecolor='white', edgecolor=c, linewidth=1.4))
    ax.plot([x + bw / 2, x + bw / 2 + s * 0.28], [y + s * 0.42, y + s * 0.60], color=c, lw=1.4,
            solid_capstyle='round')
    for dx, knee in ((-bw * 0.34, -0.20), (-bw * 0.10, 0.18), (bw * 0.14, -0.20), (bw * 0.36, 0.18)):
        ax.plot([x + dx, x + dx + s * knee], [y + s * 0.05, y - s * 0.34], color=c, lw=1.3,
                solid_capstyle='round')
        ax.plot([x + dx + s * knee, x + dx + s * knee * 0.3], [y - s * 0.34, y - s * 0.72],
                color=c, lw=1.3, solid_capstyle='round')


# ------------------------------------------------------------------ functions
def icon_sensor(ax, x, y, s, c):
    """Camera body with a lens and a field of view: the perception front end."""
    bw, bh = s * 1.0, s * 0.72
    ax.add_patch(Rectangle((x - bw / 2 - s * 0.18, y - bh / 2), bw, bh,
                           facecolor='white', edgecolor=c, linewidth=1.4))
    ax.add_patch(Circle((x - s * 0.18, y), s * 0.20, facecolor='none', edgecolor=c, linewidth=1.3))
    ax.add_patch(Polygon([[x + s * 0.32, y], [x + s * 1.05, y + s * 0.42],
                          [x + s * 1.05, y - s * 0.42]], closed=True,
                         facecolor=c, edgecolor='none', alpha=.18))
    ax.add_patch(Polygon([[x + s * 0.32, y], [x + s * 1.05, y + s * 0.42],
                          [x + s * 1.05, y - s * 0.42]], closed=True,
                         facecolor='none', edgecolor=c, linewidth=1.0, alpha=.7))


def icon_localization(ax, x, y, s, c):
    """Map pin over a dashed track: estimating where the robot is."""
    r = s * 0.34
    ax.add_patch(Circle((x, y + s * 0.26), r, facecolor='white', edgecolor=c, linewidth=1.4))
    ax.add_patch(Circle((x, y + s * 0.26), s * 0.12, facecolor=c, edgecolor='none'))
    ax.add_patch(Polygon([[x - r * 0.72, y + s * 0.10], [x + r * 0.72, y + s * 0.10],
                          [x, y - s * 0.46]], closed=True, facecolor='white',
                         edgecolor=c, linewidth=1.4))
    ax.plot([x - s * 0.95, x + s * 0.95], [y - s * 0.72, y - s * 0.72], color=c, lw=1.1,
            linestyle=(0, (2.2, 2.0)))


def icon_planning(ax, x, y, s, c):
    """Waypoints joined by a path that steps around an obstacle."""
    pts = [(x - s * 0.95, y - s * 0.55), (x - s * 0.30, y + s * 0.45),
           (x + s * 0.35, y - s * 0.30), (x + s * 0.95, y + s * 0.52)]
    xs = [p[0] for p in pts]
    ys = [p[1] for p in pts]
    ax.plot(xs, ys, color=c, lw=1.3, linestyle=(0, (3.0, 1.8)), solid_capstyle='round')
    for px, py in pts:
        ax.add_patch(Circle((px, py), s * 0.11, facecolor=c, edgecolor='none'))
    ax.add_patch(Rectangle((x - s * 0.12, y - s * 0.02), s * 0.30, s * 0.30,
                           facecolor='none', edgecolor=c, linewidth=1.1, alpha=.65))


def icon_control(ax, x, y, s, c):
    """A closed loop around a plant block: feedback control."""
    ax.add_patch(Arc((x, y), s * 1.55, s * 1.30, theta1=200, theta2=130,
                     edgecolor=c, linewidth=1.4))
    ax.add_patch(FancyArrowPatch((x + s * 0.42, y + s * 0.50), (x + s * 0.62, y + s * 0.28),
                                 arrowstyle='-|>', mutation_scale=9, color=c, linewidth=1.2))
    ax.add_patch(Rectangle((x - s * 0.34, y - s * 0.24), s * 0.68, s * 0.48,
                           facecolor='white', edgecolor=c, linewidth=1.3))


# -------------------------------------------------------------------- compute
def icon_fpga(ax, x, y, s, c):
    """A chip whose interior is an array of logic cells."""
    w = s * 1.25
    ax.add_patch(Rectangle((x - w / 2, y - w / 2), w, w, facecolor='white',
                           edgecolor=c, linewidth=1.5))
    step = w / 3.4
    for i in range(3):
        for j in range(3):
            ax.add_patch(Rectangle((x - w / 2 + step * 0.55 + i * step,
                                    y - w / 2 + step * 0.55 + j * step),
                                   step * 0.52, step * 0.52,
                                   facecolor=c, edgecolor='none', alpha=.30))
    for k in (-1, 0, 1):
        o = k * w * 0.30
        ax.plot([x + o, x + o], [y + w / 2, y + w / 2 + s * 0.26], color=c, lw=1.2)
        ax.plot([x + o, x + o], [y - w / 2, y - w / 2 - s * 0.26], color=c, lw=1.2)
        ax.plot([x - w / 2 - s * 0.26, x - w / 2], [y + o, y + o], color=c, lw=1.2)
        ax.plot([x + w / 2, x + w / 2 + s * 0.26], [y + o, y + o], color=c, lw=1.2)


def icon_processor(ax, x, y, s, c):
    """A processor carrying a software stack, with message arrows for middleware."""
    w = s * 1.25
    ax.add_patch(Rectangle((x - w / 2, y - w / 2), w, w, facecolor='white',
                           edgecolor=c, linewidth=1.5))
    for k, alpha in enumerate((.55, .38, .22)):
        ax.add_patch(Rectangle((x - w * 0.30, y - w * 0.30 + k * w * 0.22),
                               w * 0.60, w * 0.14, facecolor=c, edgecolor='none', alpha=alpha))
    for k in (-1, 0, 1):
        o = k * w * 0.30
        ax.plot([x + o, x + o], [y + w / 2, y + w / 2 + s * 0.26], color=c, lw=1.2)
        ax.plot([x + o, x + o], [y - w / 2, y - w / 2 - s * 0.26], color=c, lw=1.2)
    ax.add_patch(FancyArrowPatch((x - w / 2 - s * 0.46, y + s * 0.16),
                                 (x - w / 2 - s * 0.10, y + s * 0.16),
                                 arrowstyle='-|>', mutation_scale=8, color=c, linewidth=1.1))
    ax.add_patch(FancyArrowPatch((x + w / 2 + s * 0.46, y - s * 0.16),
                                 (x + w / 2 + s * 0.10, y - s * 0.16),
                                 arrowstyle='-|>', mutation_scale=8, color=c, linewidth=1.1))


def main():
    plt.rcParams.update({'font.family': 'DejaVu Sans', 'pdf.fonttype': 42, 'ps.fonttype': 42})
    fig, ax = plt.subplots(figsize=(10.4, 6.1))
    ax.set_xlim(0, 10.4)
    ax.set_ylim(0, 6.3)
    ax.axis('off')

    # The axes fill the figure, so data units and inches keep a fixed ratio and text
    # can be measured before it is drawn. Deriving the ratio from the axes rather than
    # from the figure matters: default margins leave the axes narrower than the canvas.
    ax.set_position([0.0, 0.0, 1.0, 1.0])
    axes_width_inches = ax.get_position().width * fig.get_size_inches()[0]
    units_per_inch = (ax.get_xlim()[1] - ax.get_xlim()[0]) / axes_width_inches

    def text_width(s, fontsize):
        """Width of a string in data units, measured from the glyph outlines."""
        path = TextPath((0, 0), s, size=fontsize, prop=FontProperties(family='DejaVu Sans'))
        return path.get_extents().width / 72.0 * units_per_inch

    def fitted(s, fontsize, available):
        """Largest size at or below fontsize whose rendering stays inside the block."""
        size = fontsize
        while size > 6.5 and text_width(s, size) > available:
            size -= 0.2
        return size

    def block(x, y, w, h, icon, title, sub, color, tx=0.82, fs=12.6):
        ax.add_patch(FancyBboxPatch((x, y), w, h,
                                    boxstyle='round,pad=0.0,rounding_size=0.10',
                                    facecolor='white', edgecolor=color, linewidth=1.4))
        icon(ax, x + 0.44, y + h / 2, 0.29, color)
        available = w - tx - 0.10
        ax.text(x + tx, y + h / 2 + (0.15 if sub else 0.0), title,
                fontsize=fitted(title, fs, available), color=INK, va='center')
        if sub:
            size = min(fitted(line, 11.0, available) for line in sub.split(chr(10)))
            ax.text(x + tx, y + h / 2 - 0.21, sub, fontsize=size, color=MUTED, va='center')

    def arrow(x1, y1, x2, y2, color=HAIR):
        ax.add_patch(FancyArrowPatch((x1, y1), (x2, y2), arrowstyle='-|>',
                                     mutation_scale=11, color=color, linewidth=1.1,
                                     connectionstyle='arc3,rad=0.0'))

    # Column geometry. Blocks are wide and gaps narrow so that the type can stay
    # large enough to survive the reduction to the text width of the page.
    px, pw = 0.10, 2.72
    fx, fw = 3.32, 3.06
    cx, cw = 6.88, 3.34

    for x, label in ((px, 'Target platform'), (fx, 'Robotic function'),
                     (cx, 'Computing substrate')):
        ax.text(x, 6.02, ' '.join(label.upper()), fontsize=10, color=MUTED, va='center')

    # platforms
    block(px, 4.00, pw, 1.45, icon_differential, 'Differential drive', 'wheel speed, pose', INK)
    block(px, 2.00, pw, 1.45, icon_legged, 'Legged platforms', 'joint and contact state', INK)

    # functions
    fy = [5.00, 3.98, 2.96, 1.94]
    block(fx, fy[0] - 0.43, fw, 0.86, icon_sensor, 'Perception', None, ACCENT, tx=0.96)
    block(fx, fy[1] - 0.43, fw, 0.86, icon_localization, 'Localization', None, ACCENT)
    block(fx, fy[2] - 0.43, fw, 0.86, icon_planning, 'Navigation and planning', None, ACCENT)
    block(fx, fy[3] - 0.43, fw, 0.86, icon_control, 'Control and locomotion', None, ACCENT)

    # compute
    block(cx, 3.85, cw, 1.60, icon_fpga, 'FPGA fabric',
          'parallel pipelines,' + chr(10) + 'local memory, interfaces', SOFT)
    block(cx, 1.55, cw, 1.60, icon_processor, 'Processor and middleware',
          'scheduling, coordination,' + chr(10) + 'data movement', SAND)

    # platform -> function, gathered on a single bus rather than crossing
    bus_x = (px + pw + fx) / 2
    ax.plot([bus_x, bus_x], [fy[-1], fy[0]], color=HAIR, lw=1.1)
    for py in (4.72, 2.72):
        arrow(px + pw, py, bus_x - 0.02, py)
    for ty in fy:
        arrow(bus_x, ty, fx - 0.05, ty)

    # function -> compute, split by where each function tends to run
    out_x = (fx + fw + cx) / 2
    ax.plot([out_x, out_x], [fy[1], fy[0]], color=HAIR, lw=1.1)
    ax.plot([out_x, out_x], [fy[3], fy[2]], color=HAIR, lw=1.1)
    for ty in fy:
        arrow(fx + fw, ty, out_x - 0.02, ty)
    arrow(out_x, (fy[0] + fy[1]) / 2, cx - 0.05, 4.65)
    arrow(out_x, (fy[2] + fy[3]) / 2, cx - 0.05, 2.35)

    # evaluation boundary ladder
    y0 = 0.62
    # the ladder uses the same names as the evidence scale of Section II, so the figure
    # and the text describe one set of levels rather than two
    stops = ['E0 simulation', 'E1 board', 'E2 simulated plant', 'E3 physical robot',
             'E4 varied conditions']
    x0, x1 = 0.35, 10.05
    ax.plot([x0, x1], [y0, y0], color=HAIR, lw=1.1)
    for i, name in enumerate(stops):
        xx = x0 + i * (x1 - x0) / (len(stops) - 1)
        ax.add_patch(Circle((xx, y0), 0.055, facecolor=ACCENT if i < 4 else 'white',
                            edgecolor=ACCENT, linewidth=1.2))
        ax.text(xx, y0 - 0.26, name, fontsize=10.0, color=MUTED, ha='center', va='center')
    ax.text(x0, y0 + 0.24, 'Evidence level, from simulation to validation on a physical robot',
            fontsize=10.0, color=MUTED, va='center')

    savefig(fig, 'architecture_scope')
    print('Wrote output/figures/architecture_scope.pdf and .png')


if __name__ == '__main__':
    main()
