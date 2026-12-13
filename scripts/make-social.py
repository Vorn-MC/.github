#!/usr/bin/env python3
"""Regenerate the shared social preview cards in assets/social/.

Requires Pillow and a DejaVu font (present on most Linux images).
"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets" / "social"
BRAND = ROOT / "assets" / "branding" / "vorn-mc-logo-1024.png"

W, H = 1280, 640
BG = (11, 14, 18, 255)
PANEL = (18, 24, 32, 255)
DARK = (14, 20, 27, 255)
LINE = (38, 48, 60, 255)
TEXT = (232, 238, 245, 255)
MUTED = (155, 168, 182, 255)
LIME = (111, 224, 94, 255)
LIME2 = (201, 255, 128, 255)
DIM = (36, 48, 60, 255)
GREEN = (30, 153, 85, 255)

FONT_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONT_REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FONT_MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"


def font(path: str, size: int) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(path, size)


def base() -> tuple[Image.Image, ImageDraw.ImageDraw]:
    im = Image.new("RGBA", (W, H), BG)
    d = ImageDraw.Draw(im)
    for x in range(0, W, 32):
        d.line([(x, 0), (x, H)], fill=(255, 255, 255, 4), width=1)
    for y in range(0, H, 32):
        d.line([(0, y), (W, y)], fill=(255, 255, 255, 4), width=1)

    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    for i in range(18, 0, -1):
        alpha = int(12 * (i / 18) ** 2)
        gd.ellipse([W - 640 - i * 20, -260 - i * 10, W + 140 + i * 8, 300 + i * 8], fill=(111, 224, 94, alpha))
    im = Image.alpha_composite(im, glow)

    d = ImageDraw.Draw(im)
    d.rounded_rectangle([28, 28, W - 28, H - 28], radius=32, outline=LINE, width=2)
    return im, d


def draw_icon(im: Image.Image, name: str, x: int, y: int, size: int) -> None:
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([x, y, x + size, y + size], radius=int(size * 0.22), fill=DARK, outline=LINE, width=2)
    pad = int(size * 0.10)
    inner = size - 2 * pad

    if name == "invsize":
        gap = 10
        cell = (inner - 2 * gap) // 3
        pattern = [1, 0, 2, 2, 0, 1, 0, 1, 0]
        for i in range(9):
            cx = x + pad + (i % 3) * (cell + gap)
            cy = y + pad + (i // 3) * (cell + gap)
            fill = {0: DIM, 1: LIME, 2: LIME2}[pattern[i]]
            d.rounded_rectangle([cx, cy, cx + cell, cy + cell], radius=8, fill=fill)
        d.rounded_rectangle([x + pad, y + size - pad - 8, x + size - pad, y + size - pad], radius=4, fill=GREEN)
    elif name == "stackabletools":
        height = int(inner * 0.18)
        gap = int(inner * 0.09)
        for i, (color, ratio) in enumerate([(LIME2, 0.78), (LIME, 0.94), (GREEN, 0.62)]):
            width = int(inner * ratio)
            cx = x + (size - width) // 2
            cy = y + pad + i * (height + gap)
            d.rounded_rectangle([cx, cy, cx + width, cy + height], radius=height // 2, fill=color)
    elif name == "groundrules":
        points = [
            (x + pad, y + size - pad),
            (x + pad + int(inner * 0.30), y + pad + int(inner * 0.38)),
            (x + pad + int(inner * 0.50), y + pad + int(inner * 0.58)),
            (x + pad + int(inner * 0.72), y + pad + int(inner * 0.22)),
            (x + size - pad, y + size - pad),
        ]
        d.polygon(points, fill=GREEN)
        d.line(points, fill=LIME, width=max(4, size // 34), joint="curve")
        px, py = points[3]
        d.ellipse([px - 6, py - 6, px + 6, py + 6], fill=LIME2)
        d.rounded_rectangle([x + pad, y + size - pad - 10, x + size - pad, y + size - pad], radius=5, fill=LIME2)
    elif name == "vorn-mc":
        logo = Image.open(BRAND).convert("RGBA").resize((int(size * 0.82), int(size * 0.82)), Image.LANCZOS)
        im.alpha_composite(logo, (x + int(size * 0.09), y + int(size * 0.09)))


def chips(d: ImageDraw.ImageDraw, x: int, y: int, labels: list[str], accent: tuple[int, int, int, int]) -> None:
    f = font(FONT_BOLD, 20)
    cursor = x
    for label in labels:
        width = d.textbbox((0, 0), label, font=f)[2] + 38
        d.rounded_rectangle([cursor, y, cursor + width, y + 44], radius=12, fill=PANEL, outline=LINE, width=1)
        d.ellipse([cursor + 14, y + 18, cursor + 22, y + 26], fill=accent)
        d.text((cursor + 30, y + 11), label, font=f, fill=TEXT)
        cursor += width + 12


def card(name: str, title: str, tagline: str, labels: list[str], accent=LIME, icon: str | None = None) -> None:
    im, d = base()
    logo = Image.open(BRAND).convert("RGBA").resize((112, 112), Image.LANCZOS)
    im.alpha_composite(logo, (88, 84))
    d.text((88, 252), "VORN-MC", font=font(FONT_BOLD, 24), fill=MUTED)
    d.rounded_rectangle([88, 292, 184, 302], radius=5, fill=accent)

    size = 96
    while True:
        f = font(FONT_BOLD, size)
        if d.textbbox((0, 0), title, font=f)[2] <= 700 or size <= 54:
            break
        size -= 4
    d.text((84, 322), title, font=font(FONT_BOLD, size), fill=TEXT)
    d.text((88, 438), tagline, font=font(FONT_REG, 30), fill=MUTED)
    chips(d, 88, 520, labels, accent)
    d.text((88, 584), "vorn-mc.github.io/wikis", font=font(FONT_MONO, 18), fill=(111, 224, 94, 220))
    if icon:
        draw_icon(im, icon, 832, 140, 360)
    im.convert("RGB").save(OUT / f"{name}.png", optimize=True)


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    card("vorn-mc", "Vorn-MC", "Open Minecraft mods for Fabric, Forge and NeoForge.", ["FABRIC", "FORGE", "NEOFORGE"], icon="vorn-mc")
    card("invsize", "Invsize", "A configurable inventory, from fixed to progression.", ["1.20.1", "FABRIC", "FORGE"], icon="invsize")
    card("stackabletools", "StackableTools", "Stack your tools, potions and enchanted books.", ["1.20 - 26.3", "FABRIC", "NEOFORGE", "HORIZON"], accent=LIME2, icon="stackabletools")
    card("groundrules", "Ground Rules", "Smarter structure placement for Minecraft 26.x.", ["26.1 - 26.4", "FABRIC", "FORGE", "SERVER-SIDE"], icon="groundrules")


if __name__ == "__main__":
    main()
