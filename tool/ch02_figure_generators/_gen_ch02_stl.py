"""Generate compact ASCII STL meshes for Ch2 span figure (assets only).

Writes ``assets/figures/3b1b_ch02_span_3d_u_{in,out}_plane.stl``.
Chapter notes may link to these files; do not paste STL into Markdown fences.

GitHub's STL viewer is monochrome CAD — thicker arrows + XYZ axis rods improve
silhouette only; they will never match the colored PNG / Plotly pages.
"""
from __future__ import annotations

from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent


def repo_root() -> Path:
    for folder in (HERE, *HERE.parents):
        if (folder / "assets").is_dir() and (folder / "notebooks").is_dir():
            return folder
    raise FileNotFoundError("请在 Linear_Algebra 仓库内运行")


ROOT = repo_root()
OUT = ROOT / "assets" / "figures"
OUT.mkdir(parents=True, exist_ok=True)

# Same geometry as notebook / PNG
V = np.array([1.2, 0.2, 0.1], dtype=float)
W = np.array([0.2, 1.1, 0.3], dtype=float)
U_IN = 0.7 * V + 0.5 * W
U_OUT = np.array([0.3, 0.2, 1.4], dtype=float)


def _tri(facets: list[str], a: np.ndarray, b: np.ndarray, c: np.ndarray) -> None:
    n = np.cross(b - a, c - a)
    norm = np.linalg.norm(n)
    if norm < 1e-12:
        return
    n = n / norm
    facets.append(
        "  facet normal {0:.4f} {1:.4f} {2:.4f}\n"
        "    outer loop\n"
        "      vertex {3:.4f} {4:.4f} {5:.4f}\n"
        "      vertex {6:.4f} {7:.4f} {8:.4f}\n"
        "      vertex {9:.4f} {10:.4f} {11:.4f}\n"
        "    endloop\n"
        "  endfacet\n".format(
            n[0], n[1], n[2], a[0], a[1], a[2], b[0], b[1], b[2], c[0], c[1], c[2]
        )
    )


def add_plane(
    facets: list[str],
    v: np.ndarray,
    w: np.ndarray,
    scale: float = 1.35,
    half_t: float = 0.045,
) -> None:
    """Thin parallelogram slab around span{v,w} (slightly tighter bbox)."""
    n = np.cross(v, w)
    n = n / (np.linalg.norm(n) + 1e-12)
    corners = [
        -scale * v - scale * w,
        scale * v - scale * w,
        scale * v + scale * w,
        -scale * v + scale * w,
    ]
    top = [c + half_t * n for c in corners]
    bot = [c - half_t * n for c in corners]
    _tri(facets, top[0], top[1], top[2])
    _tri(facets, top[0], top[2], top[3])
    _tri(facets, bot[0], bot[2], bot[1])
    _tri(facets, bot[0], bot[3], bot[2])
    for i in range(4):
        j = (i + 1) % 4
        _tri(facets, bot[i], bot[j], top[j])
        _tri(facets, bot[i], top[j], top[i])


def add_arrow(
    facets: list[str],
    tip: np.ndarray,
    shaft_r: float = 0.11,
    head_r: float = 0.20,
    head_frac: float = 0.28,
    sides: int = 10,
) -> None:
    """Arrow from origin to tip as prism + pyramid (thicker for GH silhouette)."""
    length = float(np.linalg.norm(tip))
    if length < 1e-9:
        return
    d = tip / length
    helper = np.array([0.0, 0.0, 1.0]) if abs(d[2]) < 0.9 else np.array([0.0, 1.0, 0.0])
    e1 = np.cross(d, helper)
    e1 /= np.linalg.norm(e1)
    e2 = np.cross(d, e1)
    head_len = head_frac * length
    shaft_len = max(length - head_len, 1e-6)
    base_center = shaft_len * d
    tip_pt = tip.copy()

    def ring(center: np.ndarray, radius: float) -> list[np.ndarray]:
        pts = []
        for k in range(sides):
            ang = 2 * np.pi * k / sides
            pts.append(center + radius * (np.cos(ang) * e1 + np.sin(ang) * e2))
        return pts

    o_ring = ring(np.zeros(3), shaft_r)
    b_ring = ring(base_center, shaft_r)
    origin = np.zeros(3)
    for k in range(sides):
        k2 = (k + 1) % sides
        _tri(facets, origin, o_ring[k2], o_ring[k])
        _tri(facets, o_ring[k], b_ring[k], b_ring[k2])
        _tri(facets, o_ring[k], b_ring[k2], o_ring[k2])
        _tri(facets, base_center, b_ring[k], b_ring[k2])

    h_ring = ring(base_center, head_r)
    for k in range(sides):
        k2 = (k + 1) % sides
        _tri(facets, tip_pt, h_ring[k], h_ring[k2])
        _tri(facets, base_center, h_ring[k2], h_ring[k])


def add_axis_rod(
    facets: list[str],
    direction: np.ndarray,
    length: float = 2.05,
    radius: float = 0.035,
    sides: int = 8,
) -> None:
    """Thin cylinder along ±direction through origin (XYZ frame cue)."""
    d = direction / (np.linalg.norm(direction) + 1e-12)
    helper = np.array([0.0, 0.0, 1.0]) if abs(d[2]) < 0.9 else np.array([0.0, 1.0, 0.0])
    e1 = np.cross(d, helper)
    e1 /= np.linalg.norm(e1) + 1e-12
    e2 = np.cross(d, e1)
    p0 = -length * d
    p1 = length * d

    def ring(center: np.ndarray) -> list[np.ndarray]:
        pts = []
        for k in range(sides):
            ang = 2 * np.pi * k / sides
            pts.append(center + radius * (np.cos(ang) * e1 + np.sin(ang) * e2))
        return pts

    r0, r1 = ring(p0), ring(p1)
    for k in range(sides):
        k2 = (k + 1) % sides
        _tri(facets, r0[k], r1[k], r1[k2])
        _tri(facets, r0[k], r1[k2], r0[k2])
        _tri(facets, p0, r0[k2], r0[k])
        _tri(facets, p1, r1[k], r1[k2])


def add_axes(facets: list[str]) -> None:
    add_axis_rod(facets, np.array([1.0, 0.0, 0.0]))
    add_axis_rod(facets, np.array([0.0, 1.0, 0.0]))
    add_axis_rod(facets, np.array([0.0, 0.0, 1.0]))


def write_stl(path: Path, name: str, facets: list[str]) -> None:
    body = "".join(facets)
    text = f"solid {name}\n{body}endsolid {name}\n"
    path.write_text(text, encoding="utf-8")
    print(f"wrote {path}  facets≈{body.count('facet normal')}  bytes={path.stat().st_size}")


def build(u: np.ndarray, name: str, filename: str) -> Path:
    facets: list[str] = []
    add_axes(facets)
    add_plane(facets, V, W)
    add_arrow(facets, V)
    add_arrow(facets, W)
    add_arrow(facets, u, shaft_r=0.13, head_r=0.24)  # u slightly thicker
    path = OUT / filename
    write_stl(path, name, facets)
    return path


p_in = build(U_IN, "span_u_in_plane", "3b1b_ch02_span_3d_u_in_plane.stl")
p_out = build(U_OUT, "span_u_out_plane", "3b1b_ch02_span_3d_u_out_plane.stl")

print("assets only (no md fence sync):", p_in.name, p_out.name)
