"""WeshByte Reel v2: kinetic-typography motion design (style taken from the owner's 5 reference Reels, Dec 2026).
Light editorial background, big lime accent shapes, word-by-word reveals with mixed sizes,
floating cards with soft shadows, phone mockups, whoosh/hit sound effects on every entrance, a generated bass bed.
Everything is generated here: no third-party footage, logos or music."""
import os, sys, math, wave, subprocess, tempfile
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from wbrender import font, mark, INK, GREEN, WHITE
W, H, FPS = 1080, 1920, 30
SAFE_TOP, SAFE_BOTTOM = 300, 1520

def ease_out(t): t = max(0., min(1., t)); return 1 - (1 - t) ** 3
def ease_back(t):
    t = max(0., min(1., t)); c = 1.70158; return 1 + (c + 1) * (t - 1) ** 3 + c * (t - 1) ** 2

# ---------- static background ----------
def background(dark=False):
    bg = Image.new('RGB', (W, H), INK if dark else WHITE)
    g = np.zeros((H, W), np.float32)
    yy, xx = np.mgrid[0:H, 0:W]
    r = np.sqrt(((xx - W / 2) / W) ** 2 + ((yy - H / 2) / H) ** 2)
    vig = np.clip((r - 0.25) * 0.9, 0, 0.35)
    arr = np.asarray(bg).astype(np.float32)
    arr = arr * (1 - vig[..., None])
    noise = np.random.default_rng(7).normal(0, 3.5, (H, W, 1))
    arr = np.clip(arr + noise, 0, 255).astype(np.uint8)
    im = Image.fromarray(arr).convert('RGBA'); d = ImageDraw.Draw(im)
    fg = (60, 70, 66) if not dark else (150, 160, 155)
    # editorial micro text + corner brackets
    d.text((W - 70, 230), 'WESHBYTE  ·  DZ  ·  2026', font=font(700, 22), fill=fg, anchor='ra')
    d.text((70, 230), '@weshbyte', font=font(700, 22), fill=fg, anchor='la')
    for (x, y, sx, sy) in [(60, 270, 1, 1), (W - 60, 270, -1, 1), (60, 1560, 1, -1), (W - 60, 1560, -1, -1)]:
        d.line((x, y, x + 50 * sx, y), fill=fg, width=3); d.line((x, y, x, y + 50 * sy), fill=fg, width=3)
    return im

