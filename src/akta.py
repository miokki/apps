"""Styl „Akta sprawy”: kolaż dokumentów na biurku, rysowany kodem.

Każda scena: klasa z __init__(params, dur, seed) i frame(t) -> RGBA W×H.
"""
import math
import random

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

from vidlib import (W, H, font, ease_out, ease_in_out, prog, clamp, textured_fill,
                    vignette, paper_card, with_shadow, wrap, stamp, paste_center,
                    ken_burns, star_shape, glow, PAPER, INK, RED, HILITE)

GOLD = (236, 190, 90)
NAVY = (14, 22, 44)


def desk(seed=1):
    """Tło biurka/korka, większe od kadru (do Ken Burnsa)."""
    bw, bh = int(W * 1.12), int(H * 1.12)
    img = textured_fill(bw, bh, (58, 44, 34), seed=seed, low=0.22, high=7, cell=90)
    a = np.asarray(img).astype(np.float32)
    a *= vignette(bw, bh, 0.8)[..., None]
    img = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8), "RGB").convert("RGBA")
    d = ImageDraw.Draw(img)
    rs = random.Random(seed)
    for _ in range(14):  # pinezki/ślady
        x, y = rs.randint(40, bw - 40), rs.randint(40, bh - 40)
        d.ellipse([x - 5, y - 5, x + 5, y + 5], fill=(30, 24, 20, 140))
    return img


_DESK = {}


def base_frame(t, dur, seed):
    if seed not in _DESK:
        _DESK[seed] = desk(seed)
    return ken_burns(_DESK[seed], t, dur, 1.0, 1.06, dx=10, dy=-14).copy()


def pin(d, x, y, color=RED):
    d.ellipse([x - 13, y - 13, x + 13, y + 13], fill=(60, 10, 10, 255))
    d.ellipse([x - 10, y - 12, x + 10, y + 8], fill=color + (255,))
    d.ellipse([x - 4, y - 8, x + 2, y - 2], fill=(255, 200, 200, 255))


def slide_in(t, start=0.0, dur=0.6, dist=1300):
    return (1 - ease_out(prog(t, start, dur))) * dist


# --------------------------------------------------------------------------
class Title:
    """Teczka z numerem akt, tytuł pisany na maszynie, złota gwiazda."""

    def __init__(self, p, dur, seed):
        self.p, self.dur, self.seed = p, dur, seed
        cw, ch = 900, 1000
        card = paper_card(cw, ch, seed=seed + 3, color=(214, 186, 128))
        d = ImageDraw.Draw(card)
        d.rectangle([0, 0, cw, 120], fill=(190, 160, 100, 255))
        d.text((40, 32), p.get("case_no", "AKTA SPRAWY NR 001"), font=font("mono_bold", 50), fill=INK)
        d.line([40, 900, cw - 40, 900], fill=INK, width=3)
        d.text((40, 915), p.get("footer", "OPRACOWANIE: ŹRÓDŁA W OPISIE"), font=font("mono", 30), fill=INK)
        self.card = card
        self.title = p["title"]
        self.subtitle = p.get("subtitle", "")
        self.stamp = stamp(p.get("stamp", "DO ZBADANIA"), 70, seed=seed)

    def frame(self, t):
        img = base_frame(t, self.dur, self.seed)
        card = self.card.copy()
        d = ImageDraw.Draw(card)
        n = int(len(self.title) * prog(t, 0.5, 1.6))
        y = 190
        for ln in wrap(d, self.title[:n], font("mono_bold", 92), 820):
            d.text((40, y), ln, font=font("mono_bold", 92), fill=INK)
            y += 112
        if t > 2.0:
            a = int(255 * prog(t, 2.0, 0.6))
            for ln in wrap(d, self.subtitle, font("serif_italic", 50), 820):
                d.text((40, y + 20), ln, font=font("serif_italic", 50), fill=(60, 50, 40, a))
                y += 62
        # gwiazda
        sp = ease_out(prog(t, 1.2, 1.2))
        if sp > 0:
            cx, cy = 450, 700
            pulse = 1 + 0.06 * math.sin(t * 3)
            card.alpha_composite(glow(card.size, cx, cy, 110 * sp * pulse, GOLD, 0.9))
            d.polygon(star_shape(cx, cy, 120 * sp, 26 * sp, n=8), fill=GOLD + (255,))
        oy = slide_in(t, 0.0, 0.7)
        paste_center(img, with_shadow(card), W / 2, 760 + oy, angle=-1.5)
        if t > 2.6:
            s = 1.7 - 0.7 * ease_out(prog(t, 2.6, 0.25))
            paste_center(img, self.stamp, 700, 1150, alpha=prog(t, 2.6, 0.15), scale=s)
        return img


