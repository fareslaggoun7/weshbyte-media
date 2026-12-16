"""WeshByte Story (1080x1920) on a branded picture: big Darja text, key fact,
top and bottom 250 px kept clear for the app's buttons."""
import os, sys
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from brand_overlay import font, cover, fit, wrap_rtl, pill, INK, GREEN, WHITE, RTL

W, H, M, SAFE = 1080, 1920, 70, 250


def story(bg, out, lines, tag=None, cta=None):
    """lines: list of (text, size, color, box) drawn from the middle down; box=True puts ink text on green."""
    img = cover(Image.open(bg).convert('RGB'), W, H)
    shade = Image.new('L', (W, H), 0); sd = ImageDraw.Draw(shade)
    for y in range(H):
        t = y / H
        sd.line([(0, y), (W, y)], fill=int(120 + 115 * min(1, max(0, (t - 0.25) / 0.35))))
    img.paste(Image.new('RGB', (W, H), INK), (0, 0), shade)
    d = ImageDraw.Draw(img)
    logo = fit('WeshByte_logo_light.png', 84)
    img.paste(logo, (M, SAFE + 20), logo)
    if tag: pill(d, W - M, SAFE + 34, tag, font(700, 32))
    y = 900
    for text, size, col, box in lines:
        f = font(800, size)
        for ln in wrap_rtl(d, text, f, W - 2 * M):
            if box:
                tw = d.textlength(ln, font=f, **RTL)
                d.rounded_rectangle([W - M - tw - 36, y - 4, W - M + 6, y + size * 1.6], 22, fill=GREEN)
                d.text((W - M - 14, y), ln, font=f, fill=INK, anchor='ra', **RTL)
            else:
                d.text((W - M, y), ln, font=f, fill=col or WHITE, anchor='ra', **RTL)
            y += int(size * (1.75 if box else 1.4))
        y += 20
    if cta:
        f = font(700, 44); ty = H - SAFE - 110
        tw = d.textlength(cta, font=f, **RTL)
        d.rounded_rectangle([(W - tw) / 2 - 40, ty - 18, (W + tw) / 2 + 40, ty + 66], 40, outline=GREEN, width=4)
        d.text((W / 2, ty + 24), cta, font=f, fill=GREEN, anchor='mm', **RTL)
    img.save(out, quality=93)
    return out