# ---------- elements ----------
def shadowed(card, blur=28, off=(0, 24), alpha=90):
    pad = blur * 3
    sh = Image.new('RGBA', (card.width + pad * 2, card.height + pad * 2), (0, 0, 0, 0))
    m = Image.new('RGBA', card.size, (0, 0, 0, alpha)); m.putalpha(card.getchannel('A').point(lambda v: v * alpha // 255))
    sh.alpha_composite(m, (pad + off[0], pad + off[1])); sh = sh.filter(ImageFilter.GaussianBlur(blur))
    sh.alpha_composite(card, (pad, pad)); return sh, pad

def word_sprites(words):
    """words: list of (text, size, weight, color, box) -> list of RGBA sprites"""
    out = []
    for t, size, wt, col, box in words:
        f = font(wt, size)
        tmp = ImageDraw.Draw(Image.new('RGBA', (10, 10)))
        bb = tmp.textbbox((0, 0), t, font=f, direction='rtl', language='ar')
        w, h = bb[2] - bb[0] + 24, int(size * 1.45)
        sp = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(sp)
        if box: d.rounded_rectangle((0, int(h * 0.12), w - 1, h - int(h * 0.08)), 14, fill=box)
        d.text((w - 12, h // 2), t, font=f, fill=col, anchor='rm', direction='rtl', language='ar')
        out.append(sp)
    return out

def phone(lines, title='الإعدادات'):
    """Simple drawn phone mockup listing a settings path, last line highlighted."""
    pw, ph = 520, 900
    p = Image.new('RGBA', (pw, ph), (0, 0, 0, 0)); d = ImageDraw.Draw(p)
    d.rounded_rectangle((0, 0, pw - 1, ph - 1), 70, fill=INK)
    d.rounded_rectangle((18, 18, pw - 19, ph - 19), 56, fill=(250, 249, 244))
    d.rounded_rectangle((pw // 2 - 70, 34, pw // 2 + 70, 62), 14, fill=INK)
    d.text((pw - 60, 120), title, font=font(800, 44), fill=INK, anchor='ra', direction='rtl', language='ar')
    y = 210
    for i, ln in enumerate(lines):
        hi = i == len(lines) - 1
        d.rounded_rectangle((44, y, pw - 44, y + 100), 24, fill=GREEN if hi else (234, 233, 226))
        d.text((pw - 76, y + 50), ln, font=font(700, 34), fill=INK, anchor='rm', direction='rtl', language='ar')
        if hi:  # toggle
            d.rounded_rectangle((70, y + 30, 150, y + 70), 20, fill=INK); d.ellipse((112, y + 34, 144, y + 66), fill=GREEN)
        else:
            d.text((80, y + 50), '<', font=font(700, 34), fill=(120, 128, 124), anchor='lm')
        y += 124
    return p

def badge(size=300):
    b = Image.new('RGBA', (size, size), (0, 0, 0, 0)); d = ImageDraw.Draw(b)
    d.rounded_rectangle((0, 0, size - 1, size - 1), size // 4, fill=WHITE)
    m = mark(int(size * 0.78)); b.alpha_composite(m, ((size - m.width) // 2, (size - m.height) // 2)); return b

# ---------- audio ----------
SR = 44100
def _whoosh(dur=0.35, rng=np.random.default_rng(1)):
    n = int(SR * dur); x = rng.normal(0, 1, n)
    # sweep a one-pole low-pass from dark to bright and back
    env = np.sin(np.linspace(0, np.pi, n)) ** 2
    cut = 0.02 + 0.35 * np.sin(np.linspace(0, np.pi, n))
    y = np.zeros(n); s = 0.
    for i in range(n): s += cut[i] * (x[i] - s); y[i] = s
    return y * env * 0.5
def _hit(dur=0.45):
    t = np.arange(int(SR * dur)) / SR
    f = 120 * np.exp(-t * 18) + 45
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 9) * 0.9
def _tick(dur=0.06):
    t = np.arange(int(SR * dur)) / SR
    return np.sin(2 * np.pi * 2400 * t) * np.exp(-t * 90) * 0.25
def _bed(total, bpm=100):
    n = int(SR * total); out = np.zeros(n); beat = 60 / bpm
    t = np.arange(n) / SR
    # soft pad: two detuned low sines with slow swell (Am-ish)
    pad = (np.sin(2 * np.pi * 110 * t) + 0.6 * np.sin(2 * np.pi * 164.8 * t) + 0.4 * np.sin(2 * np.pi * 220.5 * t)) * 0.05
    out += pad * (0.6 + 0.4 * np.sin(2 * np.pi * t / (beat * 8)))
    k = _hit(0.3) * 0.55; hh = _tick(0.04) * 0.5
    b = 0
    while b * beat < total:
        i = int(b * beat * SR)
        if b % 2 == 0: out[i:i + len(k)] += k[:max(0, min(len(k), n - i))]
        j = int((b + 0.5) * beat * SR)
        if j < n: out[j:j + len(hh)] += hh[:max(0, min(len(hh), n - j))]
        b += 1
    fade = int(SR * 0.6); out[-fade:] *= np.linspace(1, 0, fade); out[:fade // 3] *= np.linspace(0, 1, fade // 3)
    return out
def build_audio(total, events, path):
    a = _bed(total)
    sfx = {'whoosh': _whoosh(), 'hit': _hit(), 'tick': _tick()}
    for t, kind in events:
        s = sfx[kind] * (0.8 if kind == 'whoosh' else 1.0); i = int(t * SR)
        if i < len(a): a[i:i + len(s)] += s[:len(a) - i]
    a = a / max(1e-6, np.abs(a).max()) * 0.85
    st = np.stack([a, a], 1); pcm = (st * 32767).astype(np.int16)
    with wave.open(path, 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())

# ---------- scenes ----------
# Each scene returns draw(frame, t) and a list of (time_offset, sfx).
def scene_stripe_title(words, sub=None, dur=2.6):
    """Lime stripe sweeps across, then the title words pop in one by one (mixed sizes)."""
    spr = word_sprites(words)
    def draw(fr, t):
        d = ImageDraw.Draw(fr)
        s = ease_out(t / 0.35); x0 = int(W * (1 - s))
        d.polygon([(x0, 760), (W + 40, 700), (W + 40, 820), (x0, 880)], fill=GREEN) if s < 1 else d.polygon([(0, 790), (W, 730), (W, 850), (0, 910)], fill=GREEN)
        _place_words(fr, spr, t - 0.25, y=950, gap=0.16)
        if sub and t > 0.3 + 0.16 * len(spr):
            a = ease_out((t - 0.3 - 0.16 * len(spr)) / 0.3)
            dd = ImageDraw.Draw(fr)
            dd.text((W - 90, 1330 + int((1 - a) * 30)), sub, font=font(400, 46), fill=(60, 70, 66, int(255 * a)), anchor='ra', direction='rtl', language='ar')
    ev = [(0.0, 'whoosh')] + [(0.25 + 0.16 * i, 'tick') for i in range(len(spr))] + [(0.25 + 0.16 * (len(spr) - 1), 'hit')]
    return draw, ev, dur

def _place_words(fr, spr, t, y, gap=0.15, right=W - 90, maxw=W - 180, line_h=None):
    """Right-to-left word flow with wrapping; each word blurs+slides in at its own time."""
    yy = y; rows = []; row = []; used = 0
    for s in spr:
        if row and used + s.width - 6 > maxw:
            rows.append(row); row = []; used = 0
        row.append(s); used += s.width - 6
    rows.append(row)
    k = 0
    for row in rows:
        x = right; lh = max(s.height for s in row)
        for s in row:
            tt = t - k * gap; k += 1
            if tt <= 0: x -= s.width - 6; continue
            a = ease_out(tt / 0.28); sc = 0.8 + 0.2 * ease_back(tt / 0.32)
            sp = s.resize((max(1, int(s.width * sc)), max(1, int(s.height * sc))))
            if a < 1:
                sp = sp.filter(ImageFilter.GaussianBlur((1 - a) * 8))
                sp.putalpha(sp.getchannel('A').point(lambda v: int(v * a)))
            fr.alpha_composite(sp, (x - sp.width + int((1 - a) * -60), yy + (lh - sp.height)))
            x -= s.width - 6
        yy += lh
    return yy

def scene_circle_point(n, words, dur=3.2):
    """Big lime circle grows, number badge pops, the point's words build beside it."""
    spr = word_sprites(words)
    def draw(fr, t):
        d = ImageDraw.Draw(fr)
        r = int(330 * ease_back(t / 0.45)); cx, cy = 330, 700
        if r > 0: d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=GREEN)
        a = ease_back((t - 0.2) / 0.35)
        if a > 0:
            s = int(200 * a); num = Image.new('RGBA', (220, 220), (0, 0, 0, 0)); nd = ImageDraw.Draw(num)
            nd.rounded_rectangle((0, 0, 219, 219), 50, fill=INK); nd.text((110, 104), str(n), font=font(800, 150), fill=GREEN, anchor='mm')
            num = num.resize((max(1, s), max(1, s))); sh, pad = shadowed(num, 20, (0, 16), 70)
            fr.alpha_composite(sh, (cx - s // 2 - pad, cy - s // 2 - pad))
        _place_words(fr, spr, t - 0.45, y=1080, gap=0.14)
    ev = [(0.0, 'whoosh'), (0.2, 'hit')] + [(0.45 + 0.14 * i, 'tick') for i in range(len(spr))]
    return draw, ev, dur

def scene_phone(lines, caption_words, dur=3.6):
    """Phone mockup slides up with a tilt, highlighted setting; caption builds above."""
    ph = phone(lines); sh0, pad = shadowed(ph, 34, (0, 30), 110)
    spr = word_sprites(caption_words)
    def draw(fr, t):
        _place_words(fr, spr, t, y=360, gap=0.12)
        a = ease_out((t - 0.15) / 0.55)
        ang = (1 - a) * 12 - 4 * math.sin(t * 1.2) * 0.3
        im = sh0.rotate(ang, resample=Image.BICUBIC, expand=True)
        x = (W - im.width) // 2; y = int(620 + (1 - a) * 900)
        fr.alpha_composite(im, (x, y))
    ev = [(0.0, 'tick'), (0.15, 'whoosh'), (0.7, 'hit')]
    return draw, ev, dur

def scene_outro(words, dur=2.6):
    spr = word_sprites(words); b = badge(300); sh, pad = shadowed(b, 26, (0, 20), 90)
    def draw(fr, t):
        a = ease_back(t / 0.45)
        if a > 0:
            s = max(1, int(sh.width * a)); im = sh.resize((s, max(1, int(sh.height * a))))
            fr.alpha_composite(im, ((W - im.width) // 2, 560 + (sh.height - im.height) // 2))
        _place_words(fr, spr, t - 0.4, y=1020, gap=0.12)
    ev = [(0.0, 'whoosh'), (0.15, 'hit')] + [(0.4 + 0.12 * i, 'tick') for i in range(len(spr))]
    return draw, ev, dur

def render(scenes, out_path, dark=False):
    bg = background(dark); total = sum(s[2] for s in scenes)
    events = []; t0 = 0.
    for _, ev, dur in scenes:
        events += [(t0 + a, k) for a, k in ev]; t0 += dur
    tmp = tempfile.mkdtemp(); wav = os.path.join(tmp, 'a.wav'); build_audio(total, events, wav)
    cmd = ['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
           '-i', wav, '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-preset', 'medium', '-crf', '20', '-c:a', 'aac', '-b:a', '128k',
           '-shortest', '-movflags', '+faststart', out_path]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for draw, ev, dur in scenes:
        nfr = int(dur * FPS)
        for f in range(nfr):
            t = f / FPS; fr = bg.copy()
            draw(fr, t)
            # quick exit: last 0.2 s zoom-blur out
            if t > dur - 0.2:
                k = (t - (dur - 0.2)) / 0.2
                z = fr.resize((int(W * (1 + 0.08 * k)), int(H * (1 + 0.08 * k))))
                z = z.crop(((z.width - W) // 2, (z.height - H) // 2, (z.width - W) // 2 + W, (z.height - H) // 2 + H)).filter(ImageFilter.GaussianBlur(6 * k))
                fr = z
            p.stdin.write(fr.convert('RGB').tobytes())
    p.stdin.close(); p.wait(); return out_path

# ---------- image scenes (generated or licensed images) ----------
def _rounded(im, r):
    m = Image.new('L', im.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, im.width - 1, im.height - 1), r, fill=255)
    im = im.convert('RGBA'); im.putalpha(m); return im

def _corner_badge():
    here = os.path.dirname(os.path.abspath(__file__)) + '/'
    mk = Image.open(here + 'W_mark_full_light.png').convert('RGBA')
    mk = mk.resize((round(mk.width * 54 / mk.height), 54), Image.LANCZOS)
    b = Image.new('RGBA', (mk.width + 36, mk.height + 32), (0, 0, 0, 0))
    ImageDraw.Draw(b).rounded_rectangle((0, 0, b.width - 1, b.height - 1), 18, fill=INK + (225,))
    b.alpha_composite(mk, (18, 16)); return b

def scene_image(img_path, words, sub=None, dur=3.2, zoom=0.08):
    """Full-bleed vertical image with a slow push-in, ink fade at the bottom,
    the W badge in the corner and the words building over the fade (light text).
    Word colours: pass WHITE for normal words and INK on a GREEN box for the key word."""
    src = Image.open(img_path).convert('RGB')
    r = max(W / src.width, H / src.height) * (1 + zoom)
    big = src.resize((round(src.width * r), round(src.height * r)), Image.LANCZOS)
    fade = Image.new('L', (1, H), 0)
    for y in range(H):
        t = (y - H * 0.45) / (H * 0.4)
        fade.putpixel((0, y), int(235 * max(0, min(1, t)) ** 1.3))
    fade = fade.resize((W, H)); ink = Image.new('RGBA', (W, H), INK + (255,))
    badge_im = _corner_badge(); spr = word_sprites(words)
    def draw(fr, t):
        s = (1 + zoom * (t / dur)) / (1 + zoom)  # crop window shrinks over time -> slow push-in
        cw, ch = int(W / s), int(H / s)
        cw, ch = min(cw, big.width), min(ch, big.height)
        x0, y0 = (big.width - cw) // 2, (big.height - ch) // 2
        frame = big.crop((x0, y0, x0 + cw, y0 + ch)).resize((W, H), Image.BILINEAR).convert('RGBA')
        a = ease_out(t / 0.35)
        if a < 1: frame = frame.filter(ImageFilter.GaussianBlur((1 - a) * 10))
        frame.paste(ink, (0, 0), fade)
        fr.paste(frame, (0, 0))
        fr.alpha_composite(badge_im, (60, 250))
        yb = _place_words(fr, spr, t - 0.35, y=1240, gap=0.15)
        if sub and t > 0.4 + 0.15 * len(spr):
            k = ease_out((t - 0.4 - 0.15 * len(spr)) / 0.3)
            ImageDraw.Draw(fr).text((W - 90, yb + 20 + int((1 - k) * 30)), sub, font=font(700, 46),
                                    fill=WHITE + (int(255 * k),), anchor='ra', direction='rtl', language='ar')
    ev = [(0.0, 'whoosh'), (0.3, 'hit')] + [(0.35 + 0.15 * i, 'tick') for i in range(len(spr))]
    return draw, ev, dur

def scene_image_card(img_path, words, dur=3.2):
    """A non-vertical image as a floating rounded card that slides up and tilts in,
    with the words building below it (ink text on the light background)."""
    src = Image.open(img_path).convert('RGB'); cw = 880
    card = _rounded(src.resize((cw, round(src.height * cw / src.width)), Image.LANCZOS), 36)
    sh0, pad = shadowed(card, 34, (0, 30), 110)
    spr = word_sprites(words); ch = card.height
    def draw(fr, t):
        a = ease_out((t - 0.05) / 0.55)
        ang = (1 - a) * 8
        im = sh0.rotate(ang, resample=Image.BICUBIC, expand=True)
        x = (W - im.width) // 2; y = int(300 - pad + (1 - a) * 900)
        fr.alpha_composite(im, (x, y))
        _place_words(fr, spr, t - 0.5, y=330 + ch + 50, gap=0.14)
    ev = [(0.0, 'whoosh'), (0.55, 'hit')] + [(0.5 + 0.14 * i, 'tick') for i in range(len(spr))]
    return draw, ev, dur
