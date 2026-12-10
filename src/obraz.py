"""Styl „Opowieść malowana”: warstwowe sceny 2D z fakturą pędzla, paralaksą
i prostą animacją. Postaci wyłącznie jako sylwetki (bez twarzy).
"""
import math
import random

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

from vidlib import (W, H, font, ease_out, ease_in_out, prog, clamp, value_noise, vertical_gradient,
                    vignette, paste_center, wrap, glow, star_shape, paper_card, with_shadow, INK)

GOLD = (240, 196, 92)


def painted_sky(w, h, stops, seed=0):
    arr = vertical_gradient(w, h, stops)
    n1 = value_noise(w, h, 160, seed) - 0.5
    n2 = value_noise(w, h, 35, seed + 1) - 0.5
    arr *= (1 + n1[..., None] * 0.18 + n2[..., None] * 0.06)
    # „płótno”
    rs = np.random.RandomState(seed + 2)
    arr += rs.randn(h, w, 1) * 4
    return Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8), "RGB").convert("RGBA")


def paint_shape(size, polys, color, seed=0, soft=2.5, mottle=0.16):
    """Wypełnia wielokąty kolorem z plamistością pędzla i miękką krawędzią."""
    w, h = size
    mask = Image.new("L", size, 0)
    d = ImageDraw.Draw(mask)
    for p in polys:
        if p[0] == "ellipse":
            d.ellipse(p[1], fill=255)
        elif p[0] == "rect":
            d.rectangle(p[1], fill=255)
        else:
            d.polygon(p, fill=255)
    mask = mask.filter(ImageFilter.GaussianBlur(soft))
    n = value_noise(w, h, 28, seed) - 0.5
    n2 = value_noise(w, h, 7, seed + 9) - 0.5
    col = np.zeros((h, w, 4), np.float32)
    col[..., :3] = color
    col[..., :3] *= (1 + n[..., None] * mottle * 2 + n2[..., None] * 0.08)
    col[..., 3] = np.asarray(mask, np.float32)
    return Image.fromarray(np.clip(col, 0, 255).astype(np.uint8), "RGBA")


def ridge(w, y, amp, seed, step=30, h=None):
    rs = random.Random(seed)
    pts = [(0, h)]
    x = 0
    yy = y
    while x <= w + step:
        yy = clamp(yy + rs.randint(-amp, amp), y - amp * 3, y + amp * 3)
        pts.append((x, yy))
        x += step
    pts.append((w, h))
    return pts


def city_silhouette(w, base_y, seed):
    rs = random.Random(seed)
    polys = []
    x = 0
    while x < w:
        bw = rs.randint(60, 140)
        bh = rs.randint(60, 200)
        polys.append([(x, base_y), (x, base_y - bh), (x + bw, base_y - bh), (x + bw, base_y)])
        if rs.random() < 0.35:  # kopuła
            r = bw // 2
            polys.append(("ellipse", [x, base_y - bh - r, x + bw, base_y - bh + r]))
        x += bw + rs.randint(0, 20)
    return polys


def finish(img, vig=0.55):
    a = np.asarray(img).astype(np.float32)
    a[..., :3] *= vignette(W, H, vig)[..., None]
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8), "RGBA")


def sea_frame(d, t, y0, color, amp=14, speed=1.0, rows=7, w=W, h=H, light=(255, 220, 170)):
    for r in range(rows):
        yy = y0 + r * 46
        ph = t * speed * (1 + r * 0.15) + r
        pts = []
        for x in range(-20, w + 40, 30):
            pts.append((x, yy + amp * math.sin(x / 90 + ph * 2)))
        d.line(pts, fill=light + (int(60 - r * 6),), width=4)


def figure_back(h=700, color=(28, 22, 26, 255), mitre=True, crozier=True):
    """Sylwetka biskupa od tyłu: płaszcz, mitra, pastorał. Bez twarzy."""
    w = int(h * 0.75)
    img = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    cx = w // 2
    d.polygon([(cx - 70, int(h * 0.25)), (cx + 70, int(h * 0.25)), (cx + 170, h), (cx - 170, h)], fill=color)
    d.ellipse([cx - 55, int(h * 0.12), cx + 55, int(h * 0.28)], fill=color)  # głowa (tył)
    if mitre:
        d.polygon([(cx - 55, int(h * 0.16)), (cx, int(h * 0.0)), (cx + 55, int(h * 0.16))], fill=color)
        d.line([(cx, int(h * 0.02)), (cx, int(h * 0.16))], fill=(200, 160, 70, 255), width=6)
    if crozier:
        x = cx + 190
        d.line([(x, int(h * 0.12)), (x, h)], fill=(200, 160, 70, 255), width=12)
        d.arc([x - 60, int(h * 0.02), x + 20, int(h * 0.16)], 180, 360, fill=(200, 160, 70, 255), width=12)
        d.line([(x + 20, int(h * 0.09)), (x + 20, int(h * 0.12))], fill=(200, 160, 70, 255), width=12)
    return img


