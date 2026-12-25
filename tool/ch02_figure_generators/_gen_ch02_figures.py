"""Generate Chapter 2 static figures into assets/figures/."""
from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

def repo_root() -> Path:
    here = Path(__file__).resolve().parent
    for folder in (here, *here.parents):
        if (folder / "assets").is_dir() and (folder / "notebooks").is_dir():
            return folder
    raise FileNotFoundError("请在 Linear_Algebra 仓库内运行")


ROOT = repo_root()
OUT = ROOT / "assets" / "figures"
OUT.mkdir(parents=True, exist_ok=True)

plt.rcParams.update(
    {
        "font.family": "DejaVu Sans",
        "axes.unicode_minus": False,
        "figure.facecolor": "white",
    }
)


def style_axes(ax, xlim=(-0.5, 3.2), ylim=(-1.2, 2.8)):
    ax.set_aspect("equal", adjustable="box")
    ax.set_xlim(*xlim)
    ax.set_ylim(*ylim)
    ax.spines["left"].set_position("zero")
    ax.spines["bottom"].set_position("zero")
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.grid(True, linestyle=":", alpha=0.4)
    xmin, xmax = int(np.floor(xlim[0])), int(np.ceil(xlim[1]))
    ymin, ymax = int(np.floor(ylim[0])), int(np.ceil(ylim[1]))
    xticks = list(range(xmin, xmax + 1))
    yticks = list(range(ymin, ymax + 1))
    ax.set_xticks(xticks)
    ax.set_yticks(yticks)
    ax.set_xticklabels([("0" if t == 0 else str(t)) for t in xticks])
    ax.set_yticklabels([("" if t == 0 else str(t)) for t in yticks])
    ax.tick_params(axis="x", pad=6)
    ax.tick_params(axis="y", pad=4)


def draw_arrow(ax, start, end, color, lw=2.2, ls="-", alpha=1.0, zorder=3):
    ax.annotate(
        "",
        xy=end,
        xytext=start,
        arrowprops=dict(
            arrowstyle="->",
            color=color,
            lw=lw,
            mutation_scale=13,
            linestyle=ls,
            alpha=alpha,
        ),
        zorder=zorder,
    )


def _col_vec_badge(
    top: str,
    bottom: str,
    color: str,
    fontsize: float = 12,
    dpi: int = 220,
    kind: str = "int",
):
    """Render a compact [top; bottom] badge (axes-aspect independent)."""
    from io import BytesIO

    import matplotlib.image as mpimg

    # int: compact; frac: slightly taller but smaller type so brackets stay balanced
    if kind == "frac":
        # Slightly taller box + farther y_top/y_bot so fracs read larger with air between
        fig_w, fig_h, y_top, y_bot = 0.82, 1.10, 0.70, 0.30
        x0, x1, y0, y1, hook = 0.16, 0.84, 0.08, 0.92, 0.10
    else:
        fig_w, fig_h, y_top, y_bot = 0.62, 0.78, 0.63, 0.37
        x0, x1, y0, y1, hook = 0.19, 0.81, 0.12, 0.88, 0.09

    fig = plt.figure(figsize=(fig_w, fig_h), dpi=dpi)
    ax = fig.add_axes([0.0, 0.0, 1.0, 1.0])
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")
    ax.text(0.50, y_top, top, ha="center", va="center", fontsize=fontsize, color=color)
    ax.text(0.50, y_bot, bottom, ha="center", va="center", fontsize=fontsize, color=color)
    kw = dict(color=color, lw=1.3, solid_capstyle="round", solid_joinstyle="miter", clip_on=False)
    ax.plot([x0 + hook, x0, x0, x0 + hook], [y1, y1, y0, y0], **kw)
    ax.plot([x1 - hook, x1, x1, x1 - hook], [y1, y1, y0, y0], **kw)
    buf = BytesIO()
    fig.savefig(buf, format="png", dpi=dpi, transparent=True, pad_inches=0.02, bbox_inches="tight")
    plt.close(fig)
    buf.seek(0)
    return mpimg.imread(buf)


def col_vec_label(ax, x, y, a, b, fontsize=10, color="black", zoom=0.28):
    """Place a compact integer column vector badge at data (x, y)."""
    from matplotlib.offsetbox import AnnotationBbox, OffsetImage

    img = _col_vec_badge(
        f"${int(a)}$", f"${int(b)}$", color=color, fontsize=fontsize, kind="int"
    )
    ab = AnnotationBbox(
        OffsetImage(img, zoom=zoom),
        (x, y),
        frameon=False,
        box_alignment=(0.5, 0.5),
        pad=0.0,
    )
    ab.set_zorder(6)
    ax.add_artist(ab)


