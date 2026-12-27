#!/usr/bin/env python3
"""
PyMuPDF helper for rendering original paper PDF pages and cropping high-DPI figures & tables.
"""

from pathlib import Path
import pymupdf
from PIL import Image, ImageOps


def render_pdf_pages(pdf_path: Path, out_dir: Path, dpi: int = 200) -> list[Path]:
    out_dir.mkdir(parents=True, exist_ok=True)
    doc = pymupdf.open(str(pdf_path))
    paths = []
    for idx, page in enumerate(doc):
        pix = page.get_pixmap(dpi=dpi, alpha=False)
        out_p = out_dir / f"page_{idx + 1:02d}.png"
        pix.save(str(out_p))
        paths.append(out_p)
    doc.close()
    return paths


def crop_pdf_region(
    pdf_path: Path,
    page_num_1based: int,
    rect_frac: tuple[float, float, float, float],
    out_path: Path,
    dpi: int = 300,
    pad_px: int = 24,
) -> Path:
    """
    Crop a fractional region (x0, y0, x1, y1) in [0, 1] from a 1-indexed PDF page at high DPI,
    adding crisp white padding so it looks clean inside dark cloud-seminar slides.
    """
    out_path.parent.mkdir(parents=True, exist_ok=True)
    doc = pymupdf.open(str(pdf_path))
    page = doc[page_num_1based - 1]
    r = page.rect
    clip = pymupdf.Rect(
        r.x0 + rect_frac[0] * r.width,
        r.y0 + rect_frac[1] * r.height,
        r.x0 + rect_frac[2] * r.width,
        r.y0 + rect_frac[3] * r.height,
    )
    pix = page.get_pixmap(dpi=dpi, clip=clip, alpha=False)
    img = Image.frombytes("RGB", [pix.width, pix.height], pix.samples)
    if pad_px > 0:
        img = ImageOps.expand(img, border=pad_px, fill="#FFFFFF")
    img.save(str(out_path))
    doc.close()
    return out_path