# --------------------------------------------------------------------------
class Card:
    """Karta dokumentu/cytatu z zakreślaczem i opcjonalną pieczęcią."""

    def __init__(self, p, dur, seed):
        self.p, self.dur, self.seed = p, dur, seed
        self.cw = 920
        self.body_font = font(p.get("font", "serif"), p.get("size", 56))
        self.head_font = font("mono_bold", 36)
        d = ImageDraw.Draw(Image.new("L", (1, 1)))
        self.lines = []
        for para in p["body"].split("\n"):
            self.lines += wrap(d, para, self.body_font, self.cw - 110) or [""]
        lh = int(self.body_font.size * 1.3)
        self.lh = lh
        big_h = 190 if p.get("big") else 0
        ch = 170 + big_h + lh * len(self.lines) + 90
        self.ch = ch
        card = paper_card(self.cw, ch, seed=seed + 7, color=p.get("paper", PAPER), torn=p.get("torn", True))
        dd = ImageDraw.Draw(card)
        dd.text((55, 50), p.get("head", ""), font=self.head_font, fill=(120, 30, 30))
        dd.line([55, 110, self.cw - 55, 110], fill=(150, 130, 110), width=2)
        self.base = card
        self.big_h = big_h
        self.stamp = stamp(p["stamp"], 64, seed=seed) if p.get("stamp") else None
        self.hl = set(p.get("hl", []))
        self.tag = p.get("tag")

    def frame(self, t):
        img = base_frame(t, self.dur, self.seed)
        card = self.base.copy()
        d = ImageDraw.Draw(card)
        y = 150
        if self.p.get("big"):
            bp = ease_out(prog(t, 0.6, 0.5))
            f = font("mono_bold", 150)
            col = RED + (int(255 * bp),)
            d.text((55, y), self.p["big"], font=f, fill=col)
            y += self.big_h
        hl_start = self.p.get("hl_at", 1.0)
        for i, ln in enumerate(self.lines):
            if i in self.hl:
                k = sorted(self.hl).index(i)
                hp = ease_out(prog(t, hl_start + k * 0.45, 0.5))
                lw = d.textlength(ln, font=self.body_font)
                if hp > 0:
                    d.rectangle([48, y + 6, 48 + (lw + 18) * hp, y + self.lh - 4], fill=HILITE + (190,))
            d.text((55, y), ln, font=self.body_font, fill=INK)
            y += self.lh
        oy = slide_in(t, 0.0, 0.6)
        ang = self.p.get("angle", 1.2)
        paste_center(img, with_shadow(card), W / 2 + oy * 0.4, 760 + oy, angle=ang)
        pd = ImageDraw.Draw(img)
        pin(pd, W / 2, 760 - self.ch / 2 + 30 + oy)
        if self.tag:  # etykieta „DOWÓD A” itp.
            tg = stamp(self.tag, 54, color=(30, 30, 30), angle=4, seed=self.seed + 1)
            paste_center(img, tg, 230, 180, alpha=prog(t, 0.3, 0.3))
        if self.stamp is not None:
            st = self.p.get("stamp_at", self.dur * 0.6)
            if t > st:
                s = 1.7 - 0.7 * ease_out(prog(t, st, 0.25))
                paste_center(img, self.stamp, 720, 760 + self.ch / 2 - 40, alpha=prog(t, st, 0.12), scale=s)
        return img


