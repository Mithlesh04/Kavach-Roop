"""Draws Roop's logo, the site's favicon and the repository's social preview.

    python scripts/make-logo.py

Writes docs/assets/logo.png (512 × 512), docs/assets/favicon.ico and
docs/assets/social-preview.png (1280 × 640, for GitHub's Settings →
Social preview). Shapes are drawn 4 times larger, then scaled down, so
their edges are smooth.
"""

import pathlib
from PIL import Image, ImageDraw, ImageFont

OUT = pathlib.Path(__file__).resolve().parent.parent / "docs" / "assets"
TOP, BOTTOM = (79, 70, 229), (14, 165, 233)      # indigo 600 to sky 500
INK, PAPER = (15, 23, 42), (248, 250, 252)
FONTS = pathlib.Path("C:/Windows/Fonts")


def gradient(w, h):
    img = Image.new("RGB", (w, h))
    px = img.load()
    for y in range(h):
        for x in range(w):
            t = (x + y) / (w + h - 2)
            px[x, y] = tuple(round(a + (b - a) * t) for a, b in zip(TOP, BOTTOM))
    return img


def logo(size):
    s = size * 4
    mask = Image.new("L", (s, s))
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, s - 1, s - 1], radius=s * 0.22, fill=255)
    img = Image.new("RGBA", (s, s))
    img.paste(gradient(s // 8, s // 8).resize((s, s), Image.BILINEAR), mask=mask)
    d = ImageDraw.Draw(img)
    u = s / 32                                         # the logo is drawn on a 32 × 32 grid
    white = (255, 255, 255, 255)
    soft = (255, 255, 255, 150)
    d.rounded_rectangle([6 * u, 7 * u, 26 * u, 25 * u], radius=2.2 * u, outline=white, width=round(1.6 * u))
    d.line([6 * u, 11.5 * u, 26 * u, 11.5 * u], fill=white, width=round(1.4 * u))
    for i in range(3):
        cx = (8.6 + i * 2) * u
        d.ellipse([cx - 0.6 * u, 8.7 * u, cx + 0.6 * u, 9.9 * u], fill=white)
    d.rounded_rectangle([9 * u, 14 * u, 23 * u, 16.5 * u], radius=0.8 * u, fill=white)
    d.rounded_rectangle([9 * u, 18.5 * u, 15.2 * u, 22.5 * u], radius=0.8 * u, fill=soft)
    d.rounded_rectangle([16.8 * u, 18.5 * u, 23 * u, 22.5 * u], radius=0.8 * u, fill=soft)
    return img.resize((size, size), Image.LANCZOS)


def social():
    w, h = 1280, 640
    img = Image.new("RGBA", (w, h), PAPER + (255,))
    band = gradient(w // 8, 2).resize((w, 12), Image.BILINEAR)
    img.paste(band, (0, 0))
    img.alpha_composite(logo(300), (110, 170))
    d = ImageDraw.Draw(img)
    title = ImageFont.truetype(str(FONTS / "segoeuib.ttf"), 132)
    line = ImageFont.truetype(str(FONTS / "segoeui.ttf"), 38)
    code = ImageFont.truetype(str(FONTS / "CascadiaMono.ttf"), 30)
    d.text((470, 150), "Roop", font=title, fill=INK)
    d.text((474, 318), "Desktop apps for Kavach, written the way", font=line, fill=(51, 65, 85))
    d.text((474, 366), "the web is written. Native, no browser.", font=line, fill=(51, 65, 85))
    snippet = '<button on_click={add}>+1</button>'
    d.rounded_rectangle([474, 440, 474 + 48 + d.textlength(snippet, font=code), 500], radius=12, fill=INK)
    d.text((498, 453), snippet, font=code, fill=(186, 230, 253))
    return img.convert("RGB")


OUT.mkdir(parents=True, exist_ok=True)
logo(512).save(OUT / "logo.png")
logo(64).save(OUT / "favicon.ico", sizes=[(16, 16), (32, 32), (48, 48), (64, 64)])
social().save(OUT / "social-preview.png")
print("wrote", ", ".join(p.name for p in sorted(OUT.iterdir())))
