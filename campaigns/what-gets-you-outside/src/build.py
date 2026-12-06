#!/usr/bin/env python3
"""BEEP 'What Gets You Outside?' campaign - 6 quips (dark+light) + mug. House style from
beeping_campaign_2026-12-05/src/build_v2.py (imported, so Anton/badge/spacing are identical).
Writes only new files in this folder."""
import sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
sys.path.insert(0, "/workspace/BEEP_designs/beeping_campaign_2026-12-05/src")
import build_v2 as bv

ROOT = Path("/workspace/BEEP_designs/what_gets_you_outside_2026-12-06")
PRINT, MOCK, QA, MUG, WORK = (ROOT / d for d in ("print", "mockups", "qa", "mug", "work"))
W, H, B = bv.W, bv.H, bv.B

DESIGNS = [
    ("w1_what_gets_you_outside", "WHAT GETS YOU OUTSIDE?", ["WHAT GETS YOU", "OUTSIDE?"], True),
    ("w2_out_here_for_the_adventure", "OUT HERE FOR THE ADVENTURE. THE FINDS ARE A BONUS.", ["OUT HERE FOR", "THE ADVENTURE.", "THE FINDS", "ARE A BONUS."], False),
    ("w3_suns_up_coils_down", "SUN\u2019S UP. COIL\u2019S DOWN.", ["SUN\u2019S UP.", "COIL\u2019S DOWN."], False),
    ("w4_less_screen_more_scan", "LESS SCREEN TIME, MORE SCAN TIME.", ["LESS SCREEN", "TIME, MORE", "SCAN TIME."], False),
    ("w5_every_beep_is_an_adventure", "EVERY BEEP IS AN ADVENTURE.", ["EVERY BEEP", "IS AN", "ADVENTURE."], False),
    ("w6_coffee_then_coil", "COFFEE, THEN COIL.", ["COFFEE,", "THEN COIL."], False),
]

def icon(kind):
    kind = "white" if kind == "dark" else "black"
    src = Image.open(WORK / f"detector_icon_{kind}.png").convert("RGBA")
    # smooth upscale of alpha so edges stay crisp at print size
    a = src.getchannel("A")
    a = a.resize((a.width * 3, a.height * 3), Image.LANCZOS).filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(2.2))
    a = a.point(lambda v: int(np.clip((v - 90) / (180 - 90), 0, 1) * 255))
    c = 255 if kind == "white" else 0
    out = Image.new("RGBA", a.size, (c, c, c, 0)); out.putalpha(a)
    return out

MAXW = 4680  # strict hoodie rule: art bbox <= ~72% of 6500 canvas width

def fit_size(lines):
    from PIL import ImageFont
    s = 900
    while True:
        f = ImageFont.truetype(bv.AN, s)
        w = max(f.getbbox(t)[2] - f.getbbox(t)[0] for t in lines)
        if w <= MAXW:
            return s
        s -= 20

def build(lines, with_icon, kind):
    s = fit_size(lines)
    bv.SIZE = s; bv.GAP = round(90 * s / 900)
    print("  font size", s, "gap", bv.GAP)
    im, right, text_bot = bv.stacked(kind, lines)
    if with_icon:
        ic = icon(kind)
        th = 1150
        tw = round(ic.width * th / ic.height)
        ic = ic.resize((tw, th), Image.LANCZOS)
        im.alpha_composite(ic, ((W - tw) // 2, text_bot + 200))
    bv.place_badge(im, right, text_bot, kind)
    return im

def main():
    mockups = {}
    for slug, cap, lines, ic in DESIGNS:
        for kind in ("dark", "light"):
            print(f"\n=== {slug} {kind} ===")
            im = build(lines, ic, kind)
            dest = PRINT / f"{slug}_{kind}.png"
            assert not dest.exists(), dest
            im.save(dest)
            bb = im.getbbox(); print("  bbox", bb, "w", bb[2]-bb[0], "h", bb[3]-bb[1], "bottom", bb[3]); assert bb[2]-bb[0] <= MAXW+10
            bg = (32, 32, 34, 255) if kind == "dark" else (230, 230, 226, 255)
            c = Image.new("RGBA", (W, H), bg); c.alpha_composite(im)
            c.resize((800, 680), Image.LANCZOS).convert("RGB").save(QA / f"{slug}_{kind}.png")
            tk = "black" if kind == "dark" else "white"
            m = bv.place_on_tee(im, tk)
            md = MOCK / f"{slug}_{kind}_on_{tk}.png"; m.save(md); mockups[(slug, kind)] = md
    # contact sheet
    cell, label_h, pad, header = 800, 80, 32, 160
    rows = len(DESIGNS)
    sw = 2 * cell + 3 * pad; sh = header + rows * (cell + label_h) + (rows + 1) * pad
    sheet = Image.new("RGB", (sw, sh), (246, 245, 242)); d = ImageDraw.Draw(sheet)
    d.text((sw // 2, 50), "BEEP  \u00b7  WHAT GETS YOU OUTSIDE?  \u00b7  CAMPAIGN SHIRTS", font=bv.font(48), fill=(30, 30, 30), anchor="mt")
    d.text((sw // 2, 110), "FOR APPROVAL  \u00b7  NOT LISTED   \u00b7   LEFT: DARK VERSION ON BLACK TEE    RIGHT: LIGHT VERSION ON WHITE TEE", font=bv.font(28), fill=(90, 90, 90), anchor="mt")
    for r, (slug, cap, _, _) in enumerate(DESIGNS):
        for c, kind in enumerate(("dark", "light")):
            tk = "black" if kind == "dark" else "white"
            m = Image.open(mockups[(slug, kind)]).convert("RGB").crop((120, 40, 1880, 1960)).resize((cell, cell), Image.LANCZOS)
            x = pad + c * (cell + pad); y = header + pad + r * (cell + label_h + pad)
            sheet.paste(m, (x, y))
            d.text((x + cell // 2, y + cell + 14), f"{cap}  \u00b7  {kind} on {tk}", font=bv.font(26), fill=(40, 40, 40), anchor="mt")
    sheet.save(ROOT / "contact_sheet.png", optimize=True)
    sheet.resize((sw // 2, sh // 2), Image.LANCZOS).save(ROOT / "contact_sheet_preview.jpg", quality=90)
    print("contact sheet", sheet.size)

if __name__ == "__main__":
    main()
