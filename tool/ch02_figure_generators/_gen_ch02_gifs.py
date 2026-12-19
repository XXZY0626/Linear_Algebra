"""Generate high-resolution, colored animated 3D GIFs for Ch2.

These GIFs render inline with zero clicks on BOTH GitHub `.md` blob preview
(where JS/iframe/Plotly are blocked by GitHub's sanitizer/CSP) and Obsidian.
Vectors match `_gen_ch02_interactive_html.py`.

Outputs:
  assets/figures/3b1b_ch02_span_3d_plane_orbit.gif
  assets/figures/3b1b_ch02_span_3d_sweep_orbit.gif
"""
from __future__ import annotations

from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
import numpy as np
from PIL import Image


def repo_root() -> Path:
    here = Path(__file__).resolve().parent
    for folder in (here, *here.parents):
        if (folder / "assets").is_dir() and (folder / "notebooks").is_dir():
            return folder
    raise FileNotFoundError("请在 Linear_Algebra 仓库内运行")


ROOT = repo_root()
FIG_DIR = ROOT / "assets" / "figures"
FIG_DIR.mkdir(parents=True, exist_ok=True)

# Match _gen_ch02_interactive_html.py
V = np.array([1.2, 0.2, 0.1])
W = np.array([0.2, 1.1, 0.3])
U_OUT = np.array([0.3, 0.2, 1.4])
U_IN = 0.65 * V + 0.55 * W  # lies strictly in span{v, w}


def _plane_quad(origin: np.ndarray, v: np.ndarray, w: np.ndarray, s: float = 1.5) -> np.ndarray:
    return np.array([
        origin - s * v - s * w,
        origin + s * v - s * w,
        origin + s * v + s * w,
        origin - s * v + s * w,
    ])


def _draw_vec(ax, origin, vec, color, lw=2.4, label=None, offset=None, alpha=1.0):
    ax.quiver(
        origin[0], origin[1], origin[2],
        vec[0], vec[1], vec[2],
        color=color, linewidth=lw, arrow_length_ratio=0.14, alpha=alpha,
    )
    if label:
        tip = origin + vec + (offset if offset is not None else np.zeros(3))
        ax.text(tip[0], tip[1], tip[2], label, color=color, fontsize=10, fontweight="bold")


def _style_ax(ax, lim=2.3, title=""):
    ax.set_xlim(-lim, lim)
    ax.set_ylim(-lim, lim)
    ax.set_zlim(-lim, lim)
    ax.set_xlabel("x", fontsize=8, labelpad=1)
    ax.set_ylabel("y", fontsize=8, labelpad=1)
    ax.set_zlabel("z", fontsize=8, labelpad=1)
    ax.tick_params(labelsize=7, pad=0)
    ax.xaxis.pane.fill = False
    ax.yaxis.pane.fill = False
    ax.zaxis.pane.fill = False
    ax.xaxis.pane.set_edgecolor("#e0e0e0")
    ax.yaxis.pane.set_edgecolor("#e0e0e0")
    ax.zaxis.pane.set_edgecolor("#e0e0e0")
    ax.grid(True, linestyle="--", linewidth=0.4, alpha=0.5)
    if title:
        ax.set_title(title, fontsize=10.5, pad=6)


def _fig_to_pil(fig) -> Image.Image:
    fig.canvas.draw()
    buf = np.asarray(fig.canvas.buffer_rgba())
    return Image.fromarray(buf[:, :, :3].copy(), mode="RGB")