def col_vec_math_label(ax, x, y, top, bottom, fontsize=12, color="#333333", zoom=0.40):
    """Place a compact mathtext column vector badge at data (x, y)."""
    from matplotlib.offsetbox import AnnotationBbox, OffsetImage

    img = _col_vec_badge(top, bottom, color=color, fontsize=fontsize, kind="frac")
    ab = AnnotationBbox(
        OffsetImage(img, zoom=zoom),
        (x, y),
        frameon=False,
        box_alignment=(0.5, 0.5),
        pad=0.0,
    )
    ab.set_zorder(6)
    ax.add_artist(ab)


def _neq_col_vecs_badge(dpi: int = 220):
    """One badge: [1/2;5/2] ≠ [3;-2] with matched box height and equal gaps around ≠."""
    from io import BytesIO

    import matplotlib.image as mpimg

    # Fixed canvas (no tight bbox) so left/right gaps stay equal after export.
    fig = plt.figure(figsize=(2.10, 0.88), dpi=dpi)
    ax = fig.add_axes([0.02, 0.02, 0.96, 0.96])
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")
    color = "#333333"
    # Tighter vertical spacing so fracs / ints fill the same bracket box
    y_top, y_bot = 0.60, 0.40
    y0, y1, hook, half_w = 0.16, 0.84, 0.035, 0.100
    kw = dict(color=color, lw=1.2, solid_capstyle="round", solid_joinstyle="miter", clip_on=False)

    def _vec(cx: float, top: str, bot: str, fs: float) -> None:
        ax.text(cx, y_top, top, ha="center", va="center", fontsize=fs, color=color)
        ax.text(cx, y_bot, bot, ha="center", va="center", fontsize=fs, color=color)
        x0, x1 = cx - half_w, cx + half_w
        ax.plot([x0 + hook, x0, x0, x0 + hook], [y1, y1, y0, y0], **kw)
        ax.plot([x1 - hook, x1, x1, x1 - hook], [y1, y1, y0, y0], **kw)

    # Equal side gaps around ≠ (centers 0.26 / 0.50 / 0.74)
    _vec(0.26, r"$\frac{1}{2}$", r"$\frac{5}{2}$", 12)
    ax.text(0.50, 0.50, r"$\neq$", ha="center", va="center", fontsize=12, color=color)
    _vec(0.74, r"$3$", r"$-2$", 12)

    buf = BytesIO()
    fig.savefig(buf, format="png", dpi=dpi, transparent=True, pad_inches=0)
    plt.close(fig)
    buf.seek(0)
    return mpimg.imread(buf)


def place_neq_col_vecs(ax, x, y, zoom=0.48):
    """Place the balanced [frac] ≠ [int] badge."""
    from matplotlib.offsetbox import AnnotationBbox, OffsetImage

    ab = AnnotationBbox(
        OffsetImage(_neq_col_vecs_badge(), zoom=zoom),
        (x, y),
        frameon=False,
        box_alignment=(0.5, 0.5),
        pad=0.0,
    )
    ab.set_zorder(6)
    ax.add_artist(ab)


def _blank_xticks(ax, *values):
    """Hide axis tick labels that sit under vertical arrows (e.g. x=3)."""
    for tick, lab in zip(ax.get_xticks(), ax.get_xticklabels()):
        if any(abs(tick - v) < 1e-6 for v in values):
            lab.set_text("")


# ----- 1. standard basis combo: 3 i - 2 j -----
fig, ax = plt.subplots(figsize=(5.0, 4.6), dpi=160)
style_axes(ax, xlim=(-1.2, 4.6), ylim=(-3.2, 2.2))
i_hat = np.array([1.0, 0.0])
j_hat = np.array([0.0, 1.0])
scaled_i = 3 * i_hat
scaled_j = -2 * j_hat
result = scaled_i + scaled_j

