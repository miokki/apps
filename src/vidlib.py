"""Wspólne narzędzia renderowania: fonty, tekstury, karty papieru, napisy.

Wszystko rysowane kodem (Pillow + numpy). Brak sieci, brak modeli AI.
"""
import math
import random

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H = 1080, 1920
FPS = 30

FONT_DIRS = {
    "sans_bold": "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    "sans": "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    "serif": "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf",
    "serif_bold": "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf",
    "serif_italic": "/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf",
    "mono": "/usr/share/fonts/truetype/jetbrains-mono/JetBrainsMono-Medium.ttf",
    "mono_bold": "/usr/share/fonts/truetype/jetbrains-mono/JetBrainsMono-Bold.ttf",
}
_font_cache = {}


def font(name, size):
    key = (name, size)
    if key not in _font_cache:
        _font_cache[key] = ImageFont.truetype(FONT_DIRS[name], size)
    return _font_cache[key]


# ---------- easing ----------
def clamp(x, a=0.0, b=1.0):
    return max(a, min(b, x))


def ease_out(x):
    x = clamp(x)
    return 1 - (1 - x) ** 3


def ease_in_out(x):
    x = clamp(x)
    return 3 * x * x - 2 * x * x * x


def prog(t, start, dur):
    """Postęp 0..1 animacji zaczynającej się w `start` i trwającej `dur`."""
    return clamp((t - start) / dur) if dur > 0 else 1.0


# ---------- tekstury ----------
def value_noise(w, h, cell, seed=0):
    """Gładki szum (losowa siatka powiększona bikubicznie), wartości 0..1."""
    rs = np.random.RandomState(seed)
    gw, gh = max(2, w // cell + 2), max(2, h // cell + 2)
    small = (rs.rand(gh, gw) * 255).astype(np.uint8)
    img = Image.fromarray(small, "L").resize((gw * cell, gh * cell), Image.BICUBIC)
    return np.asarray(img.crop((0, 0, w, h)), dtype=np.float32) / 255.0


def grain(w, h, amount=12, seed=0):
    rs = np.random.RandomState(seed)
    return (rs.randn(h, w) * amount).astype(np.float32)


def textured_fill(w, h, color, seed=0, low=0.10, high=8.0, cell=60):
    """Płaszczyzna w kolorze z plamistością (low) i ziarnem (high)."""
    base = np.zeros((h, w, 3), np.float32)
    base[:] = color
    n = value_noise(w, h, cell, seed) - 0.5
    base *= (1 + n[..., None] * low * 2)
    base += grain(w, h, high, seed + 1)[..., None]
    return Image.fromarray(np.clip(base, 0, 255).astype(np.uint8), "RGB")


def vertical_gradient(w, h, stops):
    """stops: lista (pozycja 0..1, (r,g,b))."""
    ys = np.linspace(0, 1, h)
    out = np.zeros((h, 3), np.float32)
    for c in range(3):
        out[:, c] = np.interp(ys, [s[0] for s in stops], [s[1][c] for s in stops])
    arr = np.repeat(out[:, None, :], w, axis=1)
    return arr


def vignette(w, h, strength=0.55):
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    d = np.sqrt(((xx - w / 2) / (w / 2)) ** 2 + ((yy - h / 2) / (h / 2)) ** 2)
    return np.clip(1 - strength * np.clip(d - 0.45, 0, None) ** 1.6, 0, 1)


# ---------- karty papieru (styl akt) ----------
PAPER = (236, 226, 204)
INK = (38, 34, 30)
RED = (178, 34, 34)
HILITE = (255, 214, 64)


def paper_card(w, h, seed=0, color=PAPER, torn=False):
    img = textured_fill(w, h, color, seed=seed, low=0.06, high=6, cell=40).convert("RGBA")
    # lekkie przybrudzenie brzegów
    a = np.asarray(img).astype(np.float32)
    v = vignette(w, h, 0.25)
    a[..., :3] *= v[..., None]
    img = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8), "RGBA")
    if torn:
        mask = Image.new("L", (w, h), 255)
        d = ImageDraw.Draw(mask)
        rs = random.Random(seed)
        pts = [(0, h)]
        x = 0
        while x < w:
            pts.append((x, h - rs.randint(0, 14)))
            x += rs.randint(10, 26)
        pts.append((w, h))
        d.polygon(pts, fill=0)
        img.putalpha(mask)
    return img