# --------------------------------------------------------------------------
class Timeline:
    """Oś czasu (p.n.e.) z kolejno pojawiającymi się znacznikami."""

    def __init__(self, p, dur, seed):
        self.p, self.dur, self.seed = p, dur, seed
        self.events = p["events"]  # [ [rok_pne, etykieta, wyróżnione?], ... ]
        self.y0, self.y1 = 260, 1220
        self.ymin, self.ymax = p.get("range", [12, 1])
        cw, ch = 960, 1160
        self.card = paper_card(cw, ch, seed=seed + 11, color=(240, 233, 216), torn=False)
        d = ImageDraw.Draw(self.card)
        d.text((40, 40), p.get("head", "OŚ CZASU"), font=font("mono_bold", 40), fill=(120, 30, 30))

    def ypos(self, year):
        return self.y0 + (self.ymin - year) / (self.ymin - self.ymax) * (self.y1 - self.y0) - 120

    def frame(self, t):
        img = base_frame(t, self.dur, self.seed)
        card = self.card.copy()
        d = ImageDraw.Draw(card)
        lp = ease_in_out(prog(t, 0.3, 1.0))
        x = 210
        ya, yb = self.ypos(self.ymin), self.ypos(self.ymax)
        d.line([x, ya, x, ya + (yb - ya) * lp], fill=INK, width=6)
        n = len(self.events)
        step = max(0.5, (self.dur - 2.0) / max(n, 1))
        for i, (yr, label, hot) in enumerate(self.events):
            st = 1.0 + i * step
            a = prog(t, st, 0.35)
            if a <= 0:
                continue
            y = self.ypos(yr)
            col = RED if hot else INK
            r = 16 if hot else 11
            d.ellipse([x - r, y - r, x + r, y + r], fill=col + (int(255 * a),))
            d.text((x - 175, y - 22), f"{yr}", font=font("mono_bold", 40), fill=col + (int(255 * a),))
            off = (1 - ease_out(a)) * 60
            fy = font("sans_bold" if hot else "sans", 38)
            yy = y - 24
            for ln in wrap(d, label, fy, 640):
                d.text((x + 40 + off, yy), ln, font=fy, fill=col + (int(255 * a),))
                yy += 46
            if hot and a >= 1:
                hp = ease_out(prog(t, st + 0.4, 0.5))
                d.rectangle([x + 34, y - 30, x + 34 + 660 * hp, y + 26], outline=RED + (255,), width=4)
        d.text((x - 175, self.y1 - 60), "lata p.n.e.", font=font("mono", 28), fill=(90, 80, 70))
        oy = slide_in(t, 0, 0.6)
        paste_center(img, with_shadow(card), W / 2, 790 + oy, angle=-0.8)
        return img


