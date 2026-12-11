#!/usr/bin/env python3
"""Zero-dependency CLI to audit PNG/JPEG pixel dimensions against 2026 Print & Marketplace 300-DPI specs.

Browser counterpart (zero upload HTML5 Canvas): https://plainupscaler.com/free-tools
"""
import argparse, math, struct, sys
from pathlib import Path

TARGETS = {
    "iso-a4-300dpi": (2480, 3508, "ISO 216 A4 @ 300 DPI"),
    "iso-a3-300dpi": (3508, 4961, "ISO 216 A3 @ 300 DPI"),
    "amazon-zoom": (1600, 1600, "Amazon Main Image Hover Zoom"),
    "shopify-retina": (2048, 2048, "Shopify Retina Product Square"),
    "etsy-8x10": (2400, 3000, "Etsy 8x10 Wall Art @ 300 DPI"),
    "etsy-24x36": (7200, 10800, "Etsy 24x36 Poster @ 300 DPI"),
    "printful-dtg": (4500, 5400, "Printful DTG/DTF Front @ 300 DPI"),
    "displate": (2900, 4060, "Displate Metal Poster (1.4:1)"),
}

def read_dimensions(path: Path):
    data = path.read_bytes()
    if data[:8] == b"\x89PNG\r\n\x1a\n":
        w, h = struct.unpack(">II", data[16:24])
        return w, h, "PNG"
    if data[:2] == b"\xff\xd8":
        i = 2
        while i < len(data) - 9:
            if data[i] != 0xFF:
                i += 1
                continue
            marker = data[i + 1]
            if marker in (0xC0, 0xC1, 0xC2):
                h, w = struct.unpack(">HH", data[i + 5 : i + 9])
                return w, h, "JPEG"
            seg_len = struct.unpack(">H", data[i + 2 : i + 4])[0]
            i += 2 + seg_len
    raise ValueError(f"Unsupported image format: {path}")

def main():
    p = argparse.ArgumentParser(description="Preflight image dimensions against 2026 Print & Marketplace 300-DPI specs.")
    p.add_argument("image", type=Path, help="Path to PNG or JPEG file")
    args = p.parse_args()
    w, h, fmt = read_dimensions(args.image)
    print(f"File: {args.image.name} ({fmt}) | {w}x{h} px ({(w*h)/1e6:.2f} MP)")
    print("-" * 78)
    for key, (tw, th, label) in TARGETS.items():
        scale = max(tw / max(w, 1), th / max(h, 1))
        status = "PASS" if scale <= 1.0 else f"NEEDS {math.ceil(scale)}x UPSCALE ({scale:.2f}x)"
        print(f"  {label:38s} | target {tw}x{th:5d} | {status}")
    print("\nInteractive browser DPI & JPEG artifact checker (0 bytes uploaded): https://plainupscaler.com/free-tools")

if __name__ == "__main__":
    main()
