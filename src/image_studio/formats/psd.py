"""Layered PSD reader/writer built on the open-source ``psd-tools`` library (MIT).

PSD is a widely supported layered file format (also read by GIMP, Krita, Affinity Photo and Photopea).
This module writes and reads it in pure Python; no third-party image editor is needed or used.

Written: raster layers with position, opacity, visibility and blend mode, nested groups (with
pass-through or explicit blend modes) and a merged composite. Layer masks are baked into layer alpha
(reported as a warning); the project's ``project.json`` remains the lossless, fully editable master.
Read: pixel/type/shape/smart-object layers are rendered to raster (masks and layer styles applied),
groups keep their structure; adjustment and fill layers without pixels are skipped.
"""

from __future__ import annotations

from pathlib import Path
from typing import Any

import numpy as np
from PIL import Image

from ..errors import UnsupportedOperationError

MAX_SIDE = 30000  # PSD (not PSB) limit


def available() -> bool:
    try:
        import psd_tools  # noqa: F401
        return True
    except Exception:
        return False


def _require():
    if not available():
        raise UnsupportedOperationError("PSD support needs the optional 'psd-tools' package",
                                        hint='pip install "agent-image-studio[psd]"')


def write_psd(spec: dict[str, Any], out_path: Path) -> dict[str, Any]:
    _require()
    from psd_tools import PSDImage
    from psd_tools.api.layers import Group, PixelLayer
    from psd_tools.constants import BlendMode

    w, h = int(spec["width"]), int(spec["height"])
    if max(w, h) > MAX_SIDE:
        raise UnsupportedOperationError(f"PSD files are limited to {MAX_SIDE}px per side")
    warnings: list[str] = []
    counter = [0]
    psd = PSDImage.new("RGBA", (w, h))

    def mode_of(item: dict[str, Any]):
        mode = item.get("blend_mode", "normal")
        try:
            return BlendMode[mode.upper()]
        except KeyError:
            warnings.append(f"Blend mode '{mode}' of '{item['name']}' is not in PSD; exported as normal")
            return BlendMode.NORMAL

    def add(parent, items: list[dict[str, Any]]):
        for item in reversed(items):  # spec items are top -> bottom; psd-tools appends bottom -> top
            if item.get("kind") == "group":
                g = Group.new(parent, item["name"])
                add(g, item.get("children", []))
                g.blend_mode = mode_of(item) if item.get("blend_mode") else BlendMode.PASS_THROUGH
            else:
                masked = item.get("png_masked") if item.get("mask_png") and item.get("mask_enabled", True) else None
                if masked:
                    warnings.append(f"Mask of '{item['name']}' baked into alpha in the PSD")
                img = Image.open(masked or item["png"]).convert("RGBA")
                g = PixelLayer.frompil(img, parent, item["name"], int(item["y"]), int(item["x"]))
                g.blend_mode = mode_of(item)
                counter[0] += 1
            g.opacity = int(round(max(0.0, min(1.0, float(item.get("opacity", 1.0)))) * 255))
            g.visible = bool(item.get("visible", True))

    add(psd, spec["layers"])
    out_path.parent.mkdir(parents=True, exist_ok=True)
    tmp = out_path.with_suffix(".psd.tmp")
    psd.save(str(tmp))
    tmp.replace(out_path)
    return {"layers_written": counter[0], "warnings": warnings}


def read_psd(path: Path, work_dir: Path):
    _require()
    from psd_tools import PSDImage

    from ..backends.base import ImportedDocument, ImportedLayer

    work_dir.mkdir(parents=True, exist_ok=True)
    psd = PSDImage.open(str(path))
    counter = [0]

    def parse(container) -> list[ImportedLayer]:
        out: list[ImportedLayer] = []
        for layer in reversed(list(container)):  # return top -> bottom
            mode = getattr(layer.blend_mode, "name", "NORMAL").lower()
            common = dict(name=layer.name or "Layer", visible=bool(layer.visible),
                          opacity=float(layer.opacity) / 255.0, blend_mode=mode)
            if layer.is_group():
                out.append(ImportedLayer(kind="group", x=0, y=0, png=None, children=parse(layer), **common))
                continue
            if layer.width <= 0 or layer.height <= 0:
                continue  # adjustment / empty fill layers carry no pixels
            img = layer.topil() if layer.has_pixels() else None
            x0, y0 = layer.left, layer.top
            if img is None:  # type/shape layers: render them; composite() includes opacity, so undo it
                try:
                    img = layer.composite(force=True)
                except Exception:  # vector rendering needs psd-tools[composite]; skip rather than fail
                    img = None
                if img is None:
                    continue
                x0, y0 = layer.bbox[0], layer.bbox[1]
                common["opacity"] = 1.0
            rgba = np.array(img.convert("RGBA"))
            if layer.has_mask() and not layer.mask.disabled:
                rgba = _bake_mask(rgba, layer, x0, y0)
            counter[0] += 1
            target = work_dir / f"psd_layer_{counter[0]:04d}.png"
            Image.fromarray(rgba, "RGBA").save(target)
            out.append(ImportedLayer(kind="raster", x=int(x0), y=int(y0), png=target, **common))
        return out

    layers = parse(psd)
    if not layers:  # flat PSD: use the merged image
        target = work_dir / "psd_composite.png"
        np_img = np.asarray(psd.composite().convert("RGBA"))
        Image.fromarray(np_img, "RGBA").save(target)
        layers = [ImportedLayer(name="Background", kind="raster", x=0, y=0, png=target)]
    return ImportedDocument(width=psd.width, height=psd.height, layers=layers, resolution=72.0)


def _bake_mask(rgba: np.ndarray, layer, x0: int, y0: int) -> np.ndarray:
    """Multiply a PSD user mask (own bounds + background colour) into the layer alpha."""
    mask = layer.mask
    m_img = mask.topil()
    h, w = rgba.shape[:2]
    full = np.full((h, w), float(mask.background_color) / 255.0, np.float32)
    if m_img is not None:
        m = np.asarray(m_img.convert("L"), np.float32) / 255.0
        mx, my = mask.left - x0, mask.top - y0
        sx0, sy0 = max(0, -mx), max(0, -my)
        dx0, dy0 = max(0, mx), max(0, my)
        cw = min(m.shape[1] - sx0, w - dx0)
        ch = min(m.shape[0] - sy0, h - dy0)
        if cw > 0 and ch > 0:
            full[dy0:dy0 + ch, dx0:dx0 + cw] = m[sy0:sy0 + ch, sx0:sx0 + cw]
    out = rgba.copy()
    out[..., 3] = (out[..., 3].astype(np.float32) * full + 0.5).astype(np.uint8)
    return out
