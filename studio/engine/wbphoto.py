"""WeshByte posts built on generated (Gemini) backgrounds: news card and carousel.

Every slide carries the WeshByte footer from brand_overlay (ink band, green line,
bilingual logo). Text is drawn here, never inside the generated image.

  news_card(bg, out, title, tag=None, source=None, ai=False)       1080x1350
  carousel_cover(bg, out, title, tag=None, sub=None, ai=False)     slide 1
  carousel_point(bg, out, n, title, body, page, total, ai=False)   inner slides
  carousel_cta(bg, out, title, sub=None, ai=False)                 last slide

bg: path to a 4:5 image (generate at aspect 4:5). ai=True adds the visible
«صورة مولّدة بالذكاء الاصطناعي» line; use it for realistic images only.
"""
import os, sys
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from brand_overlay import (brand, font, cover, fit, wrap_rtl, fade, pill, notes_for,
                           INK, GREEN, WHITE, RTL)

W, H, M = 1080, 1350, 56
GREY = (196, 202, 194)


def news_card(bg, out, title, tag=None, source=None, ai=False):
    return brand(bg, out, 'feed', title=title, tag=tag, source=source, ai=ai, style='band')


def _footer(img, right_lines):
    d = ImageDraw.Draw(img); band = 170; top = H - band
    d.rectangle([0, top, W, H], fill=INK); d.rectangle([0, top, W, top + 6], fill=GREEN)
    logo = fit('WeshByte_logo_light.png', 92)
    img.paste(logo, (M, top + (band - logo.height) // 2 + 3), logo)
    f = font(700, 26); ys = top + band // 2 + 3 - (len(right_lines) - 1) * 19
    for i, n in enumerate(right_lines):
        ltr = all(c.isdigit() or c in ' /' for c in n)  # page counter reads left to right
        d.text((W - M, ys + i * 38), n, font=f, fill=GREEN if i == 0 else WHITE, anchor='rm', **({} if ltr else RTL))
    return top


def carousel_cover(bg, out, title, tag=None, sub=None, ai=False):
    img = cover(Image.open(bg).convert('RGB'), W, H)
    fade(img, 380, H - 170, 245)
    d = ImageDraw.Draw(img)
    top = _footer(img, ['اسحب باش تكمل'] + notes_for(None, ai))
    if tag: pill(d, W - M, M - 8, tag, font(700, 30))
    y = top - 40
    if sub:
        fs = font(700, 40); ls = wrap_rtl(d, sub, fs, W - 2 * M)[:2]
        y -= 56 * len(ls)
        for i, ln in enumerate(ls): d.text((W - M, y + i * 56), ln, font=fs, fill=GREEN, anchor='ra', **RTL)
        y -= 24
    ft = font(800, 78); lt = wrap_rtl(d, title, ft, W - 2 * M)[:3]
    y -= 100 * len(lt)
    for i, ln in enumerate(lt): d.text((W - M, y + i * 100), ln, font=ft, fill=WHITE, anchor='ra', **RTL)
    img.save(out, quality=93); return out


def carousel_point(bg, out, n, title, body, page, total, ai=False):
    img = Image.new('RGB', (W, H), INK)
    ih = 740
    pic = cover(Image.open(bg).convert('RGB'), W, ih)
    img.paste(pic, (0, 0)); fade(img, ih - 260, ih, 255)
    d = ImageDraw.Draw(img)
    # number badge
    s = 120; x1 = W - M; y0 = ih - 90
    d.rounded_rectangle([x1 - s, y0, x1, y0 + s], 28, fill=GREEN)
    d.text((x1 - s / 2, y0 + s / 2 + 4), str(n), font=font(800, 80), fill=INK, anchor='mm')
    y = y0 + s + 34
    ft = font(800, 58)
    for ln in wrap_rtl(d, title, ft, W - 2 * M)[:2]:
        d.text((W - M, y), ln, font=ft, fill=WHITE, anchor='ra', **RTL); y += 76
    y += 10; fb = font(400, 38)
    for ln in wrap_rtl(d, body, fb, W - 2 * M)[:5]:
        d.text((W - M, y), ln, font=fb, fill=GREY, anchor='ra', **RTL); y += 58
    if y > H - 190: print(f'warning: text runs into the footer on slide {page}')
    _footer(img, [f'{page} / {total}'] + notes_for(None, ai))
    img.save(out, quality=93); return out


def carousel_cta(bg, out, title, sub=None, ai=False):
    img = cover(Image.open(bg).convert('RGB'), W, H)
    fade(img, 200, H - 170, 250)
    d = ImageDraw.Draw(img)
    top = _footer(img, ['التقنية من العالم، بعيون جزائرية'] + notes_for(None, ai))
    ft = font(800, 84); lt = wrap_rtl(d, title, ft, W - 2 * M)[:3]
    y = top - 90 - 108 * len(lt) - (70 if sub else 0)
    for ln in lt: d.text((W - M, y), ln, font=ft, fill=WHITE, anchor='ra', **RTL); y += 108
    if sub:
        d.text((W - M, y + 14), sub, font=font(700, 42), fill=GREEN, anchor='ra', **RTL)
    img.save(out, quality=93); return out


def stat_card(bg, out, title, rows, unit='', tag=None, source=None, note=None, ai=False):
    """News card with bars for numbers (rows = [(label, value), ...], highest first),
    drawn on a darkened Gemini background."""
    img = cover(Image.open(bg).convert('RGB'), W, H)
    img.paste(Image.new('RGB', (W, H), INK), (0, 0), Image.new('L', (W, H), 175))
    d = ImageDraw.Draw(img)
    _footer(img, notes_for(source, ai) or ['التقنية من العالم، بعيون جزائرية'])
    y = M + 20
    if tag: pill(d, W - M, M - 8, tag, font(700, 30)); y += 70
    ft = font(800, 76)
    for ln in wrap_rtl(d, title, ft, W - 2 * M)[:3]:
        d.text((W - M, y), ln, font=ft, fill=WHITE, anchor='ra', **RTL); y += 98
    y += 50; vmax = max(v for _, v in rows) or 1; maxw = 430; lab_w = 250
    for i, (lab, v) in enumerate(rows[:5]):
        d.text((W - M, y + 36), lab, font=font(800, 50), fill=WHITE, anchor='rm', **RTL)
        x1 = W - M - lab_w; bw = max(8, int(maxw * v / vmax))
        d.rounded_rectangle((x1 - bw, y + 8, x1, y + 66), 14, fill=GREEN if i == 0 else (120, 140, 130))
        d.text((x1 - bw - 18, y + 37), f'{v:g} {unit}'.strip(), font=font(800, 38), fill=WHITE, anchor='rm')
        y += 118
    if note:
        for ln in wrap_rtl(d, note, font(400, 34), W - 2 * M)[:2]:
            d.text((W - M, y + 10), ln, font=font(400, 34), fill=GREY, anchor='ra', **RTL); y += 50
    img.save(out, quality=93); return out