# --------------------------------------------------------------------------
class StarChart:
    """Nocne niebo: koniunkcja (mode=triple), kometa (comet) lub zbliżenie (merge)."""

    def __init__(self, p, dur, seed):
        self.p, self.dur, self.seed = p, dur, seed
        cw, ch = 960, 1060
        self.cw, self.ch = cw, ch
        rs = np.random.RandomState(seed)
        sky = np.zeros((ch, cw, 3), np.float32)
        sky[:] = NAVY
        n = (np.asarray(Image.fromarray((rs.rand(ch // 40 + 2, cw // 40 + 2) * 255).astype(np.uint8))
                        .resize((cw + 80, ch + 80), Image.BICUBIC))[:ch, :cw] / 255.0)
        sky += (n[..., None] * np.array([18, 22, 40]))
        img = Image.fromarray(np.clip(sky, 0, 255).astype(np.uint8)).convert("RGBA")
        d = ImageDraw.Draw(img)
        for _ in range(420):
            x, y = rs.randint(0, cw), rs.randint(0, ch)
            r = rs.choice([1, 1, 1, 2, 2, 3])
            b = rs.randint(120, 255)
            d.ellipse([x - r, y - r, x + r, y + r], fill=(b, b, min(255, b + 20), 255))
        # stylizowany gwiazdozbiór (schemat, nie mapa astronomiczna)
        cons = [(120, 760), (230, 690), (330, 640), (450, 610), (560, 650), (650, 720), (720, 610),
                (790, 500), (840, 380)]
        d.line(cons, fill=(110, 140, 200, 160), width=2)
        for (x, y) in cons:
            d.ellipse([x - 4, y - 4, x + 4, y + 4], fill=(200, 220, 255, 255))
        d.text((60, 820), p.get("constellation", "RYBY (schemat)"), font=font("mono", 30), fill=(140, 170, 230))
        d.rectangle([0, 0, cw - 1, ch - 1], outline=(200, 190, 160, 255), width=10)
        self.sky = img
        self.tag = stamp(p["tag"], 54, color=(30, 30, 30), angle=4, seed=seed + 1) if p.get("tag") else None

    def frame(self, t):
        img = base_frame(t, self.dur, self.seed)
        card = self.sky.copy()
        d = ImageDraw.Draw(card)
        mode = self.p.get("mode", "triple")
        u = prog(t, 0.6, max(0.1, self.dur - 1.6))
        label_f = font("mono_bold", 32)
        if mode == "triple":
            # Jowisz z pętlą wsteczną względem Saturna: przesunięcie D(u) zeruje się 3 razy
            # (u ≈ 0,17 / 0,5 / 0,83) -> trzy zbliżenia, jak w potrójnej koniunkcji z 7 r. p.n.e.
            def sat(uu):
                return 520 + 40 * uu, 430

            def jup(uu):
                dx = 260 * (uu - 0.5) - 110 * math.sin(2 * math.pi * (uu - 0.5))
                return sat(uu)[0] + dx, 482 - 22 * math.cos(2 * math.pi * (uu - 0.5))

            sx, sy = sat(u)
            jx, jy = jup(u)
            # ślad
            for k in range(0, int(u * 160)):
                tx, ty = jup(k / 160)
                d.ellipse([tx - 2, ty - 2, tx + 2, ty + 2], fill=(255, 210, 120, 120))
            card.alpha_composite(glow(card.size, jx, jy, 34, (255, 220, 150), 0.8))
            d.ellipse([jx - 14, jy - 14, jx + 14, jy + 14], fill=(255, 236, 190, 255))
            d.ellipse([sx - 10, sy - 10, sx + 10, sy + 10], fill=(230, 210, 160, 255))
            d.text((jx - 50, jy + 24), "Jowisz", font=label_f, fill=(255, 230, 170))
            d.text((sx - 50, sy - 60), "Saturn", font=label_f, fill=(230, 215, 170))
            # licznik zbliżeń: minima odległości
            cnt = 0
            prev = None
            dists = []
            for k in range(0, int(u * 400) + 1):
                uu = k / 400
                dists.append(abs(jup(uu)[0] - sat(uu)[0]))
            for k in range(1, len(dists) - 1):
                if dists[k] < dists[k - 1] and dists[k] <= dists[k + 1] and dists[k] < 60:
                    cnt += 1
            if dists and dists[-1] < 25 and cnt == 0:
                cnt = 1
            d.text((60, 900), f"zbliżenia: {min(cnt, 3)}/3", font=font("mono_bold", 52), fill=(255, 214, 64))
            d.text((60, 970), self.p.get("caption", "7 r. p.n.e. – rekonstrukcja poglądowa"),
                   font=font("mono", 28), fill=(170, 180, 210))
        elif mode == "comet":
            cx = 820 - 520 * u
            cy = 200 + 260 * u
            tail = Image.new("RGBA", card.size, (0, 0, 0, 0))
            td = ImageDraw.Draw(tail)
            for i in range(26):
                f = i / 26
                r = 26 - 18 * f
                td.ellipse([cx + 180 * f - r, cy - 90 * f - r, cx + 180 * f + r, cy - 90 * f + r],
                           fill=(200, 230, 255, int(150 * (1 - f))))
            card.alpha_composite(tail.filter(ImageFilter.GaussianBlur(10)))
            card.alpha_composite(glow(card.size, cx, cy, 40, (210, 235, 255), 0.9))
            d.ellipse([cx - 10, cy - 10, cx + 10, cy + 10], fill=(255, 255, 255, 255))
            days = int(70 * ease_out(u))
            d.text((60, 900), f"dni widoczności: {days}{'+' if u >= 0.99 else ''}",
                   font=font("mono_bold", 52), fill=(255, 214, 64))
            d.text((60, 970), self.p.get("caption", "5 r. p.n.e. – zapis w kronice Han (schemat)"),
                   font=font("mono", 28), fill=(170, 180, 210))
        else:  # merge – Jowisz i Wenus zlewają się w jeden punkt
            e = ease_in_out(u)
            vx, vy = 300 + 170 * e, 520 - 40 * e
            jx, jy = 640 - 160 * e, 470 + 10 * e
            merge = clamp((e - 0.85) / 0.15)
            card.alpha_composite(glow(card.size, (vx + jx) / 2, (vy + jy) / 2, 40 + 90 * merge,
                                      (255, 245, 210), 0.5 + 0.5 * merge))
            d.ellipse([vx - 13, vy - 13, vx + 13, vy + 13], fill=(255, 255, 240, 255))
            d.ellipse([jx - 12, jy - 12, jx + 12, jy + 12], fill=(255, 236, 190, 255))
            if merge < 0.5:
                d.text((vx - 140, vy + 26), "Wenus", font=label_f, fill=(255, 250, 220))
                d.text((jx - 10, jy + 26), "Jowisz", font=label_f, fill=(255, 230, 170))
            else:
                d.text(((vx + jx) / 2 - 150, vy + 60), "„jedna gwiazda”?", font=label_f, fill=(255, 240, 200))
            d.text((60, 900), self.p.get("big", "17 VI 2 r. p.n.e."), font=font("mono_bold", 52),
                   fill=(255, 214, 64))
            d.text((60, 970), self.p.get("caption", "rekonstrukcja poglądowa"), font=font("mono", 28),
                   fill=(170, 180, 210))
        oy = slide_in(t, 0, 0.6)
        paste_center(img, with_shadow(card), W / 2, 760 + oy, angle=self.p.get("angle", -1.0))
        if self.tag:
            paste_center(img, self.tag, 230, 180, alpha=prog(t, 0.3, 0.3))
        return img


# --------------------------------------------------------------------------
class RouteMap:
    """Schematyczna mapa: Wschód → Jerozolima → Betlejem, z czerwoną nicią."""

    def __init__(self, p, dur, seed):
        self.p, self.dur, self.seed = p, dur, seed
        cw, ch = 960, 1100
        self.card = paper_card(cw, ch, seed=seed + 5, color=(226, 210, 172), torn=False)
        d = ImageDraw.Draw(self.card)
        d.text((40, 36), p.get("head", "TRASA (schemat, nie w skali)"), font=font("mono_bold", 36),
               fill=(120, 30, 30))
        # stylizowane wybrzeże
        rs = random.Random(seed)
        pts = [(0, 300)]
        y = 300
        while y < ch:
            pts.append((60 + rs.randint(-15, 15), y))
            y += 40
        pts += [(0, ch)]
        d.polygon(pts, fill=(150, 175, 190, 255))
        d.text((10, 980), "Morze Śr.", font=font("serif_italic", 30), fill=(60, 80, 100))
        self.nodes = {"east": (820, 360), "jer": (330, 520), "bet": (330, 840)}
        self.labels = {"east": p.get("east", "WSCHÓD\n(Persja? Babilonia?)"),
                       "jer": "JEROZOLIMA", "bet": "BETLEJEM"}

    def frame(self, t):
        img = base_frame(t, self.dur, self.seed)
        card = self.card.copy()
        d = ImageDraw.Draw(card)
        legs = [("east", "jer", 0.6, 2.4), ("jer", "bet", 0.6 + self.dur * 0.45, 1.6)]
        star_pos = None
        for a, b, st, du in legs:
            pa, pb = self.nodes[a], self.nodes[b]
            u = ease_in_out(prog(t, st, du))
            n = 40
            for k in range(int(n * u)):
                if k % 2 == 0:
                    x1 = pa[0] + (pb[0] - pa[0]) * k / n
                    y1 = pa[1] + (pb[1] - pa[1]) * k / n
                    x2 = pa[0] + (pb[0] - pa[0]) * (k + 1) / n
                    y2 = pa[1] + (pb[1] - pa[1]) * (k + 1) / n
                    d.line([x1, y1, x2, y2], fill=RED + (255,), width=7)
            if 0 < u < 1 or (u >= 1 and a == "jer"):
                star_pos = (pa[0] + (pb[0] - pa[0]) * u, pa[1] + (pb[1] - pa[1]) * u - 70)
        for k, (x, y) in self.nodes.items():
            d.ellipse([x - 14, y - 14, x + 14, y + 14], fill=INK)
            yy = y + 24
            for ln in self.labels[k].split("\n"):
                f = font("mono_bold", 36) if ln.isupper() else font("serif_italic", 32)
                lw = d.textlength(ln, font=f)
                d.text((min(max(10, x - lw / 2), 950 - lw), yy), ln, font=f, fill=INK)
                yy += 42
        if t > 0.6 + self.dur * 0.45:
            a = prog(t, 0.6 + self.dur * 0.45, 0.4)
            d.text((380, 690), self.p.get("leg2", "Mi 5,1 – „z ciebie wyjdzie…”\n~9 km na południe"),
                   font=font("serif_italic", 34), fill=(120, 30, 30, int(255 * a)))
        if star_pos:
            card.alpha_composite(glow(card.size, star_pos[0], star_pos[1], 40, GOLD, 0.9))
            d.polygon(star_shape(star_pos[0], star_pos[1], 34, 9, n=8), fill=GOLD + (255,))
        oy = slide_in(t, 0, 0.6)
        paste_center(img, with_shadow(card), W / 2, 780 + oy, angle=0.8)
        return img


# --------------------------------------------------------------------------
def manger(w=520, h=360, color=(30, 24, 20, 255)):
    """Sylwetka żłobu z sianem (symbol, bez postaci)."""
    img = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.polygon([(40, 120), (w - 40, 120), (w - 90, 260), (90, 260)], fill=color)
    d.line([(90, 250), (30, h - 10)], fill=color, width=22)
    d.line([(w - 90, 250), (w - 30, h - 10)], fill=color, width=22)
    d.line([(150, 250), (230, h - 10)], fill=color, width=18)
    d.line([(w - 150, 250), (w - 230, h - 10)], fill=color, width=18)
    rs = random.Random(3)
    for _ in range(90):
        x = rs.randint(60, w - 60)
        d.line([(x, 125), (x + rs.randint(-40, 40), 70 + rs.randint(-30, 30))], fill=(200, 160, 70, 255), width=4)
    return img


class Verdict:
    """Werdykt: pieczęć + żłób pod gwiazdą (symbolicznie, bez twarzy)."""

    def __init__(self, p, dur, seed):
        self.p, self.dur, self.seed = p, dur, seed
        self.manger = manger()
        self.stamp = stamp(p.get("stamp", "SPRAWA OTWARTA"), 84, seed=seed)
        cw, ch = 940, 1180
        night = Image.new("RGBA", (cw, ch), NAVY + (255,))
        d = ImageDraw.Draw(night)
        rs = random.Random(seed)
        for _ in range(220):
            x, y, r = rs.randint(0, cw), rs.randint(0, ch - 300), rs.choice([1, 1, 2])
            d.ellipse([x - r, y - r, x + r, y + r], fill=(220, 225, 255, 255))
        d.rectangle([0, ch - 260, cw, ch], fill=(40, 30, 24, 255))
        d.rectangle([0, 0, cw - 1, ch - 1], outline=(200, 190, 160, 255), width=10)
        self.night = night

    def frame(self, t):
        img = base_frame(t, self.dur, self.seed)
        card = self.night.copy()
        a = ease_out(prog(t, 0.4, 1.4))
        cx, cy = 470, 280
        card.alpha_composite(glow(card.size, cx, cy, 160 * a, GOLD, 0.8))
        d = ImageDraw.Draw(card)
        d.polygon(star_shape(cx, cy, 90 * a + 1, 18 * a + 1, n=8), fill=GOLD + (255,))
        # promień do żłobu
        ray = Image.new("RGBA", card.size, (0, 0, 0, 0))
        rd = ImageDraw.Draw(ray)
        rd.polygon([(cx - 20, cy), (cx + 20, cy), (cx + 190, 930), (cx - 190, 930)],
                   fill=GOLD + (int(70 * a),))
        card.alpha_composite(ray.filter(ImageFilter.GaussianBlur(18)))
        card.alpha_composite(self.manger, (int(cx - 260), 760))
        txt = self.p.get("line", "")
        if txt:
            f = font("serif_italic", 46)
            y = 520
            for ln in wrap(d, txt, f, 760):
                lw = d.textlength(ln, font=f)
                d.text((cx - lw / 2, y), ln, font=f, fill=(255, 240, 210, int(255 * prog(t, 1.5, 0.8))))
                y += 58
        oy = slide_in(t, 0, 0.6)
        paste_center(img, with_shadow(card), W / 2, 760 + oy)
        st = self.dur * 0.35
        if t > st:
            s = 1.8 - 0.8 * ease_out(prog(t, st, 0.25))
            paste_center(img, self.stamp, W / 2, 1260, alpha=prog(t, st, 0.1), scale=s)
        return img


# --------------------------------------------------------------------------
class Sources:
    """Karta źródeł (końcowa plansza)."""

    def __init__(self, p, dur, seed):
        self.p, self.dur, self.seed = p, dur, seed
        cw = 960
        f = font("sans", 30)
        d = ImageDraw.Draw(Image.new("L", (1, 1)))
        lines = []
        for s in p["items"]:
            ls = wrap(d, "• " + s, f, cw - 90)
            lines += [ls[0]] + ["   " + x for x in ls[1:]]
        ch = 160 + len(lines) * 40 + 60
        card = paper_card(cw, ch, seed=seed, torn=False, color=p.get("paper", PAPER))
        dd = ImageDraw.Draw(card)
        dd.text((45, 40), p.get("head", "ŹRÓDŁA"), font=font("mono_bold", 44), fill=(120, 30, 30))
        y = 120
        for ln in lines:
            dd.text((45, y), ln, font=f, fill=INK)
            y += 40
        self.card = with_shadow(card)

    def frame(self, t):
        img = base_frame(t, self.dur, self.seed)
        oy = slide_in(t, 0, 0.6)
        paste_center(img, self.card, W / 2, 760 + oy)
        return img


KINDS = {"title": Title, "card": Card, "timeline": Timeline, "starchart": StarChart,
         "map": RouteMap, "verdict": Verdict, "sources": Sources}
