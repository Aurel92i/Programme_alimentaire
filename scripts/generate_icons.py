"""Generate PNG icons for the PWA from a simple vector-like design.
Colors match index.html: bg #0e0e0c, accent #d4ff3a.
Run: python scripts/generate_icons.py
"""
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent.parent
ICONS_DIR = ROOT / "icons"
ICONS_DIR.mkdir(exist_ok=True)

BG = (14, 14, 12, 255)
ACCENT = (212, 255, 58, 255)
LINE = (42, 42, 39, 255)


def find_serif_font(size: int):
    """Try to find a serif italic font on Windows, fall back to default."""
    candidates = [
        "C:/Windows/Fonts/georgiai.ttf",
        "C:/Windows/Fonts/georgia.ttf",
        "C:/Windows/Fonts/timesi.ttf",
        "C:/Windows/Fonts/times.ttf",
        "C:/Windows/Fonts/constani.ttf",
        "C:/Windows/Fonts/constan.ttf",
    ]
    for path in candidates:
        if Path(path).exists():
            try:
                return ImageFont.truetype(path, size)
            except Exception:
                continue
    return ImageFont.load_default()


def draw_rounded_rect(draw, xy, radius, fill):
    """Rounded rectangle, compatible across PIL versions."""
    try:
        draw.rounded_rectangle(xy, radius=radius, fill=fill)
    except AttributeError:
        draw.rectangle(xy, fill=fill)


def make_icon(size: int, maskable: bool = False) -> Image.Image:
    img = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    # For maskable icons: solid background edge-to-edge (safe zone ~80% center)
    # For normal icons: slightly inset with rounded corners
    if maskable:
        draw.rectangle([0, 0, size, size], fill=BG)
    else:
        radius = int(size * 0.22)
        draw_rounded_rect(draw, [0, 0, size, size], radius, BG)

    # Content area size (for maskable, keep content inside the 80% safe zone)
    content_size = int(size * (0.70 if maskable else 0.92))
    content_offset = (size - content_size) // 2

    # Thin circle outline
    circle_pad = int(content_size * 0.12)
    circle_box = [
        content_offset + circle_pad,
        content_offset + circle_pad,
        content_offset + content_size - circle_pad,
        content_offset + content_size - circle_pad,
    ]
    stroke = max(1, int(size / 256))
    draw.ellipse(circle_box, outline=LINE, width=stroke)

    # Big italic "P"
    font_size = int(content_size * 0.78)
    font = find_serif_font(font_size)

    text = "P"
    try:
        bbox = draw.textbbox((0, 0), text, font=font)
        tw = bbox[2] - bbox[0]
        th = bbox[3] - bbox[1]
        tx = (size - tw) // 2 - bbox[0]
        ty = (size - th) // 2 - bbox[1] - int(size * 0.02)
    except Exception:
        tw, th = draw.textsize(text, font=font)
        tx = (size - tw) // 2
        ty = (size - th) // 2

    draw.text((tx, ty), text, font=font, fill=ACCENT)

    # Accent dot in top-right (inside safe zone for maskable)
    dot_r = int(size * (0.035 if maskable else 0.045))
    dot_cx = content_offset + content_size - int(content_size * 0.18)
    dot_cy = content_offset + int(content_size * 0.18)
    draw.ellipse(
        [dot_cx - dot_r, dot_cy - dot_r, dot_cx + dot_r, dot_cy + dot_r],
        fill=ACCENT,
    )

    return img


def main():
    targets = [
        (192, False, "icon-192.png"),
        (512, False, "icon-512.png"),
        (192, True, "icon-maskable-192.png"),
        (512, True, "icon-maskable-512.png"),
        (180, False, "apple-touch-icon.png"),
        (32, False, "favicon-32.png"),
        (16, False, "favicon-16.png"),
    ]
    for size, maskable, name in targets:
        img = make_icon(size, maskable=maskable)
        out = ICONS_DIR / name
        img.save(out, "PNG", optimize=True)
        print(f"[ok] {out.relative_to(ROOT)} ({size}x{size}{' maskable' if maskable else ''})")


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"[err] {exc}", file=sys.stderr)
        sys.exit(1)
