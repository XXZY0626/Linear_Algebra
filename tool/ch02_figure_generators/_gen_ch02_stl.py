"""Generate compact ASCII STL meshes for Ch2 span figure (GitHub ```stl fences)."""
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


def add_plane(facets: list[str], v: np.ndarray, w: np.ndarray, scale: float = 1.55, half_t: float = 0.07) -> None:
    """Thin parallelogram slab around span{v,w}."""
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
    # top / bottom
    _tri(facets, top[0], top[1], top[2])
    _tri(facets, top[0], top[2], top[3])
    _tri(facets, bot[0], bot[2], bot[1])
    _tri(facets, bot[0], bot[3], bot[2])
    # sides
    for i in range(4):
        j = (i + 1) % 4
        _tri(facets, bot[i], bot[j], top[j])
        _tri(facets, bot[i], top[j], top[i])


def add_arrow(facets: list[str], tip: np.ndarray, shaft_r: float = 0.07, head_r: float = 0.13, head_frac: float = 0.24, sides: int = 8) -> None:
    """Arrow from origin to tip as prism + pyramid (low facet count)."""
    length = float(np.linalg.norm(tip))
    if length < 1e-9:
        return
    d = tip / length
    # orthonormal basis
    helper = np.array([0.0, 0.0, 1.0]) if abs(d[2]) < 0.9 else np.array([0.0, 1.0, 0.0])
    e1 = np.cross(d, helper)
    e1 /= np.linalg.norm(e1)
    e2 = np.cross(d, e1)
    head_len = head_frac * length
    shaft_len = length - head_len
    base_center = shaft_len * d
    tip_pt = tip.copy()

    def ring(center: np.ndarray, radius: float) -> list[np.ndarray]:
        pts = []
        for k in range(sides):
            ang = 2 * np.pi * k / sides
            pts.append(center + radius * (np.cos(ang) * e1 + np.sin(ang) * e2))
        return pts

    # shaft: origin disk + side + end disk at base_center
    o_ring = ring(np.zeros(3), shaft_r)
    b_ring = ring(base_center, shaft_r)
    origin = np.zeros(3)
    for k in range(sides):
        k2 = (k + 1) % sides
        _tri(facets, origin, o_ring[k2], o_ring[k])  # base cap
        _tri(facets, o_ring[k], b_ring[k], b_ring[k2])
        _tri(facets, o_ring[k], b_ring[k2], o_ring[k2])
        _tri(facets, base_center, b_ring[k], b_ring[k2])  # shaft end (under head)

    # head pyramid
    h_ring = ring(base_center, head_r)
    for k in range(sides):
        k2 = (k + 1) % sides
        _tri(facets, tip_pt, h_ring[k], h_ring[k2])
        _tri(facets, base_center, h_ring[k2], h_ring[k])


def write_stl(path: Path, name: str, facets: list[str]) -> None:
    body = "".join(facets)
    text = f"solid {name}\n{body}endsolid {name}\n"
    path.write_text(text, encoding="utf-8")
    print(f"wrote {path}  facets≈{body.count('facet normal')}  bytes={path.stat().st_size}")


def build(u: np.ndarray, name: str, filename: str) -> Path:
    facets: list[str] = []
    add_plane(facets, V, W)
    add_arrow(facets, V)
    add_arrow(facets, W)
    add_arrow(facets, u)
    path = OUT / filename
    write_stl(path, name, facets)
    return path


p_in = build(U_IN, "span_u_in_plane", "3b1b_ch02_span_3d_u_in_plane.stl")
p_out = build(U_OUT, "span_u_out_plane", "3b1b_ch02_span_3d_u_out_plane.stl")


def sync_md_stl_fences(md_path: Path, replacements: list[tuple[str, str]]) -> None:
    """Replace ```stl ... endsolid NAME ``` blocks in the chapter note."""
    import re

    text = md_path.read_text(encoding="utf-8")
    for solid_name, stl_body in replacements:
        pattern = rf"```stl\nsolid {re.escape(solid_name)}\n.*?endsolid {re.escape(solid_name)}\n```"
        fence = f"```stl\n{stl_body.strip()}\n```"
        new_text, n = re.subn(pattern, fence, text, count=1, flags=re.DOTALL)
        if n != 1:
            raise RuntimeError(f"md 中未唯一匹配 stl 块: {solid_name} (matches={n})")
        text = new_text
    md_path.write_text(text, encoding="utf-8")
    print("synced", md_path, "bytes", md_path.stat().st_size)


md = HERE / "Linear_Combinations_Span_Bases.md"
if md.exists():
    sync_md_stl_fences(
        md,
        [
            ("span_u_in_plane", p_in.read_text(encoding="utf-8")),
            ("span_u_out_plane", p_out.read_text(encoding="utf-8")),
        ],
    )
else:
    print("skip md sync: missing", md)