def title_text(img, text, sub, t, y=300):
    d = ImageDraw.Draw(img)
    a = int(255 * ease_out(prog(t, 0.4, 1.0)))
    f = font("serif_bold", 104)
    yy = y
    for ln in [x for part in text.split("\n") for x in wrap(d, part, f, 960)]:
        lw = d.textlength(ln, font=f)
        d.text(((W - lw) / 2, yy), ln, font=f, fill=(255, 238, 200, a), stroke_width=4,
               stroke_fill=(40, 20, 10, a))
        yy += 118
    if sub:
        f2 = font("serif_italic", 52)
        a2 = int(255 * ease_out(prog(t, 1.2, 1.0)))
        lw = d.textlength(sub, font=f2)
        d.text(((W - lw) / 2, yy + 10), sub, font=f2, fill=(255, 230, 190, a2), stroke_width=3,
               stroke_fill=(40, 20, 10, a2))


# --------------------------------------------------------------------------
class Harbor:
    """Myra o zmierzchu: niebo, słońce, morze, miasto (tytuł)."""

    def __init__(self, p, dur, seed):
        self.p, self.dur, self.seed = p, dur, seed
        bw, bh = int(W * 1.1), int(H * 1.1)
        sky = painted_sky(bw, bh, [(0, (34, 40, 92)), (0.45, (190, 110, 90)), (0.62, (246, 186, 120)),
                                   (1, (80, 60, 80))], seed)
        sky.alpha_composite(glow(sky.size, bw * 0.62, bh * 0.58, 170, (255, 220, 150), 1.0))
        hills = paint_shape(sky.size, [ridge(bw, int(bh * 0.6), 18, seed, 40, bh)], (92, 60, 78), seed + 1)
        sky.alpha_composite(hills)
        city = paint_shape(sky.size, city_silhouette(bw, int(bh * 0.66), seed + 2), (48, 34, 52), seed + 3)
        sky.alpha_composite(city)
        self.bg = sky
        self.sea_y = int(H * 0.66)

    def frame(self, t):
        z = 1.0 + 0.05 * ease_in_out(t / self.dur)
        box_w, box_h = self.bg.width / z, self.bg.height / z
        cx, cy = self.bg.width / 2, self.bg.height / 2
        img = self.bg.resize((W, H), Image.BILINEAR, box=(cx - box_w / 2, cy - box_h / 2, cx + box_w / 2,
                                                           cy + box_h / 2))
        d = ImageDraw.Draw(img)
        d.rectangle([0, self.sea_y, W, H], fill=(46, 52, 92, 255))
        sea_frame(d, t, self.sea_y + 20, None, rows=12)
        # odbicie słońca
        for k in range(10):
            yy = self.sea_y + 30 + k * 40
            ww = 140 - k * 8 + 20 * math.sin(t * 2 + k)
            d.line([(W * 0.62 - ww, yy), (W * 0.62 + ww, yy)], fill=(255, 210, 150, 120), width=6)
        title_text(img, self.p["title"], self.p.get("subtitle", ""), t, y=260)
        return finish(img)


