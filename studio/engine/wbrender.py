"""WeshByte visual engine: branded carousel slides (1080x1350) and Reel frames (1080x1920).
Pure Pillow + libraqm (correct Arabic shaping), no browser needed."""
import os
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__))
INK, GREEN, WHITE = (16, 25, 22), (183, 243, 75), (244, 242, 233)
RAQM = ImageFont.Layout.RAQM
_fc = {}
def font(w, s):
    k = (w, s)
    if k not in _fc:
        _fc[k] = ImageFont.truetype(os.path.join(HERE, f'Cairo-{w}.ttf'), s, layout_engine=RAQM)
    return _fc[k]
def tw(d, t, f):
    return d.textlength(t, font=f, direction='rtl', language='ar')
def wrap(d, text, f, maxw):
    lines = []
    for para in text.split('\n'):
        cur = ''
        for w in para.split(' '):
            t = (cur + ' ' + w).strip()
            if tw(d, t, f) <= maxw or not cur:
                cur = t
            else:
                lines.append(cur); cur = w
        lines.append(cur)
    return lines
def draw_rtl(d, x_right, y, text, f, fill, maxw, lh=1.35, color_words=None):
    """Draw wrapped RTL text right-aligned at x_right. Returns bottom y."""
    for line in wrap(d, text, f, maxw):
        d.text((x_right, y), line, font=f, fill=fill, anchor='ra', direction='rtl', language='ar')
        y += int(f.size * lh)
    return y
_mark = None
def mark(size):
    global _mark
    if _mark is None:
        _mark = Image.open(os.path.join(HERE, 'W_mark.png')).convert('RGBA')
    m = _mark.copy(); m.thumbnail((size, size)); return m