def with_shadow(card, blur=18, offset=(10, 14), opacity=110):
    w, h = card.size
    pad = blur * 3
    out = Image.new("RGBA", (w + pad * 2, h + pad * 2), (0, 0, 0, 0))
    sh = Image.new("RGBA", card.size, (0, 0, 0, opacity))
    sh.putalpha(Image.eval(card.getchannel("A"), lambda v: v * opacity // 255))
    out.alpha_composite(sh, (pad + offset[0], pad + offset[1]))
    out = out.filter(ImageFilter.GaussianBlur(blur))
    out.alpha_composite(card, (pad, pad))
    return out


def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for wd in words:
        test = (cur + " " + wd).strip()
        if draw.textlength(test, font=fnt) <= max_w:
            cur = test
        else:
            if cur:
                lines.append(cur)
            cur = wd
    if cur:
        lines.append(cur)
    return lines


def draw_text_block(img, xy, text, fnt, fill, max_w, spacing=1.25, align="left"):
    d = ImageDraw.Draw(img)
    x, y = xy
    lh = int(fnt.size * spacing)
    for line in text.split("\n"):
        for ln in wrap(d, line, fnt, max_w) or [""]:
            if align == "center":
                lw = d.textlength(ln, font=fnt)
                d.text((x + (max_w - lw) / 2, y), ln, font=fnt, fill=fill)
            else:
                d.text((x, y), ln, font=fnt, fill=fill)
            y += lh
    return y


def stamp(text, size=86, color=RED, angle=-12, seed=0):
    f = font("mono_bold", size)
    d0 = ImageDraw.Draw(Image.new("L", (1, 1)))
    tw = int(d0.textlength(text, font=f))
    pad = 30
    w, h = tw + pad * 2, size + pad * 2
    img = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.rectangle([6, 6, w - 7, h - 7], outline=color + (255,), width=8)
    d.text((pad, pad - size * 0.12), text, font=f, fill=color + (255,))
    # ubytki tuszu
    a = np.asarray(img).astype(np.float32)
    n = value_noise(w, h, 7, seed)
    a[..., 3] *= np.clip((n - 0.18) * 2.2, 0, 1)
    img = Image.fromarray(a.astype(np.uint8), "RGBA")
    return img.rotate(angle, expand=True, resample=Image.BICUBIC)


def paste_center(base, layer, cx, cy, alpha=1.0, scale=1.0, angle=0.0):
    """Wkleja warstwę RGBA wyśrodkowaną w (cx,cy) z alfą/skalą/obrotem."""
    if scale != 1.0:
        layer = layer.resize((max(1, int(layer.width * scale)), max(1, int(layer.height * scale))),
                             Image.BILINEAR)
    if angle:
        layer = layer.rotate(angle, expand=True, resample=Image.BILINEAR)
    if alpha < 1.0:
        if alpha <= 0:
            return
        layer = layer.copy()
        layer.putalpha(Image.eval(layer.getchannel("A"), lambda v: int(v * alpha)))
    x = int(cx - layer.width / 2)
    y = int(cy - layer.height / 2)
    base.alpha_composite(layer, (x, y)) if _fits(base, layer, x, y) else _safe_composite(base, layer, x, y)


def _fits(base, layer, x, y):
    return x >= 0 and y >= 0 and x + layer.width <= base.width and y + layer.height <= base.height


def _safe_composite(base, layer, x, y):
    bx0, by0 = max(0, x), max(0, y)
    bx1, by1 = min(base.width, x + layer.width), min(base.height, y + layer.height)
    if bx1 <= bx0 or by1 <= by0:
        return
    crop = layer.crop((bx0 - x, by0 - y, bx1 - x, by1 - y))
    base.alpha_composite(crop, (bx0, by0))


def ken_burns(big, t, dur, z0=1.0, z1=1.08, dx=0, dy=0):
    """Wycina kadr W×H z większego obrazu z płynnym zoomem/przesunięciem."""
    p = ease_in_out(t / dur if dur else 0)
    z = z0 + (z1 - z0) * p
    # kadr w układzie obrazu big (big >= W×H, te same proporcje)
    scale = big.width / W
    cw, ch = W * scale / z, H * scale / z
    cx = big.width / 2 + dx * p * scale
    cy = big.height / 2 + dy * p * scale
    box = (cx - cw / 2, cy - ch / 2, cx + cw / 2, cy + ch / 2)
    return big.resize((W, H), Image.BILINEAR, box=box)


# ---------- napisy ----------
class Captions:
    """Napisy w stylu Shorts: duże, z obrysem, w dolnej części kadru."""

    def __init__(self, y=1330, size=66, max_w=940):
        self.y, self.size, self.max_w = y, size, max_w
        self.cache = {}

    def layer(self, text):
        if text in self.cache:
            return self.cache[text]
        f = font("sans_bold", self.size)
        img = Image.new("RGBA", (W, 400), (0, 0, 0, 0))
        d = ImageDraw.Draw(img)
        lines = wrap(d, text, f, self.max_w)
        lh = int(self.size * 1.22)
        y = 10
        for ln in lines[:3]:
            lw = d.textlength(ln, font=f)
            d.text(((W - lw) / 2, y), ln, font=f, fill=(255, 255, 255, 255),
                   stroke_width=7, stroke_fill=(0, 0, 0, 255))
            y += lh
        img = img.crop((0, 0, W, y + 14))
        self.cache[text] = img
        return img

    def draw(self, base, text):
        if text:
            base.alpha_composite(self.layer(text), (0, self.y))


def placeholder_badge():
    """Stałe oznaczenie: głos syntetyczny = zastępstwo lektora."""
    f = font("sans_bold", 26)
    txt = "GŁOS TYMCZASOWY: SYNTEZATOR (docelowo lektor-autor)"
    d0 = ImageDraw.Draw(Image.new("L", (1, 1)))
    tw = int(d0.textlength(txt, font=f))
    img = Image.new("RGBA", (tw + 36, 48), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([0, 0, tw + 35, 47], radius=12, fill=(0, 0, 0, 150))
    d.text((18, 9), txt, font=f, fill=(255, 220, 120, 255))
    return img


def star_shape(cx, cy, r_out, r_in, n=8, rot=-90):
    pts = []
    for i in range(n * 2):
        r = r_out if i % 2 == 0 else r_in
        a = math.radians(rot + i * 180 / n)
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    return pts


def glow(img_size, cx, cy, radius, color, strength=1.0):
    """Miękka poświata (RGBA) – rysowana jako rozmyte koło."""
    w, h = img_size
    layer = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    d.ellipse([cx - radius, cy - radius, cx + radius, cy + radius],
              fill=color + (int(200 * strength),))
    return layer.filter(ImageFilter.GaussianBlur(radius * 0.6))