draw_arrow(ax, (0, 0), i_hat, "#1f77b4", lw=2.0)
draw_arrow(ax, (0, 0), j_hat, "#ff7f0e", lw=2.0)
draw_arrow(ax, (0, 0), scaled_i, "#1f77b4", lw=2.4)
draw_arrow(ax, scaled_i, scaled_i + scaled_j, "#ff7f0e", lw=2.4)  # moved -2j
draw_arrow(ax, (0, 0), result, "#2ca02c", lw=2.6)

ax.text(1.15, 0.18, r"$\hat{\imath}$", color="#1f77b4", fontsize=12)
ax.text(0.12, 1.15, r"$\hat{\jmath}$", color="#ff7f0e", fontsize=12)
ax.text(1.55, 0.35, r"$3\hat{\imath}$", color="#1f77b4", fontsize=11)
ax.text(3.35, -1.0, r"$-2\hat{\jmath}$", color="#ff7f0e", fontsize=11)
ax.text(2.15, -2.55, r"$3\hat{\imath}-2\hat{\jmath}$", color="#2ca02c", fontsize=11)
col_vec_label(ax, 4.05, -2.15, 3, -2, color="#2ca02c")
_blank_xticks(ax, 3)  # vertical -2ĵ sits on x=3
ax.set_title(r"Standard basis:  $[3,\,-2] = 3\hat{\imath} + (-2)\hat{\jmath}$")
fig.tight_layout()
fig.savefig(OUT / "3b1b_ch02_std_basis_combo.png", bbox_inches="tight", facecolor="white")
plt.close()

# ----- 2. alternate basis: same tip (3,-2) = 1/2 v1 + 5/2 v2 -----
plt.rcParams.update({"mathtext.fontset": "cm", "text.usetex": False})
fig, ax = plt.subplots(figsize=(5.8, 5.2), dpi=160)
style_axes(ax, xlim=(-2.2, 5.9), ylim=(-4.0, 3.0))
v1 = np.array([1.0, 1.0])
v2 = np.array([1.0, -1.0])
target = np.array([3.0, -2.0])
half_v1 = 0.5 * v1
assert np.allclose(0.5 * v1 + 2.5 * v2, target)
bbox = dict(boxstyle="round,pad=0.15", facecolor="white", edgecolor="none", alpha=0.9)

draw_arrow(ax, (0, 0), v1, "#1f77b4", lw=1.8)
draw_arrow(ax, (0, 0), v2, "#ff7f0e", lw=1.8)
draw_arrow(ax, (0, 0), half_v1, "#1f77b4", lw=2.6, ls="dashed")
draw_arrow(ax, half_v1, target, "#ff7f0e", lw=2.6, ls="dashed")
draw_arrow(ax, (0, 0), target, "#2ca02c", lw=2.8)

ax.text(0.55, 1.45, r"$\vec{v}_1$", color="#1f77b4", fontsize=12, bbox=bbox)
ax.text(1.35, -1.4, r"$\vec{v}_2$", color="#ff7f0e", fontsize=12, bbox=bbox)
ax.text(
    -0.55,
    0.85,
    r"$\frac{1}{2}\vec{v}_1$",
    color="#1f77b4",
    fontsize=13,
    ha="right",
    va="center",
    bbox=bbox,
)
ax.text(
    2.15,
    0.15,
    r"$\frac{5}{2}\vec{v}_2$",
    color="#ff7f0e",
    fontsize=12,
    ha="center",
    va="bottom",
    bbox=bbox,
)
ax.text(
    3.05,
    -2.85,
    "same tip",
    color="#2ca02c",
    fontsize=10,
    ha="center",
    va="top",
    bbox=bbox,
    zorder=6,
)
# tip 旁绿色列向量：贴近箭头尖（略偏右上，避开 same tip 字）
col_vec_label(ax, 3.55, -1.55, 3, -2, color="#2ca02c")
# 右上不等式：右侧 [3;-2] 用与 tip 相同的紧凑 int badge（勿与分式共高大框）
neq_y = 1.85
col_vec_math_label(ax, 3.15, neq_y, r"$\frac{1}{2}$", r"$\frac{5}{2}$", fontsize=12, zoom=0.38)
ax.text(4.05, neq_y, r"$\neq$", color="#333333", fontsize=12, ha="center", va="center", zorder=6)
col_vec_label(ax, 4.85, neq_y, 3, -2, color="#333333")
_blank_xticks(ax, 3)  # tip lands on x=3; keep tick readable off the shaft
ax.set_title(r"Same tip $(3,-2)=\frac{1}{2}\vec{v}_1+\frac{5}{2}\vec{v}_2$", fontsize=13)
fig.tight_layout()
fig.savefig(OUT / "3b1b_ch02_alt_basis_combo.png", bbox_inches="tight", facecolor="white")
plt.close()