# --------------------------------------------------------------------------
class Scroll:
    """Pergamin z tekstem na malowanym tle (np. „co wiemy na pewno”)."""

    def __init__(self, p, dur, seed):
        self.p, self.dur, self.seed = p, dur, seed
        self.bg = painted_sky(W, H, [(0, (60, 40, 40)), (1, (20, 14, 18))], seed)
        cw = 900
        f = font("serif", 50)
        d0 = ImageDraw.Draw(Image.new("L", (1, 1)))
        items = p["items"]
        lines = []
        for it in items:
            ls = wrap(d0, it, f, cw - 160)
            lines.append(ls)
        ch = 200 + sum(len(ls) for ls in lines) * 64 + len(lines) * 30
        card = paper_card(cw, ch, seed=seed, color=(228, 206, 160), torn=False)
        dd = ImageDraw.Draw(card)
        dd.text((70, 60), p.get("head", ""), font=font("serif_bold", 56), fill=(110, 40, 30))
        self.card, self.lines, self.f, self.ch = card, lines, f, ch

    def frame(self, t):
        img = self.bg.copy()
        card = self.card.copy()
        d = ImageDraw.Draw(card)
        y = 160
        step = max(0.6, (self.dur - 1.5) / max(1, len(self.lines)))
        for i, ls in enumerate(self.lines):
            a = int(255 * prog(t, 0.6 + i * step, 0.5))
            col = (40, 30, 24, a) if not self.p.get("marks") else (40, 30, 24, a)
            mark = self.p.get("marks", [None] * len(self.lines))[i]
            if mark:
                d.text((40, y), mark, font=font("sans_bold", 44), fill=((40, 120, 40) if mark == "✓" else
                                                                         (150, 60, 30)) + (a,))
            for ln in ls:
                d.text((100, y), ln, font=self.f, fill=col)
                y += 64
            y += 30
        paste_center(img, with_shadow(card), W / 2, 760 + (1 - ease_out(prog(t, 0, 0.7))) * 200,
                     alpha=prog(t, 0, 0.4))
        return finish(img)


# --------------------------------------------------------------------------
class NightHouse:
    """Noc, dom z oknem; przez okno wpadają mieszki ze złotem (count)."""

    def __init__(self, p, dur, seed):
        self.p, self.dur, self.seed = p, dur, seed
        bg = painted_sky(W, H, [(0, (10, 14, 40)), (0.6, (30, 36, 80)), (1, (20, 18, 30))], seed)
        rs = random.Random(seed)
        d = ImageDraw.Draw(bg)
        for _ in range(180):
            x, y = rs.randint(0, W), rs.randint(0, 900)
            r = rs.choice([1, 1, 2])
            d.ellipse([x - r, y - r, x + r, y + r], fill=(230, 230, 255, 255))
        bg.alpha_composite(glow(bg.size, 820, 260, 90, (240, 240, 210), 0.9))
        d.ellipse([770, 210, 870, 310], fill=(250, 248, 225, 255))
        bg.alpha_composite(paint_shape(bg.size, [ridge(W, 1180, 10, seed, 50, H)], (26, 24, 40), seed + 1))
        # dom
        house = [[(160, 1500), (160, 980), (560, 760), (960, 980), (960, 1500)]]
        bg.alpha_composite(paint_shape(bg.size, house, (70, 52, 50), seed + 2, mottle=0.09))
        self.win = (470, 1080, 650, 1260)
        self.bg = bg
        self.count = p.get("count", 3)

    def frame(self, t):
        img = self.bg.copy()
        d = ImageDraw.Draw(img)
        x0, y0, x1, y1 = self.win
        flick = 0.85 + 0.15 * math.sin(t * 9) * math.sin(t * 4.3)
        img.alpha_composite(glow(img.size, (x0 + x1) / 2, (y0 + y1) / 2, 150, (255, 190, 90), 0.6 * flick))
        d.rectangle(self.win, fill=(255, 200, 110, 255))
        d.line([((x0 + x1) / 2, y0), ((x0 + x1) / 2, y1)], fill=(60, 40, 30, 255), width=8)
        d.line([(x0, (y0 + y1) / 2), (x1, (y0 + y1) / 2)], fill=(60, 40, 30, 255), width=8)
        # sylwetka postaci w płaszczu przy rogu domu (od tyłu)
        fig = figure_back(380, mitre=False, crozier=False)
        img.alpha_composite(fig, (-30, 1180))
        span = (self.dur - 1.2) / self.count
        landed = 0
        for k in range(self.count):
            st = 0.6 + k * span
            u = prog(t, st, min(1.4, span * 0.8))
            if u <= 0:
                continue
            if u >= 1:
                landed += 1
                continue
            sx, sy = 140, 1300
            ex, ey = (x0 + x1) / 2, (y0 + y1) / 2
            x = sx + (ex - sx) * u
            y = sy + (ey - sy) * u - 380 * math.sin(math.pi * u)
            img.alpha_composite(glow(img.size, x, y, 40, GOLD, 0.8))
            d.ellipse([x - 26, y - 22, x + 26, y + 26], fill=(150, 110, 50, 255))
            d.polygon([(x - 12, y - 22), (x + 12, y - 22), (x, y - 40)], fill=(150, 110, 50, 255))
            d.line([(x - 14, y - 20), (x + 14, y - 20)], fill=GOLD + (255,), width=4)
        # licznik
        f = font("serif_bold", 64)
        d.text((620, 1560), f"{landed} / {self.count}", font=f, fill=(255, 220, 150, 255),
               stroke_width=3, stroke_fill=(30, 20, 10, 255))
        return finish(img)


