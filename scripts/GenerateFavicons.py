#!/usr/bin/env python3
"""
Generate the SkillStack web asset suite from the logo geometry.

One source of truth — the stacked-bars "S" mark defined below (the same
geometry as docs/assets/logo.svg) — generates every derived image the
site and docs need:

    favicon-16x16.png        favicon-32x32.png       favicon-96x96.png
    apple-touch-icon.png     android-chrome-192x192.png
    android-chrome-512x512.png
    favicon.ico              (multi-resolution 16+32+48, largest frame first)
    mstile-150x150.png       og-image.png (1200x630)
    support-qr.png           (the funding page QR code)

The suite is generated, never hand-collected: hand-collected suites
drift. The ICO writer receives the LARGEST frame as the base image so
Pillow keeps every requested size (a 16 px base silently ships a
single-frame ICO).

CLI:
  python scripts/GenerateFavicons.py
  python scripts/GenerateFavicons.py --output site/assets

Exit codes: 0 suite written, 1 failure, 2 Pillow missing.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

try:
  from PIL import Image, ImageDraw, ImageFont
except ImportError:
  print("Pillow is required: pip install Pillow")
  sys.exit(2)

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _SkillLib import SkillsRoot

# The brand palette (matches docs/assets/logo.svg).
DeepBlue = (30, 58, 138, 255)
AccentOrange = (249, 115, 22, 255)
White = (255, 255, 255, 255)
InkNavy = (15, 23, 42, 255)

# The PNG sizes the suite generates: (filename, pixel size, padded).
PngSizes = [
  ("favicon-16x16.png", 16, False),
  ("favicon-32x32.png", 32, False),
  ("favicon-96x96.png", 96, False),
  ("apple-touch-icon.png", 180, True),
  ("mstile-150x150.png", 150, True),
  ("android-chrome-192x192.png", 192, False),
  ("android-chrome-512x512.png", 512, False),
]

# The multi-resolution sizes packed into favicon.ico (largest first for the base frame).
IcoSizes = [(48, 48), (32, 32), (16, 16)]

# The funding URL encoded into the sponsor QR code.
FundingUrl = "https://www.buymeacoffee.com/hossammbalaha"


def DrawMark(size: int, padded: bool = False) -> Image.Image:
  """
  Draw the stacked-bars "S" mark on a deep-blue rounded square.

  Args:
    size (int): The canvas edge in pixels.
    padded (bool): When True, render on white with a margin (Microsoft
      tile style); when False, render edge-to-edge with transparency.

  Returns:
    Image.Image: The rendered RGBA mark.
  """
  # Create the canvas (transparent or opaque white for tile variants).
  if (padded):
    image = Image.new("RGBA", (size, size), White)
  else:
    image = Image.new("RGBA", (size, size), (0, 0, 0, 0))
  draw = ImageDraw.Draw(image)
  # The background square fills 88% of the canvas with rounded corners.
  bgMargin = int(size * 0.06)
  radius = max(2, int(size * 0.18))
  draw.rounded_rectangle([bgMargin, bgMargin, size - bgMargin, size - bgMargin], radius=radius, fill=DeepBlue)
  # The four bars live inside the inner safe area.
  inner = size - 2 * int(size * 0.22)
  left = int(size * 0.22)
  top = int(size * 0.24)
  barHeight = max(2, int(inner * 0.16))
  gap = max(1, int(inner * 0.10))
  barRadius = max(1, barHeight // 2)
  # Bar geometry as fractions of the inner width: top/bottom full width, middles alternating alignment.
  widths = [(1.00, 0.00), (0.62, 0.00), (0.62, 0.38), (1.00, 0.00)]
  for index, (widthFraction, offsetFraction) in enumerate(widths):
    yTop = top + index * (barHeight + gap)
    xStart = left + int(inner * offsetFraction)
    xEnd = left + int(inner * widthFraction)
    draw.rounded_rectangle([xStart, yTop, xEnd, yTop + barHeight], radius=barRadius, fill=AccentOrange)
  return image


def DrawOgImage(title: str, subtitle: str, stats: str) -> Image.Image:
  """
  Draw the 1200x630 Open Graph social card.

  Args:
    title (str): The card title.
    subtitle (str): The card subtitle line.
    stats (str): The stats line (skills, themes, maestro).

  Returns:
    Image.Image: The rendered card.
  """
  # Create the deep-navy gradient canvas.
  image = Image.new("RGBA", (1200, 630), InkNavy)
  draw = ImageDraw.Draw(image)
  # Paint a subtle diagonal gradient by layering translucent blues.
  for y in range(630):
    t = y / 630
    r = int(15 + 16 * t)
    g = int(23 + 35 * t)
    b = int(42 + 96 * t)
    draw.line([(0, y), (1200, y)], fill=(r, g, b, 255))
  # Draw the mark at a large size on the left.
  mark = DrawMark(220)
  image.alpha_composite(mark, (80, 205))
  # Locate a bold font for the title and stats.
  fontTitle = LoadFont(64, bold=True)
  fontSub = LoadFont(30, bold=False)
  fontStats = LoadFont(30, bold=True)
  # Draw the text block to the right of the mark.
  draw.text((340, 190), title, font=fontTitle, fill=White)
  draw.text((340, 290), subtitle, font=fontSub, fill=(203, 213, 225, 255))
  # Draw the accent stats line.
  draw.text((340, 360), stats, font=fontStats, fill=AccentOrange)
  # Draw the author line at the bottom.
  draw.text((340, 470), "by Hossam Magdy Balaha", font=fontSub, fill=(148, 163, 184, 255))
  return image


def LoadFont(size: int, bold: bool = True):
  """
  Load the best available UI font for card text.

  Args:
    size (int): The font size in pixels.
    bold (bool): Prefer a bold face when available.

  Returns:
    ImageFont.FreeTypeFont: A loaded font (never None — the bitmap
      fallback keeps text rendering on minimal systems).
  """
  # Candidate font paths in preference order.
  candidates = [
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if (bold) else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf" if (bold) else "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
  ]
  # Return the first candidate that loads.
  for path in candidates:
    if (Path(path).is_file()):
      try:
        return ImageFont.truetype(path, size)
      except OSError:
        continue
  # Fall back to the default bitmap font.
  return ImageFont.load_default()


def GenerateQr(url: str, boxSize: int = 10) -> Image.Image:
  """
  Render the funding URL as a QR code image.

  Args:
    url (str): The URL to encode.
    boxSize (int): Pixels per QR module.

  Returns:
    Image.Image: The QR code as an RGBA image.
  """
  # Import lazily so the favicon suite still generates without qrcode.
  import qrcode
  # Build the QR with quiet-zone defaults.
  qr = qrcode.QRCode(version=None, error_correction=qrcode.constants.ERROR_CORRECT_M, box_size=boxSize, border=2)
  qr.add_data(url)
  qr.make(fit=True)
  # Render to a PIL image and recolor to the brand palette.
  qrImage = qr.make_image(fill_color=(15, 23, 42), back_color=(255, 255, 255)).convert("RGBA")
  return qrImage


def Main(argv: list[str] | None = None) -> int:
  """
  Entry point for the web asset generator.

  Args:
    argv (list[str] | None): Optional argv override for tests.

  Returns:
    int: The process exit code.
  """
  # Parse arguments.
  parser = argparse.ArgumentParser(description="Generate the SkillStack favicon and Open Graph asset suite.")
  parser.add_argument("--output", default=str(SkillsRoot() / "site" / "assets"), help="Output directory (default: site/assets).")
  parser.add_argument("--stats", default="236 skills · 14 themes · 1 maestro", help="The stats line for the OG card.")
  args = parser.parse_args(argv)
  outputPath = Path(args.output).resolve()
  outputPath.mkdir(parents=True, exist_ok=True)
  # Generate every PNG size from the same drawing routine.
  for name, size, padded in PngSizes:
    DrawMark(size, padded=padded).save(outputPath / name)
  # Generate the multi-resolution ICO. The base image must be at least as
  # large as the LARGEST requested frame (Pillow derives every smaller
  # frame from it; a smaller base silently ships a single-frame ICO).
  icoBase = DrawMark(IcoSizes[0][0])
  icoBase.save(outputPath / "favicon.ico", format="ICO", sizes=IcoSizes)
  # Verify the ICO frame ladder by parsing the ICONDIR header directly —
  # Pillow's n_frames always reports 1 for ICO files, but the 6-byte header
  # (reserved, type, entryCount) states the true frame count.
  icoBytes = (outputPath / "favicon.ico").read_bytes()
  icoEntryCount = int.from_bytes(icoBytes[4:6], "little") if (len(icoBytes) >= 6) else 0
  if (icoEntryCount < len(IcoSizes)):
    print(f"warning: favicon.ico carries only {icoEntryCount} frames")
  # Generate the Open Graph card.
  DrawOgImage("SkillStack", "A composable skill library with a maestro", args.stats).convert("RGB").save(outputPath / "og-image.png")
  # Generate the sponsor QR code.
  try:
    qrImage = GenerateQr(FundingUrl)
    qrImage.save(outputPath / "support-qr.png")
  except ImportError:
    print("note: qrcode not installed — skipped support-qr.png (pip install qrcode)")
  # Report the generated suite.
  written = sorted(p.name for p in outputPath.glob("*.png")) + (["favicon.ico"] if ((outputPath / "favicon.ico").is_file()) else [])
  print(f"wrote {len(written)} assets to {outputPath}: {', '.join(written)}")
  return 0


if (__name__ == "__main__"):
  # Propagate the exit code to the shell.
  sys.exit(Main())