# ----- 3. 2D span cases -----
fig, axes = plt.subplots(1, 2, figsize=(8.6, 4.0), dpi=160)
# left: full plane (two independent)
ax = axes[0]
style_axes(ax, xlim=(-2.5, 3.5), ylim=(-2.5, 3.5))
a = np.array([1.5, 0.8])
b = np.array([-0.6, 1.4])
# sample span points
rng = np.random.default_rng(0)
for _ in range(80):
    s, t = rng.uniform(-1.2, 1.2, size=2)
    p = s * a + t * b
    ax.plot(p[0], p[1], ".", color="#2ca02c", alpha=0.35, ms=4)
draw_arrow(ax, (0, 0), a, "#1f77b4", lw=2.2)
draw_arrow(ax, (0, 0), b, "#ff7f0e", lw=2.2)
ax.text(1.65, 0.55, "a", color="#1f77b4", fontsize=11)
ax.text(-1.05, 1.35, "b", color="#ff7f0e", fontsize=11)
ax.set_title("Span usually = whole plane")

# right: collinear
ax = axes[1]
style_axes(ax, xlim=(-3.0, 3.0), ylim=(-3.0, 3.0))
u = np.array([1.2, 0.8])
w = np.array([-1.8, -1.2])  # parallel to u
line_t = np.linspace(-2.2, 2.2, 40)
line = np.outer(line_t, u / np.linalg.norm(u) * np.linalg.norm(u))
ax.plot(line[:, 0], line[:, 1], color="#2ca02c", lw=2.0, alpha=0.55)
draw_arrow(ax, (0, 0), u, "#1f77b4", lw=2.2)
draw_arrow(ax, (0, 0), w, "#ff7f0e", lw=2.2)
ax.text(1.35, 0.55, "u", color="#1f77b4", fontsize=11)
ax.text(-2.15, -1.45, "w", color="#ff7f0e", fontsize=11)
ax.set_title("Collinear => span is a line")

fig.suptitle("2D span: what linear combinations can reach", y=1.02, fontsize=12)
fig.tight_layout()
fig.savefig(OUT / "3b1b_ch02_span_2d_cases.png", bbox_inches="tight", facecolor="white")
plt.close()


def setup_3d(ax, lim=2.2):
    ax.set_xlim(-lim, lim)
    ax.set_ylim(-lim, lim)
    ax.set_zlim(-lim, lim)
    ax.set_xlabel("x")
    ax.set_ylabel("y")
    ax.set_zlabel("z")


def plot_plane(ax, v, w, color="#2ca02c", alpha=0.25):
    # parallelogram patch spanning +/- combinations roughly
    corners = np.array(
        [
            -1.2 * v - 1.2 * w,
            1.2 * v - 1.2 * w,
            1.2 * v + 1.2 * w,
            -1.2 * v + 1.2 * w,
        ]
    )
    poly = Poly3DCollection([corners], alpha=alpha, facecolor=color, edgecolor="none")
    ax.add_collection3d(poly)


def quiver3(ax, vec, color, label=None):
    ax.quiver(0, 0, 0, vec[0], vec[1], vec[2], color=color, arrow_length_ratio=0.12, lw=2.0)
    if label:
        tip = vec * 1.08
        ax.text(tip[0], tip[1], tip[2], label, color=color, fontsize=10)


# ----- 4. 3D span plane -----
v = np.array([1.4, 0.3, 0.2])
w = np.array([0.2, 1.3, 0.4])
fig = plt.figure(figsize=(5.2, 4.6), dpi=160)
ax = fig.add_subplot(111, projection="3d")
setup_3d(ax)
plot_plane(ax, v, w)
quiver3(ax, v, "#1f77b4", "v")
quiver3(ax, w, "#ff7f0e", "w")
ax.set_title("3D: two non-parallel vectors span a plane through origin")
fig.tight_layout()
fig.savefig(OUT / "3b1b_ch02_span_3d_plane.png", bbox_inches="tight", facecolor="white")
plt.close()

# ----- 5. third vector in/out of plane -----
fig = plt.figure(figsize=(9.2, 4.2), dpi=160)
u_in = 0.7 * v + 0.5 * w  # in plane
u_out = np.array([0.3, 0.2, 1.6])  # out of plane