# --------------------------------------------------------------------------
class Bishop:
    """Wnętrze bazyliki: łuki, migoczące świece, biskup od tyłu."""

    def __init__(self, p, dur, seed):
        self.p, self.dur, self.seed = p, dur, seed
        bg = painted_sky(W, H, [(0, (40, 26, 22)), (0.5, (90, 60, 40)), (1, (30, 20, 16))], seed)
        polys = []
        for i, x in enumerate([60, 400, 740]):
            polys.append([(x, 1500), (x, 600), (x + 60, 600), (x + 60, 1500)])
        bg.alpha_composite(paint_shape(bg.size, polys, (60, 40, 30), seed + 1))
        d = ImageDraw.Draw(bg)
        for x in [120, 460, 800]:
            d.arc([x - 60, 300, x + 280, 900], 180, 360, fill=(70, 48, 36, 255), width=50)
        # okno z jasnym światłem
        bg.alpha_composite(glow(bg.size, W / 2, 520, 180, (255, 220, 160), 0.7))
        d.rectangle([0, 1500, W, H], fill=(46, 32, 26, 255))
        self.bg = bg
        self.fig = figure_back(820)
        self.candles = [(180, 1380), (300, 1420), (780, 1420), (900, 1380)]

    def frame(self, t):
        img = self.bg.copy()
        d = ImageDraw.Draw(img)
        for i, (x, y) in enumerate(self.candles):
            fl = 0.7 + 0.3 * math.sin(t * 11 + i * 2) * math.sin(t * 5.1 + i)
            img.alpha_composite(glow(img.size, x, y - 40, 60 * fl, (255, 200, 110), 0.9))
            d.rectangle([x - 10, y - 30, x + 10, y + 80], fill=(235, 225, 200, 255))
            d.ellipse([x - 7, y - 58, x + 7, y - 30], fill=(255, 220, 120, 255))
        e = ease_out(prog(t, 0.2, 1.6))
        paste_center(img, self.fig, W / 2 + 10, 1240 + 60 * (1 - e), alpha=e)
        return finish(img)


# --------------------------------------------------------------------------
class Storm:
    """Statek na wzburzonym morzu; po calm_at morze się uspokaja."""

    def __init__(self, p, dur, seed):
        self.p, self.dur, self.seed = p, dur, seed
        self.storm_bg = painted_sky(W, H, [(0, (20, 24, 34)), (0.55, (50, 60, 72)), (1, (20, 26, 36))], seed)
        self.calm_bg = painted_sky(W, H, [(0, (90, 120, 170)), (0.55, (230, 200, 160)), (1, (40, 60, 90))],
                                   seed + 1)
        self.calm_at = p.get("calm_at", 0.6) * dur
        rs = np.random.RandomState(seed)
        self.rain = rs.rand(160, 2)

    def ship(self, d, cx, cy, ang):
        def rot(x, y):
            c, s = math.cos(ang), math.sin(ang)
            return (cx + x * c - y * s, cy + x * s + y * c)
        hull = [rot(-170, 0), rot(170, 0), rot(120, 70), rot(-120, 70)]
        d.polygon(hull, fill=(40, 26, 20, 255))
        d.line([rot(0, 0), rot(0, -300)], fill=(40, 26, 20, 255), width=10)
        d.polygon([rot(6, -290), rot(150, -80), rot(6, -60)], fill=(220, 205, 180, 255))
        d.polygon([rot(-6, -260), rot(-120, -70), rot(-6, -60)], fill=(205, 190, 165, 255))

    def frame(self, t):
        calm = ease_in_out(prog(t, self.calm_at, 1.5))
        img = Image.blend(self.storm_bg, self.calm_bg, calm)
        d = ImageDraw.Draw(img)
        amp = 70 * (1 - calm) + 10
        sea_y = 1150
        pts = [(0, H)]
        for x in range(0, W + 30, 30):
            pts.append((x, sea_y + amp * math.sin(x / 120 + t * 2.4) + amp * 0.4 * math.sin(x / 47 - t * 3.1)))
        pts.append((W, H))
        col = tuple(int(a * (1 - calm) + b * calm) for a, b in zip((30, 44, 60), (50, 80, 120)))
        d.polygon(pts, fill=col + (255,))
        sea_frame(d, t, sea_y + 60, None, amp=amp * 0.4, rows=9, light=(200, 220, 240))
        bob = amp * 0.6 * math.sin(t * 2.4 + 4.5)
        ang = 0.18 * (1 - calm) * math.sin(t * 2.0)
        self.ship(d, W / 2, sea_y - 40 + bob, ang)
        if calm < 0.5:
            rs = self.rain
            for (rx, ry) in rs:
                x = (rx * W + t * 300) % W
                y = (ry * H + t * 1500) % H
                d.line([(x, y), (x - 18, y + 50)], fill=(200, 210, 230, int(120 * (1 - 2 * calm))), width=3)
            if (int(t * 10) % 23) == 0 and t < self.calm_at:
                img.alpha_composite(Image.new("RGBA", img.size, (255, 255, 255, 90)))
        else:
            img.alpha_composite(glow(img.size, W * 0.75, 600, 140, (255, 230, 170), (calm - 0.5) * 2))
        return finish(img)