def brand_footer(im, d, dark, page=None, W=1080, bottom=70, swipe=False):
    H = im.height; y = H - bottom - 76
    badge = Image.new('RGBA', (76, 76), (0, 0, 0, 0))
    bd = ImageDraw.Draw(badge); bd.rounded_rectangle((0, 0, 75, 75), 20, fill=WHITE if dark else INK)
    m = mark(58); badge.alpha_composite(m, ((76 - m.width) // 2, (76 - m.height) // 2))
    im.paste(badge, (W - 96 - 76, y), badge)
    d.text((W - 96 - 76 - 18, y + 38), 'WeshByte', font=font(700, 36), fill=WHITE if dark else INK, anchor='rm')
    if page:
        d.text((96, y + 38), page, font=font(700, 32), fill=(140, 150, 145), anchor='lm')
    if swipe:
        d.text((96, y + 38), 'اسحب  <', font=font(700, 34), fill=GREEN, anchor='lm', direction='rtl', language='ar')
def pill(d, x_right, y, text, f, bg, fg, padx=28, pady=8):
    w = tw(d, text, f); h = f.size + 2 * pady + 10
    d.rounded_rectangle((x_right - w - 2 * padx, y, x_right, y + h), h // 2, fill=bg)
    d.text((x_right - padx, y + h // 2), text, font=f, fill=fg, anchor='rm', direction='rtl', language='ar')
    return y + h
def cover_slide(tag, title, sub, W=1080, H=1350):
    im = Image.new('RGBA', (W, H), INK); d = ImageDraw.Draw(im)
    y = pill(d, W - 96, 110, tag, font(800, 34), GREEN, INK)
    y = draw_rtl(d, W - 96, y + 110, title, font(800, 116), WHITE, W - 192, 1.3)
    d.rectangle((W - 96 - 160, y + 40, W - 96, y + 52), fill=GREEN)
    draw_rtl(d, W - 96, y + 100, sub, font(400, 48), (200, 204, 196), W - 192, 1.55)
    brand_footer(im, d, True, swipe=True); return im
def tip_slide(n, title, body, path_lines, page, W=1080, H=1350):
    im = Image.new('RGBA', (W, H), WHITE); d = ImageDraw.Draw(im)
    # number in a green circle
    d.ellipse((W - 96 - 170, 110, W - 96, 280), fill=GREEN)
    d.text((W - 96 - 85, 190), str(n), font=font(800, 120), fill=INK, anchor='mm')
    y = draw_rtl(d, W - 96, 340, title, font(800, 84), INK, W - 192, 1.3)
    y = draw_rtl(d, W - 96, y + 24, body, font(400, 50), INK, W - 192, 1.6)
    if path_lines:
        f = font(700, 40); lines = []
        for pl in path_lines: lines += wrap(d, pl, f, W - 192 - 68)
        h = len(lines) * int(40 * 1.6) + 52
        d.rounded_rectangle((96, y + 60, W - 96, y + 60 + h), 24, fill=INK)
        yy = y + 60 + 26
        for ln in lines:
            d.text((W - 96 - 34, yy), ln, font=f, fill=WHITE, anchor='ra', direction='rtl', language='ar'); yy += int(40 * 1.6)
    brand_footer(im, d, False, page=page); return im
def cta_slide(tag, title, sub, page, W=1080, H=1350):
    im = Image.new('RGBA', (W, H), INK); d = ImageDraw.Draw(im)
    y = pill(d, W - 96, 110, tag, font(800, 34), GREEN, INK)
    y = draw_rtl(d, W - 96, y + 140, title, font(800, 112), GREEN, W - 192, 1.32)
    draw_rtl(d, W - 96, y + 60, sub, font(400, 52), (200, 204, 196), W - 192, 1.55)
    brand_footer(im, d, True, page=page); return im

# ---------------- Reels (1080x1920, text-led motion, silent-friendly) ----------------
import subprocess, math
def _ease(t):
    t = max(0.0, min(1.0, t)); return 1 - (1 - t) ** 3
def _scene_layer(kind, data, W, H):
    """Static full layer for a scene (drawn once), returned as RGBA."""
    L = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    top = 420  # keep clear of the app's top UI
    if kind == 'hook':
        y = pill(d, W - 90, top, data.get('tag', 'WeshByte'), font(800, 44), GREEN, INK)
        y = draw_rtl(d, W - 90, y + 60, data['title'], font(800, 118), WHITE, W - 200, 1.28)
        if data.get('sub'): draw_rtl(d, W - 90, y + 40, data['sub'], font(400, 54), (200, 204, 196), W - 200, 1.5)
    elif kind == 'point':
        d.ellipse((W - 90 - 190, top, W - 90, top + 190), fill=GREEN)
        d.text((W - 90 - 95, top + 92), str(data['n']), font=font(800, 130), fill=INK, anchor='mm')
        y = draw_rtl(d, W - 90, top + 250, data['title'], font(800, 96), WHITE, W - 200, 1.3)
        y = draw_rtl(d, W - 90, y + 30, data['body'], font(400, 56), (210, 214, 206), W - 200, 1.55)
        if data.get('path'):
            f = font(700, 46); lines = []
            for pl in data['path']: lines += wrap(d, pl, f, W - 200 - 70)
            h = len(lines) * int(46 * 1.55) + 56
            d.rounded_rectangle((110, y + 50, W - 90, y + 50 + h), 28, fill=WHITE)
            yy = y + 50 + 28
            for ln in lines:
                d.text((W - 90 - 35, yy), ln, font=f, fill=INK, anchor='ra', direction='rtl', language='ar'); yy += int(46 * 1.55)
    elif kind == 'cta':
        y = draw_rtl(d, W - 90, top + 80, data['title'], font(800, 112), GREEN, W - 200, 1.3)
        draw_rtl(d, W - 90, y + 50, data.get('sub', ''), font(400, 56), (210, 214, 206), W - 200, 1.5)
        m = mark(260); badge = Image.new('RGBA', (330, 330), (0, 0, 0, 0)); bd = ImageDraw.Draw(badge)
        bd.rounded_rectangle((0, 0, 329, 329), 70, fill=WHITE); badge.alpha_composite(m, ((330 - m.width) // 2, (330 - m.height) // 2))
        L.alpha_composite(badge, ((W - 330) // 2, 1240))
    return L
def make_reel(scenes, out_path, fps=30, W=1080, H=1920):
    """scenes: list of (kind, seconds, data). Writes an H.264 MP4 (silent)."""
    layers = [(_scene_layer(k, dt, W, H), sec) for k, sec, dt in scenes]
    total = sum(s for _, s in layers); n = int(total * fps)
    cmd = ['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(fps), '-i', '-',
           '-f', 'lavfi', '-i', f'anullsrc=r=44100:cl=stereo', '-t', f'{total}',
           '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-preset', 'medium', '-crf', '20', '-c:a', 'aac', '-b:a', '64k',
           '-shortest', '-movflags', '+faststart', out_path]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    base = Image.new('RGBA', (W, H), INK); bd = ImageDraw.Draw(base)
    # subtle grid + footer brand drawn once
    for x in range(0, W, 120): bd.line((x, 0, x, H), fill=(22, 33, 29), width=1)
    for y in range(0, H, 120): bd.line((0, y, W, y), fill=(22, 33, 29), width=1)
    brand_footer(base, bd, True, bottom=400)
    t0 = 0.0
    for idx, (layer, sec) in enumerate(layers):
        frames = int(sec * fps)
        for f in range(frames):
            t = f / fps; frame = base.copy()
            a_in = _ease(t / 0.45); a_out = 1 - _ease((t - (sec - 0.3)) / 0.3) if t > sec - 0.3 else 1
            alpha = a_in * a_out; dy = int((1 - a_in) * 70)
            lay = layer
            if alpha < 1:
                lay = layer.copy(); lay.putalpha(lay.getchannel('A').point(lambda v: int(v * alpha)))
            frame.alpha_composite(lay, (0, dy))
            # progress bar at the top of the safe zone
            gt = (t0 + t) / total; fd = ImageDraw.Draw(frame)
            fd.rectangle((90, 320, W - 90, 330), fill=(40, 52, 47))
            fd.rectangle((W - 90 - int((W - 180) * gt), 320, W - 90, 330), fill=GREEN)
            p.stdin.write(frame.convert('RGB').tobytes())
        t0 += sec
    p.stdin.close(); p.wait()
    return out_path