ax = fig.add_subplot(121, projection="3d")
setup_3d(ax)
plot_plane(ax, v, w)
quiver3(ax, v, "#1f77b4", "v")
quiver3(ax, w, "#ff7f0e", "w")
quiver3(ax, u_in, "#d62728", "u (in plane)")
ax.set_title("u in span(v,w): span stays the plane")

ax = fig.add_subplot(122, projection="3d")
setup_3d(ax)
plot_plane(ax, v, w, alpha=0.2)
# show swept copies of plane along u_out
for t in (-0.8, -0.3, 0.3, 0.8):
    corners = np.array(
        [
            -1.0 * v - 1.0 * w + t * u_out,
            1.0 * v - 1.0 * w + t * u_out,
            1.0 * v + 1.0 * w + t * u_out,
            -1.0 * v + 1.0 * w + t * u_out,
        ]
    )
    ax.add_collection3d(
        Poly3DCollection([corners], alpha=0.12, facecolor="#2ca02c", edgecolor="none")
    )
quiver3(ax, v, "#1f77b4", "v")
quiver3(ax, w, "#ff7f0e", "w")
quiver3(ax, u_out, "#d62728", "u (out)")
ax.set_title("u outside: scaling u sweeps the plane through space")

fig.suptitle("Adding a third vector", y=1.02, fontsize=12)
fig.tight_layout()
fig.savefig(OUT / "3b1b_ch02_span_3d_third.png", bbox_inches="tight", facecolor="white")
plt.close()

# ----- 6. dependent vs independent (2D schematic) -----
fig, axes = plt.subplots(1, 2, figsize=(8.6, 4.0), dpi=160)

ax = axes[0]
style_axes(ax, xlim=(-2.5, 3.5), ylim=(-2.0, 3.0))
p = np.array([1.6, 0.9])
q = np.array([-0.7, 1.5])
r = 0.8 * p + 0.6 * q  # dependent: in span
# plane-ish points
rng = np.random.default_rng(1)
for _ in range(60):
    s, t = rng.uniform(-1.0, 1.0, size=2)
    pt = s * p + t * q
    ax.plot(pt[0], pt[1], ".", color="#2ca02c", alpha=0.3, ms=4)
draw_arrow(ax, (0, 0), p, "#1f77b4")
draw_arrow(ax, (0, 0), q, "#ff7f0e")
draw_arrow(ax, (0, 0), r, "#d62728")
ax.text(1.75, 0.65, "p", color="#1f77b4")
ax.text(-1.15, 1.45, "q", color="#ff7f0e")
ax.text(1.05, 2.15, "r (redundant)", color="#d62728", fontsize=10)
ax.set_title("Linearly dependent")

ax = axes[1]
style_axes(ax, xlim=(-2.5, 3.5), ylim=(-2.0, 3.0))
p2 = np.array([1.6, 0.5])
q2 = np.array([-0.4, 1.6])
for _ in range(60):
    s, t = rng.uniform(-1.0, 1.0, size=2)
    pt = s * p2 + t * q2
    ax.plot(pt[0], pt[1], ".", color="#2ca02c", alpha=0.3, ms=4)
draw_arrow(ax, (0, 0), p2, "#1f77b4")
draw_arrow(ax, (0, 0), q2, "#ff7f0e")
ax.text(1.75, 0.25, "p", color="#1f77b4")
ax.text(-0.95, 1.55, "q", color="#ff7f0e")
ax.set_title("Linearly independent (in 2D: a basis of the plane)")

fig.suptitle("Dependence: does every vector add a new direction?", y=1.02, fontsize=12)
fig.tight_layout()
fig.savefig(OUT / "3b1b_ch02_dependent_independent.png", bbox_inches="tight", facecolor="white")
plt.close()

print("wrote figures to", OUT)
for name in [
    "3b1b_ch02_std_basis_combo.png",
    "3b1b_ch02_alt_basis_combo.png",
    "3b1b_ch02_span_2d_cases.png",
    "3b1b_ch02_span_3d_plane.png",
    "3b1b_ch02_span_3d_third.png",
    "3b1b_ch02_dependent_independent.png",
]:
    p = OUT / name
    print(p.name, "OK" if p.exists() else "MISSING", p.stat().st_size if p.exists() else 0)
