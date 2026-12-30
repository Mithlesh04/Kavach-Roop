"""Makes the pictures that cases embed from an `assets/` folder next to them.

    python scripts/make-test-assets.py

The runner copies a case's `assets/` folder into its project. Each file is made
here, the same every time, so none is edited by hand.
"""
import math
import pathlib
import struct
import wave

from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parent.parent


def logo():
    img = Image.new("RGBA", (120, 40), (37, 99, 235, 255))
    for x in range(10, 110):
        for y in range(14, 26):
            img.putpixel((x, y), (255, 255, 255, 255))
    return img


def spinner():
    frames = []
    for n in range(3):
        f = Image.new("RGB", (24, 24), (255, 255, 255))
        for x in range(24):
            for y in range(24):
                if x // 8 == n:
                    f.putpixel((x, y), (17, 24, 39))
        frames.append(f)
    return frames


def photo():
    img = Image.new("RGB", (800, 600))
    for x in range(800):
        for y in range(600):
            img.putpixel((x, y), (x * 255 // 799, y * 255 // 599, 128))
    return img


def tone(path):
    """One second of a 440 Hz tone, 8,000 frames a second, mono, 16 bits."""
    with wave.open(str(path), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(8000)
        w.writeframes(b"".join(struct.pack("<h", int(8000 * math.sin(2 * math.pi * 440 * i / 8000))) for i in range(8000)))


def tray():
    img = Image.new("RGBA", (16, 16), (0, 0, 0, 0))
    for x in range(3, 13):
        for y in range(3, 13):
            img.putpixel((x, y), (22, 163, 74, 255))
    return img


def main():
    media = ROOT / "tests/media/img/assets"
    menus = ROOT / "tests/app/menus/assets"
    media.mkdir(parents=True, exist_ok=True)
    menus.mkdir(parents=True, exist_ok=True)
    logo().save(media / "logo-120x40.png")
    first, *rest = spinner()
    first.save(media / "spinner-3-frames-100ms.gif", save_all=True, append_images=rest, duration=100, loop=0)
    tray().save(menus / "tray-16x16.png")
    photo().save(media / "photo-800x600.jpg", quality=85)
    sound = ROOT / "tests/media/audio/assets"
    sound.mkdir(parents=True, exist_ok=True)
    tone(sound / "tone-1s.wav")


main()
