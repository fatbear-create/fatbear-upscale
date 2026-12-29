"""FatBear Upscale — local image upscaling with detail enhancement.

No uploads, no accounts, no API keys: everything runs on your machine.
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

from PIL import Image, ImageEnhance, ImageFilter

__version__ = "0.1.0"

MODES = {
    # mode: (sharpen_radius, sharpen_percent, contrast, color)
    "general": (2.0, 120, 1.03, 1.02),
    "portrait": (1.6, 90, 1.02, 1.03),
    "anime": (2.4, 150, 1.05, 1.06),
    "text": (1.2, 180, 1.08, 1.00),
}
TARGETS = {"4k": 3840, "8k": 7680}
SUPPORTED = {".jpg", ".jpeg", ".png", ".webp", ".bmp"}


def target_size(width: int, height: int, scale: float | None = None,
                target: str | None = None) -> tuple[int, int]:
    if target:
        long_edge = TARGETS[target.lower()]
        factor = long_edge / max(width, height)
        if factor <= 1:
            factor = 1.0
    else:
        factor = scale or 2.0
    return max(1, round(width * factor)), max(1, round(height * factor))


def upscale_image(img: Image.Image, scale: float | None = None,
                  target: str | None = None, mode: str = "general") -> Image.Image:
    if mode not in MODES:
        raise ValueError(f"unknown mode {mode!r}, choose from {sorted(MODES)}")
    radius, percent, contrast, color = MODES[mode]
    work = img.convert("RGB")
    # Gentle denoise before enlarging so noise is not amplified.
    work = work.filter(ImageFilter.MedianFilter(size=3))
    size = target_size(work.width, work.height, scale, target)
    if size != work.size:
        work = work.resize(size, Image.LANCZOS)
    work = work.filter(ImageFilter.UnsharpMask(radius=radius, percent=percent, threshold=2))
    work = ImageEnhance.Contrast(work).enhance(contrast)
    work = ImageEnhance.Color(work).enhance(color)
    return work


def upscale_file(src: Path, dst: Path, **kwargs) -> Path:
    with Image.open(src) as img:
        out = upscale_image(img, **kwargs)
    dst.parent.mkdir(parents=True, exist_ok=True)
    save_kwargs = {"quality": 95} if dst.suffix.lower() in {".jpg", ".jpeg", ".webp"} else {}
    out.save(dst, **save_kwargs)
    return dst


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(prog="fatbear-upscale",
                                description="胖熊超分 · local image upscaler (2x/3x/4x, 4K/8K)")
    p.add_argument("inputs", nargs="+", help="image files or folders")
    p.add_argument("-o", "--output", default="upscaled", help="output folder")
    g = p.add_mutually_exclusive_group()
    g.add_argument("-s", "--scale", type=float, default=2.0, help="scale factor (default 2)")
    g.add_argument("-t", "--target", choices=["4k", "8k", "4K", "8K"], help="long-edge target")
    p.add_argument("-m", "--mode", choices=sorted(MODES), default="general")
    p.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    args = p.parse_args(argv)

    files: list[Path] = []
    for item in args.inputs:
        path = Path(item)
        if path.is_dir():
            files += sorted(f for f in path.iterdir() if f.suffix.lower() in SUPPORTED)
        elif path.is_file():
            files.append(path)
        else:
            print(f"skip (not found): {item}", file=sys.stderr)
    if not files:
        print("no supported images found", file=sys.stderr)
        return 1
    out_dir = Path(args.output)
    for src in files:
        dst = out_dir / f"{src.stem}_up{src.suffix.lower()}"
        upscale_file(src, dst, scale=args.scale, target=args.target, mode=args.mode)
        print(f"{src} -> {dst}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
