"""WeshByte brand overlay for generated or photo images.

Every image that leaves the studio goes through this, so it carries the
WeshByte logo, palette and type (brand guide: ink #101916, signal green
#B7F34B, warm white #F4F2E9; Cairo for Arabic).

Usage:
  python3 brand_overlay.py SRC OUT [--size feed|story|square]
        [--title "عنوان قصير"] [--tag "ذكاء اصطناعي"]
        [--source "Google"] [--ai] [--style band|corner]

  --style band   (default) ink footer with the full bilingual lockup.
  --style corner small W badge in the top corner, for clean full-bleed images.
  --title        short Arabic headline on a soft ink fade above the footer.
  --tag          category pill in signal green.
  --source       small "المصدر: ..." line in the footer.
  --ai           small "صورة مولّدة بالذكاء الاصطناعي" line (use for any
                 realistic AI image, together with Meta's AI label).

Assets it needs next to it: WeshByte_logo_light.png, W_mark_full_light.png,
Cairo-700.ttf, Cairo-800.ttf.
"""
import argparse, os
from PIL import Image, ImageDraw, ImageFont, features

E = os.path.dirname(os.path.abspath(__file__)) + '/'
INK = (16, 25, 22); GREEN = (183, 243, 75); WHITE = (244, 242, 233)
SIZES = {'feed': (1080, 1350), 'story': (1080, 1920), 'square': (1080, 1080)}
KW = {'layout_engine': ImageFont.Layout.RAQM} if features.check('raqm') else {}
RTL = {'direction': 'rtl'} if KW else {}


def font(weight, size):
    return ImageFont.truetype(E + f'Cairo-{weight}.ttf', size, **KW)


def cover(img, W, H):
    r = max(W / img.width, H / img.height)
    img = img.resize((round(img.width * r), round(img.height * r)), Image.LANCZOS)
    x = (img.width - W) // 2; y = (img.height - H) // 2
    return img.crop((x, y, x + W, y + H))


def fit(path, h):
    im = Image.open(E + path).convert('RGBA')
    return im.resize((round(im.width * h / im.height), h), Image.LANCZOS)


def wrap_rtl(d, text, f, maxw):
    lines, cur = [], ''
    for w in text.split():
        t = (cur + ' ' + w).strip()
        if d.textlength(t, font=f, **RTL) <= maxw or not cur:
            cur = t
        else:
            lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines


def fade(img, top, bottom, strength=235):
    """Ink gradient from transparent at `top` to near solid at `bottom`."""
    W, H = img.size
    g = Image.new('L', (1, H), 0)
    for y in range(max(0, top), H):
        t = min(1, (y - top) / max(1, bottom - top))
        g.putpixel((0, y), int(strength * (t ** 1.4)))
    g = g.resize((W, H))
    img.paste(Image.new('RGB', (W, H), INK), (0, 0), g)


def pill(d, x_right, y, text, f):
    tw = d.textlength(text, font=f, **RTL)
    pad = 22; h = f.size + 22
    d.rounded_rectangle([x_right - tw - 2 * pad, y, x_right, y + h], radius=h // 2, fill=GREEN)
    d.text((x_right - pad, y + h / 2 + 2), text, font=f, fill=INK, anchor='rm', **RTL)
    return h


def draw_title(d, title, W, M, bottom_y):
    f = font(800, 64)
    lines = wrap_rtl(d, title, f, W - 2 * M)[:3]
    lh = 84
    y = bottom_y - lh * len(lines)
    for ln in lines:
        d.text((W - M, y), ln, font=f, fill=WHITE, anchor='ra', **RTL)
        y += lh


def notes_for(source, ai):
    return [t for t in [('المصدر: ' + source) if source else None,
                        'صورة مولّدة بالذكاء الاصطناعي' if ai else None] if t]


def brand(src, out, size='feed', title=None, tag=None, source=None, ai=False, style='band'):
    W, H = SIZES[size]
    img = cover(Image.open(src).convert('RGB'), W, H)
    d = ImageDraw.Draw(img)
    M = 56  # outer margin
    notes = notes_for(source, ai)

    if style == 'corner':
        if title or notes:
            fade(img, int(H * 0.55), H, 245)
            d = ImageDraw.Draw(img)
        mark = fit('W_mark_full_light.png', 54)
        bw, bh = mark.width + 36, mark.height + 32
        badge = Image.new('RGBA', (bw, bh), (0, 0, 0, 0))
        ImageDraw.Draw(badge).rounded_rectangle([0, 0, bw - 1, bh - 1], radius=18, fill=INK + (235,))
        badge.alpha_composite(mark, (18, 16))
        img.paste(badge, (M - 16, M - 16), badge)
        if tag:
            pill(d, W - M + 16, M - 12, tag, font(700, 30))
        y = H - M
        for n in reversed(notes):
            y -= 34; d.text((W - M, y), n, font=font(700, 24), fill=WHITE, anchor='ra', **RTL)
        if title:
            draw_title(d, title, W, M, y - 16)
        img.save(out, quality=93)
        return out

    # band style
    band = 170
    safe = 240 if size == 'story' else 0  # keep the logo above the Reels/Stories UI
    top = H - band - safe
    if title:
        fade(img, top - 560, top - 120, 250)
        d = ImageDraw.Draw(img)
    d.rectangle([0, top, W, H], fill=INK)
    d.rectangle([0, top, W, top + 6], fill=GREEN)
    logo = fit('WeshByte_logo_light.png', 92)
    img.paste(logo, (M, top + (band - logo.height) // 2 + 3), logo)
    right = notes or ['التقنية من العالم، بعيون جزائرية']
    f = font(700, 26)
    ys = top + band // 2 + 3 - (len(right) - 1) * 19
    for i, n in enumerate(right):
        d.text((W - M, ys + i * 38), n, font=f, fill=WHITE if i else GREEN, anchor='rm', **RTL)
    if tag:
        pill(d, W - M, M - 8, tag, font(700, 30))
    if title:
        draw_title(d, title, W, M, top - 34)
    img.save(out, quality=93)
    return out


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('src'); p.add_argument('out')
    p.add_argument('--size', default='feed', choices=SIZES)
    p.add_argument('--title'); p.add_argument('--tag'); p.add_argument('--source')
    p.add_argument('--ai', action='store_true')
    p.add_argument('--style', default='band', choices=['band', 'corner'])
    a = p.parse_args()
    print(brand(a.src, a.out, a.size, a.title, a.tag, a.source, a.ai, a.style))