def generate_plane_gif(n_frames: int = 48) -> Path:
    out_path = FIG_DIR / "3b1b_ch02_span_3d_plane_orbit.gif"
    frames: list[Image.Image] = []
    fig = plt.figure(figsize=(5.6, 4.6), dpi=110)
    ax = fig.add_subplot(111, projection="3d")
    fig.patch.set_facecolor("white")

    quad = _plane_quad(np.zeros(3), V, W, s=1.45)

    for i in range(n_frames):
        t = 2 * np.pi * i / n_frames
        a = 1.15 * np.cos(t)
        b = 1.05 * np.sin(t)
        av = a * V
        bw = b * W
        p = av + bw
        azim = 28 + 360 * i / n_frames

        ax.cla()
        _style_ax(ax, lim=2.2, title=f"span{{v, w}}  |  a = {a:+.2f}, b = {b:+.2f}")
        ax.view_init(elev=22, azim=azim)

        poly = Poly3DCollection([quad], facecolors="#2ca02c", alpha=0.18, edgecolors="#2ca02c", linewidths=0.7)
        ax.add_collection3d(poly)

        # Parallelogram dashed guides
        ax.plot([av[0], p[0]], [av[1], p[1]], [av[2], p[2]], color="#1f77b4", linestyle=":", linewidth=1.3, alpha=0.8)
        ax.plot([bw[0], p[0]], [bw[1], p[1]], [bw[2], p[2]], color="#ff7f0e", linestyle=":", linewidth=1.3, alpha=0.8)

        _draw_vec(ax, np.zeros(3), V, "#1f77b4", lw=2.3, label="v")
        _draw_vec(ax, np.zeros(3), W, "#ff7f0e", lw=2.3, label="w")
        _draw_vec(ax, np.zeros(3), p, "#2ca02c", lw=2.8, label="a·v+b·w")
        ax.scatter([p[0]], [p[1]], [p[2]], color="#2ca02c", s=38, depthshade=False)

        fig.tight_layout(pad=0.6)
        frames.append(_fig_to_pil(fig))

    plt.close(fig)
    frames[0].save(
        out_path,
        save_all=True,
        append_images=frames[1:],
        duration=110,
        loop=0,
        optimize=True,
    )
    print(f"saved {out_path} ({out_path.stat().st_size / 1024:.1f} KB, {len(frames)} frames)")
    return out_path


def generate_sweep_gif(n_frames: int = 44) -> Path:
    out_path = FIG_DIR / "3b1b_ch02_span_3d_sweep_orbit.gif"
    frames: list[Image.Image] = []
    fig = plt.figure(figsize=(8.6, 4.1), dpi=105)
    ax1 = fig.add_subplot(121, projection="3d")
    ax2 = fig.add_subplot(122, projection="3d")
    fig.patch.set_facecolor("white")

    base_quad = _plane_quad(np.zeros(3), V, W, s=1.25)

    for i in range(n_frames):
        t = 2 * np.pi * i / n_frames
        c = 1.1 * np.sin(t)
        azim = 24 + 55 * np.sin(t * 0.5)

        # Left: u IN plane -> span unchanged
        ax1.cla()
        _style_ax(ax1, lim=2.3, title=f"u in plane  |  c = {c:+.2f} (unchanged)")
        ax1.view_init(elev=22, azim=azim)
        ax1.add_collection3d(Poly3DCollection([base_quad], facecolors="#2ca02c", alpha=0.20, edgecolors="#2ca02c", linewidths=0.7))
        _draw_vec(ax1, np.zeros(3), V, "#1f77b4", lw=2.0, label="v")
        _draw_vec(ax1, np.zeros(3), W, "#ff7f0e", lw=2.0, label="w")
        _draw_vec(ax1, np.zeros(3), U_IN, "#d62728", lw=2.0, alpha=0.45, label="u")
        cu_in = c * U_IN
        ax1.scatter([cu_in[0]], [cu_in[1]], [cu_in[2]], color="#d62728", s=40, depthshade=False)

        # Right: u OUT of plane -> plane translates & sweeps R^3
        ax2.cla()
        _style_ax(ax2, lim=2.3, title=f"u out of plane  |  c = {c:+.2f} (sweeps R³)")
        ax2.view_init(elev=22, azim=azim)
        ax2.add_collection3d(Poly3DCollection([base_quad], facecolors="#2ca02c", alpha=0.10, edgecolors="#2ca02c", linewidths=0.5))
        cu_out = c * U_OUT
        shifted = _plane_quad(cu_out, V, W, s=1.25)
        ax2.add_collection3d(Poly3DCollection([shifted], facecolors="#9467bd", alpha=0.24, edgecolors="#9467bd", linewidths=0.8))
        _draw_vec(ax2, np.zeros(3), V, "#1f77b4", lw=2.0, label="v")
        _draw_vec(ax2, np.zeros(3), W, "#ff7f0e", lw=2.0, label="w")
        _draw_vec(ax2, np.zeros(3), U_OUT, "#d62728", lw=2.0, alpha=0.45, label="u")
        _draw_vec(ax2, np.zeros(3), cu_out, "#9467bd", lw=2.4)
        ax2.scatter([cu_out[0]], [cu_out[1]], [cu_out[2]], color="#9467bd", s=40, depthshade=False)

        fig.tight_layout(pad=0.8)
        frames.append(_fig_to_pil(fig))

    plt.close(fig)
    frames[0].save(
        out_path,
        save_all=True,
        append_images=frames[1:],
        duration=110,
        loop=0,
        optimize=True,
    )
    print(f"saved {out_path} ({out_path.stat().st_size / 1024:.1f} KB, {len(frames)} frames)")
    return out_path


if __name__ == "__main__":
    generate_plane_gif()
    generate_sweep_gif()