# --------------------------------------------------------------------------
class Voyage:
    """Malowana „mapa”: statek z Miry do Bari (schemat)."""

    def __init__(self, p, dur, seed):
        self.p, self.dur, self.seed = p, dur, seed
        bg = painted_sky(W, H, [(0, (70, 110, 140)), (1, (40, 80, 110))], seed)
        land = (178, 156, 112)
        # stylizowane lądy: „but” Italii u góry, Anatolia na dole po prawej, Grecja pośrodku
        italy = [[(0, 160), (300, 200), (430, 360), (520, 560), (470, 640), (380, 520), (250, 420),
                  (100, 380), (0, 360)]]
        greece = [[(560, 700), (720, 640), (800, 760), (760, 960), (660, 1000), (600, 880)]]
        anat = [[(840, 1100), (W, 1000), (W, 1500), (900, 1480), (820, 1300)]]
        for pol, sd in [(italy, 1), (greece, 2), (anat, 3)]:
            bg.alpha_composite(paint_shape(bg.size, pol, land, seed + sd, mottle=0.07))
        self.bg = bg
        self.myra = (900, 1150)
        self.bari = (440, 420)

    def frame(self, t):
        img = self.bg.copy()
        d = ImageDraw.Draw(img)
        u = ease_in_out(prog(t, 0.8, self.dur - 1.6))
        (ax, ay), (bx, by) = self.myra, self.bari
        ctrl = (560, 1150)

        def bez(s):
            x = (1 - s) ** 2 * ax + 2 * (1 - s) * s * ctrl[0] + s * s * bx
            y = (1 - s) ** 2 * ay + 2 * (1 - s) * s * ctrl[1] + s * s * by
            return x, y
        for k in range(int(60 * u)):
            if k % 2 == 0:
                d.line([bez(k / 60), bez((k + 1) / 60)], fill=(150, 30, 30, 255), width=7)
        for (x, y), name, dx in [(self.myra, "MYRA (Demre)", -330), (self.bari, "BARI", -60)]:
            d.ellipse([x - 14, y - 14, x + 14, y + 14], fill=(40, 26, 20, 255))
            d.text((x + dx, y + 22), name, font=font("serif_bold", 44), fill=(40, 26, 20, 255))
        sx, sy = bez(u)
        d.polygon([(sx - 40, sy), (sx + 40, sy), (sx + 26, sy + 22), (sx - 26, sy + 22)], fill=(40, 26, 20, 255))
        d.polygon([(sx, sy - 70), (sx + 34, sy - 6), (sx, sy - 6)], fill=(235, 225, 200, 255))
        d.text((80, 1580), self.p.get("big", "1087"), font=font("serif_bold", 150), fill=(255, 236, 200, 255),
               stroke_width=4, stroke_fill=(40, 26, 20, 255))
        return finish(img, 0.4)


