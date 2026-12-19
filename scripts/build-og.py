#!/usr/bin/env python3
"""Generate 1200x630 EN and RU Open Graph cards for websanya.github.io.

Reads project and group counts directly from scripts/build-site.py so OG cards
never drift out of sync with the hub catalog.
"""
from __future__ import annotations

import importlib.util
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageOps

REPO_ROOT = Path(__file__).resolve().parent.parent
SITE_DIR = REPO_ROOT / "site"
CARDS_DIR = SITE_DIR / "assets" / "cards"

S = 2  # supersampling factor for crisp anti-aliased rounded corners and text
W, H = 1200 * S, 630 * S

BG = "#0d0d0f"
PANEL = "#141418"
BORDER = "#2a2a31"
TEXT = "#f5f5f7"
MUTED = "#a3a3a8"
INK = "#0a0a0a"
PILL_BG = "#f2f1ee"

MOSAIC = [
    ("muos-neoretro.webp", "#e2457f"),
    ("muos-observer-dark.webp", "#19b39b"),
    ("slovobot-pro.webp", "#229ed9"),
    ("tonearm.webp", "#fa586a"),
]


def load_hub_data() -> tuple[int, int, list[dict]]:
    spec = importlib.util.spec_from_file_location("build_site", REPO_ROOT / "scripts" / "build-site.py")
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return len(mod.PROJECTS), len(mod.GROUPS), mod.GROUPS


def load_font(size: int, mono: bool = False, bold: bool = True) -> ImageFont.FreeTypeFont:
    candidates = (
        [
            "/System/Library/Fonts/Menlo.ttc",
            "/System/Library/Fonts/SFNSMono.ttf",
        ]
        if mono
        else (
            [
                "/System/Library/Fonts/Supplemental/Arial Bold.ttf",
                "/System/Library/Fonts/HelveticaNeue.ttc",
                "/System/Library/Fonts/Helvetica.ttc",
            ]
            if bold
            else [
                "/System/Library/Fonts/Supplemental/Arial.ttf",
                "/System/Library/Fonts/HelveticaNeue.ttc",
            ]
        )
    )
    for path in candidates:
        if Path(path).is_file():
            return ImageFont.truetype(path, size * S)
    return ImageFont.load_default()


def ru_plural_projects(n: int) -> str:
    if n % 10 == 1 and n % 100 != 11:
        return f"{n} активный проект"
    if 2 <= n % 10 <= 4 and not (12 <= n % 100 <= 14):
        return f"{n} активных проекта"
    return f"{n} активных проектов"


def make_rounded_card(src_path: Path, tw: int, th: int, radius: int, frame_color: str, bw: int) -> Image.Image:
    outer = Image.new("RGBA", (tw, th), (0, 0, 0, 0))
    od = ImageDraw.Draw(outer)
    od.rounded_rectangle([0, 0, tw - 1, th - 1], radius=radius, fill=frame_color)

    inner_w, inner_h = tw - bw * 2, th - bw * 2
    inner_r = max(2, radius - bw)
    raw = Image.open(src_path).convert("RGB")
    fitted = ImageOps.fit(raw, (inner_w, inner_h), method=Image.Resampling.LANCZOS, centering=(0.5, 0.5))

    mask = Image.new("L", (inner_w, inner_h), 0)
    md = ImageDraw.Draw(mask)
    md.rounded_rectangle([0, 0, inner_w - 1, inner_h - 1], radius=inner_r, fill=255)
    outer.paste(fitted, (bw, bw), mask)
    return outer


def render_og(is_ru: bool, proj_count: int, group_count: int, groups: list[dict]) -> Path:
    img = Image.new("RGBA", (W, H), BG)
    draw = ImageDraw.Draw(img)

    # Outer rounded card border
    m = 24 * S
    draw.rounded_rectangle([m, m, W - m, H - m], radius=36 * S, fill=PANEL, outline=BORDER, width=2 * S)

    f_eye = load_font(18, mono=True)
    f_h1 = load_font(62 if not is_ru else 54, bold=True)
    f_chip = load_font(18, mono=True)
    f_sub = load_font(22, bold=True)
    f_pill = load_font(20, mono=True)

    lx = 64 * S
    eyebrow = "АЛЕКСАНДР ГОНЧАРОВ / WEBSANYA" if is_ru else "ALEXANDER GONCHAROV / WEBSANYA"
    draw.text((lx, 74 * S), eyebrow, fill=MUTED, font=f_eye)

    lines = ["Открытые", "проекты", "websanya"] if is_ru else ["websanya", "Open Source"]
    y = 118 * S
    line_h = (60 if is_ru else 70) * S
    for line in lines:
        draw.text((lx, y), line, fill=TEXT, font=f_h1)
        y += line_h

    # Group chips
    chip_colors = {"muos": "#e2457f", "macos-system": "#f5c542", "ai-bots": "#229ed9"}
    cx = lx
    cy = y + (18 if is_ru else 24) * S
    chip_h = 38 * S
    for g in groups:
        label = g["nav_ru"] if is_ru else g["nav_en"]
        bbox = draw.textbbox((0, 0), label, font=f_chip)
        tw = bbox[2] - bbox[0]
        cw = tw + 26 * S
        draw.rounded_rectangle([cx, cy, cx + cw, cy + chip_h], radius=10 * S, fill=chip_colors[g["slug"]])
        th = bbox[3] - bbox[1]
        draw.text((cx + 13 * S, cy + (chip_h - th) // 2 - bbox[1]), label, fill=INK, font=f_chip)
        cx += cw + 10 * S

    sub = (
        f"{ru_plural_projects(proj_count)} в {group_count} группах"
        if is_ru
        else f"{proj_count} active projects in {group_count} groups"
    )
    draw.text((lx, cy + chip_h + 24 * S), sub, fill=MUTED, font=f_sub)

    # Bottom URL pill
    url_label = "websanya.github.io/ru/" if is_ru else "websanya.github.io"
    ub = draw.textbbox((0, 0), url_label, font=f_pill)
    pw = (ub[2] - ub[0]) + 48 * S
    ph = 56 * S
    py = 508 * S
    draw.rounded_rectangle([lx, py, lx + pw, py + ph], radius=28 * S, fill=PILL_BG)
    uth = ub[3] - ub[1]
    draw.text((lx + 24 * S, py + (ph - uth) // 2 - ub[1]), url_label, fill=INK, font=f_pill)

    # Right 2x2 mosaic
    tw, th = 256 * S, 148 * S
    gap = 18 * S
    gx = 618 * S
    gy = 158 * S
    for i, (fname, color) in enumerate(MOSAIC):
        col, row = i % 2, i // 2
        px = gx + col * (tw + gap)
        py_card = gy + row * (th + gap)
        card = make_rounded_card(CARDS_DIR / fname, tw, th, radius=20 * S, frame_color=color, bw=7 * S)
        img.alpha_composite(card, (px, py_card))

    final = img.convert("RGB").resize((1200, 630), Image.Resampling.LANCZOS)
    out = SITE_DIR / ("og-image-ru.png" if is_ru else "og-image.png")
    final.save(out, "PNG", optimize=True)
    return out


def main() -> int:
    proj_count, group_count, groups = load_hub_data()
    for is_ru in (False, True):
        out = render_og(is_ru, proj_count, group_count, groups)
        size_kb = out.stat().st_size / 1024
        print(f"Wrote {out.relative_to(REPO_ROOT)} ({size_kb:.1f} KB, 1200x630, {proj_count} projects)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
