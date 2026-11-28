#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.12"
# dependencies = [
#     "pillow>=11.0.0",
# ]
# ///
"""Parallel batch image resizer & format converter using Pillow and ProcessPoolExecutor."""

import argparse
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

from PIL import Image

SUPPORTED_EXTENSIONS = {".png", ".jpg", ".jpeg", ".bmp", ".webp"}


def process_single_image(task: tuple[Path, Path, int, str]) -> tuple[str, int, int]:
    src_path, dst_dir, max_width, target_format = task
    with Image.open(src_path) as img:
        orig_w, orig_h = img.size
        if orig_w > max_width:
            ratio = max_width / float(orig_w)
            new_size = (max_width, max(1, int(orig_h * ratio)))
            resized = img.resize(new_size, Image.Resampling.LANCZOS)
        else:
            resized = img.copy()

        ext = target_format.lower()
        out_path = dst_dir / f"{src_path.stem}.{ext}"
        if ext in {"jpg", "jpeg"} and resized.mode in {"RGBA", "P"}:
            resized = resized.convert("RGB")
        resized.save(out_path)
        return out_path.name, resized.width, resized.height


def batch_resize(input_dir: Path, output_dir: Path, max_width: int = 800, fmt: str = "webp") -> list[tuple[str, int, int]]:
    output_dir.mkdir(parents=True, exist_ok=True)
    images = sorted(
        p for p in input_dir.iterdir() if p.is_file() and p.suffix.lower() in SUPPORTED_EXTENSIONS
    )
    if not images:
        return []

    tasks = [(img_path, output_dir, max_width, fmt) for img_path in images]
    with ProcessPoolExecutor() as executor:
        return list(executor.map(process_single_image, tasks))


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Resize and convert images in parallel using multiple CPU cores."
    )
    parser.add_argument("input_dir", type=Path, help="Directory containing source images")
    parser.add_argument(
        "-o",
        "--output-dir",
        type=Path,
        default=Path("resized_output"),
        help="Destination directory (default: ./resized_output)",
    )
    parser.add_argument(
        "-w",
        "--max-width",
        type=int,
        default=800,
        help="Maximum width in pixels preserving aspect ratio (default: 800)",
    )
    parser.add_argument(
        "-f",
        "--format",
        choices=["webp", "png", "jpg"],
        default="webp",
        help="Target output format (default: webp)",
    )
    args = parser.parse_args()

    if not args.input_dir.is_dir():
        parser.error(f"Input directory not found: {args.input_dir}")

    processed = batch_resize(args.input_dir, args.output_dir, args.max_width, args.format)
    for filename, w, h in processed:
        print(f"Saved {filename} ({w}x{h})")
    print(f"Total processed: {len(processed)} image(s) -> '{args.output_dir}'")


if __name__ == "__main__":
    main()