# --------------------------------------------------------------------------
class WinterWindow:
    """Dziś: zimowa noc, okno ze świecą, padający śnieg, mały dar na parapecie."""

    def __init__(self, p, dur, seed):
        self.p, self.dur, self.seed = p, dur, seed
        bg = painted_sky(W, H, [(0, (16, 22, 48)), (0.7, (40, 50, 90)), (1, (200, 210, 230))], seed)
        bg.alpha_composite(paint_shape(bg.size, [[(0, 1500), (W, 1440), (W, H), (0, H)]], (225, 230, 240), seed + 1))
        wall = [[(0, 0), (W, 0), (W, H), (0, H)]]
        frame_layer = paint_shape(bg.size, wall, (70, 50, 40), seed + 2, mottle=0.08)
        hole = Image.new("L", bg.size, 255)
        ImageDraw.Draw(hole).rectangle([150, 300, 930, 1400], fill=0)
        frame_layer.putalpha(Image.fromarray(np.minimum(np.asarray(frame_layer.getchannel("A")),
                                                        np.asarray(hole))))
        self.bg, self.frame_layer = bg, frame_layer
        rs = np.random.RandomState(seed)
        self.snow = rs.rand(220, 3)

    def frame(self, t):
        img = self.bg.copy()
        d = ImageDraw.Draw(img)
        for (sx, sy, sz) in self.snow:
            x = (sx * W + 30 * math.sin(t + sy * 10)) % W
            y = (sy * H + t * (60 + 80 * sz)) % H
            r = 2 + 4 * sz
            d.ellipse([x - r, y - r, x + r, y + r], fill=(245, 248, 255, 220))
        img.alpha_composite(self.frame_layer)
        d = ImageDraw.Draw(img)
        d.line([(540, 300), (540, 1400)], fill=(70, 50, 40, 255), width=22)
        d.line([(150, 850), (930, 850)], fill=(70, 50, 40, 255), width=22)
        d.rectangle([110, 1400, 970, 1460], fill=(90, 66, 52, 255))
        # świeca
        fl = 0.8 + 0.2 * math.sin(t * 10) * math.sin(t * 3.7)
        img.alpha_composite(glow(img.size, 330, 1270, 120 * fl, (255, 200, 110), 0.9))
        d.rectangle([310, 1290, 350, 1400], fill=(240, 232, 210, 255))
        d.ellipse([320, 1250, 340, 1290], fill=(255, 220, 120, 255))
        # dar
        a = ease_out(prog(t, 1.0, 1.0))
        gx, gy = 700, 1400 - 110 * a
        if a > 0:
            d.rectangle([gx - 80, gy, gx + 80, gy + 110 * a], fill=(150, 30, 40, 255))
            d.rectangle([gx - 10, gy, gx + 10, gy + 110 * a], fill=GOLD + (255,))
        if self.p.get("line"):
            f = font("serif_italic", 56)
            al = int(255 * prog(t, 1.6, 0.8))
            box = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            ImageDraw.Draw(box).rounded_rectangle([90, 380, 990, 640], radius=30, fill=(10, 10, 25, int(170 * al / 255)))
            img.alpha_composite(box)
            d = ImageDraw.Draw(img)
            yy = 420
            for ln in wrap(d, self.p["line"], f, 700):
                lw = d.textlength(ln, font=f)
                d.text(((W - lw) / 2, yy), ln, font=f, fill=(255, 240, 210, al), stroke_width=3,
                       stroke_fill=(20, 20, 40, al))
                yy += 70
        return finish(img, 0.45)


class PaintedSources:
    def __init__(self, p, dur, seed):
        from akta import Sources
        self.inner = Sources(dict(p, paper=(228, 206, 160)), dur, seed)
        self.bg = painted_sky(W, H, [(0, (40, 26, 22)), (1, (16, 12, 14))], seed)
        self.dur = dur

    def frame(self, t):
        img = self.bg.copy()
        paste_center(img, self.inner.card, W / 2, 760 + (1 - ease_out(prog(t, 0, 0.6))) * 300)
        return img


KINDS = {"harbor": Harbor, "scroll": Scroll, "nighthouse": NightHouse, "bishop": Bishop,
         "storm": Storm, "voyage": Voyage, "winter": WinterWindow, "psources": PaintedSources}
