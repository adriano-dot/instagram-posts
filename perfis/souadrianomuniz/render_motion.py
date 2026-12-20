#!/usr/bin/env python3
"""Carrossel animado do Adriano Muniz (identidade do perfil: preto, branco, vinho #A6192E, Playfair + Oswald).

Uso (na raiz do repositório):
    python3 perfis/souadrianomuniz/render_motion.py <pasta-do-post>

Gera na pasta: 01.png… (estado final de cada slide), 01.mp4… (cada slide animado, ~4,5 s, para carrossel com vídeo)
e reel.mp4 (todos em sequência). Monograma "AM" no lugar de logo. Nenhuma imagem gerada por IA: só fotos reais do
Adriano e elementos desenhados (balões de conversa, cards, gráficos sem números, calendário).
O conteúdo fica em SLIDES abaixo (post de 19/12/2026: 5 funcionalidades do Muse).
"""
import math
import re
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageOps

HERE = Path(__file__).resolve().parent
FD = HERE / "fonts"
FOT = HERE / "assets" / "fotos"
W, H = 1080, 1350
M = 92
BLACK, WHITE, WINE = (10, 10, 10), (255, 255, 255), (166, 25, 46)
WINE_D, GREY, GREY2, CARD = (110, 14, 30), (156, 163, 175), (209, 213, 219), (24, 25, 28)
FPS, DUR = 30, 4.6


def serif(size, w=500, italic=False):
    f = ImageFont.truetype(str(FD / ("PlayfairDisplay-Italic.ttf" if italic else "PlayfairDisplay.ttf")), size)
    try:
        f.set_variation_by_axes([w])
    except Exception:
        pass
    return f


def osw(size, w=500):
    f = ImageFont.truetype(str(FD / "Oswald.ttf"), size)
    try:
        f.set_variation_by_axes([w])
    except Exception:
        pass
    return f


def tw(d, s, f):
    return d.textlength(s, font=f)


def layer():
    return Image.new("RGBA", (W, H), (0, 0, 0, 0))


# ---------- texto rico: **negrito** (branco semibold) e [[bloco vinho]] ----------
def tokens(text):
    out = []
    for part in re.split(r"(\*\*[^*]+\*\*|\[\[[^\]]+\]\]|\{\{[^}]+\}\})", text):
        if not part:
            continue
        st = "n"
        if part.startswith("**"):
            st, part = "b", part[2:-2]
        elif part.startswith("[["):
            st, part = "k", part[2:-2]
        elif part.startswith("{{"):
            st, part = "r", part[2:-2]
        for i, wd in enumerate(part.split(" ")):
            if wd == "":
                continue
            out.append((wd, st))
    return out


def rich(d, text, x, y, size, maxw, col=GREY2, bold=WHITE, lead=1.42, align="left", w_n=420, w_b=650, kcol=WHITE, rcol=WINE):
    fn, fb = serif(size, w_n), serif(size, w_b)
    toks = tokens(text)
    lines, cur, cw = [], [], 0
    sp = tw(d, " ", fn)
    prev = None
    for wd, st in toks:
        f = fn if st == "n" else fb
        ww = tw(d, wd, f)
        gap = sp + (12 if prev is not None and (prev == "k") != (st == "k") else 0)
        if cur and cw + gap + ww > maxw:
            lines.append((cur, cw))
            cur, cw = [], 0
        g = gap if cur else 0
        cw += g + ww
        cur.append((wd, st, ww, g))
        prev = st
    if cur:
        lines.append((cur, cw))
    for ln, lw in lines:
        cx = x + (maxw - lw) / 2 if align == "center" else x
        # blocos vinho atrás das palavras [[...]]
        pos, xx = [], cx
        for wd, st, ww, g in ln:
            xx += g
            pos.append(xx)
            xx += ww
        i = 0
        while i < len(ln):
            if ln[i][1] == "k":
                j = i
                while j + 1 < len(ln) and ln[j + 1][1] == "k":
                    j += 1
                d.rounded_rectangle([pos[i] - 8, y + size * 0.12, pos[j] + ln[j][2] + 8, y + size * 1.28], 6, fill=WINE)
                i = j + 1
            else:
                i += 1
        for (wd, st, ww, g), px in zip(ln, pos):
            d.text((px, y), wd, font=fn if st == "n" else fb,
                   fill={"n": col, "b": bold, "k": kcol, "r": rcol}[st])
        y += int(size * lead)
    return y


# ---------- peças comuns ----------
def monogram(d, x, y, s=78, inverse=False):
    bg, fg = (WHITE, WINE) if inverse else (WINE, WHITE)
    d.rounded_rectangle([x, y, x + s, y + s], 14, fill=bg)
    f = serif(int(s * 0.5), 700, italic=True)
    t = "AM"
    d.text((x + (s - tw(d, t, f)) / 2, y + s * 0.18), t, font=f, fill=fg)


def chrome(d, idx, total, inverse=False):
    monogram(d, M, 64, inverse=inverse)
    lc = (255, 255, 255, 90) if inverse else (255, 255, 255, 60)
    d.line([(M + 100, 103), (W - M, 103)], fill=lc, width=2)
    f = osw(24, 500)
    c = f"{idx:02d} / {total:02d}"
    d.text((W - M - tw(d, c, f), 64), c, font=f, fill=(255, 255, 255, 200) if inverse else GREY)
    f2 = osw(22, 400)
    h = "@SOUADRIANOMUNIZ"
    d.text((M + 100, 66), h, font=f2, fill=(255, 255, 255, 200) if inverse else GREY)


def cta(d, text, inverse=False):
    y = 1218
    col = WHITE if inverse else WINE
    d.line([(M, y), (W - M, y)], fill=(255, 255, 255, 110) if inverse else (255, 255, 255, 50), width=2)
    d.line([(M, y), (M + 120, y)], fill=WHITE if inverse else WINE, width=5)
    f = osw(34, 500)
    lines = text.upper().split("\n")
    ty = y + 30 if len(lines) > 1 else y + 48
    for ln in lines:
        d.text((M, ty), ln, font=f, fill=WHITE)
        ty += 46
    r = 38
    cx, cy = W - M - r, y + 70
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=WHITE if inverse else WINE)
    ac = WINE if inverse else WHITE
    d.line([(cx - 16, cy), (cx + 14, cy)], fill=ac, width=5)
    d.polygon([(cx + 18, cy), (cx + 4, cy - 13), (cx + 4, cy + 13)], fill=ac)


def number(d, n, y, inverse=False):
    f = serif(120, 600, italic=True)
    d.text((M - 6, y - 30), n, font=f, fill=WHITE if inverse else (229, 72, 94))
    d.line([(M, y + 118), (M + 70, y + 118)], fill=WHITE if inverse else WINE, width=4)
    return y + 150


def title(d, text, y, size=72, col=WHITE, align="left"):
    f = serif(size, 640)
    for ln in text.split("\n"):
        x = (W - tw(d, ln, f)) / 2 if align == "center" else M
        d.text((x, y), ln, font=f, fill=col)
        y += int(size * 1.12)
    return y


def photo(path, bw, bh, focus=0.3, fx=0.5, zoom=1.0, crop_top=0):
    im = ImageOps.exif_transpose(Image.open(path)).convert("RGB")
    if crop_top:
        im = im.crop((0, crop_top, im.width, im.height))
    sc = max(bw / im.width, bh / im.height) * zoom
    im = im.resize((int(im.width * sc) + 1, int(im.height * sc) + 1), Image.LANCZOS)
    l, t = int((im.width - bw) * fx), int((im.height - bh) * focus)
    return im.crop((l, t, l + bw, t + bh))


def rounded_paste(base, im, x, y, r=24):
    mask = Image.new("L", im.size, 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, im.width, im.height], r, fill=255)
    base.paste(im, (x, y), mask)


def blurbar(d, x, y, w, h=14, col=(70, 74, 82)):
    d.rounded_rectangle([x, y, x + w, y + h], h // 2, fill=col)


def check(d, cx, cy, r=22, bg=WINE, fg=WHITE):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=bg)
    d.line([(cx - r * 0.45, cy), (cx - r * 0.1, cy + r * 0.38), (cx + r * 0.5, cy - r * 0.35)], fill=fg, width=max(3, r // 5))


# ---------- elementos animados ----------
class El:
    """Elemento: img (camada RGBA do tamanho do slide), t0 (início), anim ('up'|'fade'|'pop'|'left'), ou draw(p) dinâmico."""

    def __init__(self, img=None, t0=0.0, anim="up", dur=0.55, dyn=None):
        self.img, self.t0, self.anim, self.dur, self.dyn = img, t0, anim, dur, dyn
        if img is not None:
            bb = img.getbbox() or (0, 0, 1, 1)
            self.bb = bb
            self.patch = img.crop(bb)


def ease(p):
    p = max(0.0, min(1.0, p))
    return 1 - (1 - p) ** 3


def compose(bg, els, t):
    fr = bg.copy()
    for e in els:
        p = ease((t - e.t0) / e.dur)
        if p <= 0:
            continue
        if e.dyn is not None:
            fr.alpha_composite(e.dyn(p))
            continue
        patch, (x0, y0, x1, y1) = e.patch, e.bb
        if e.anim == "pop":
            s = 0.85 + 0.15 * p
            pw, ph = max(1, int(patch.width * s)), max(1, int(patch.height * s))
            pt = patch.resize((pw, ph), Image.BILINEAR)
            x, y = x0 + (patch.width - pw) // 2, y0 + (patch.height - ph) // 2
        else:
            pt = patch
            dx = int((1 - p) * -40) if e.anim == "left" else 0
            dy = int((1 - p) * 36) if e.anim == "up" else 0
            x, y = x0 + dx, y0 + dy
        if p < 1:
            a = pt.split()[3].point(lambda v: int(v * p))
            pt = pt.copy()
            pt.putalpha(a)
        fr.alpha_composite(pt, (max(0, x), max(0, y)))
    return fr


# ---------- slides ----------
def S_text(lines_fn, t0):
    L = layer()
    lines_fn(ImageDraw.Draw(L))
    return El(L, t0)


def base_bg(color=BLACK):
    return Image.new("RGBA", (W, H), color + (255,))


def slide_cover(idx, total):
    bg = base_bg()
    ph = photo(FOT / "1U-4lkRje02FlIYZ6luvgOb8Nt__0RW0v.jpg", W, 640, focus=0.0, fx=0.5, zoom=1.0, crop_top=24)
    ph = ImageOps.grayscale(ph).convert("RGB")
    ph = Image.blend(ph, Image.new("RGB", ph.size, (0, 0, 0)), 0.35)
    tint = Image.new("RGB", ph.size, WINE)
    ph = Image.blend(ph, tint, 0.12)
    grad = Image.linear_gradient("L").resize((W, 640))
    mask = grad.point(lambda v: min(255, v * 6, 255 - max(0, (v - 110)) * 255 // 145))
    bg.paste(ph, (0, 120), mask)
    els = []
    L = layer(); d = ImageDraw.Draw(L); chrome(d, idx, total); els.append(El(L, 0.0, "fade"))
    L = layer(); d = ImageDraw.Draw(L)
    title(d, "A gente escolheu\no nosso.", 520, 84)
    els.append(El(L, 0.25))
    L = layer(); d = ImageDraw.Draw(L)
    rich(d, "O **Muse** é o agente de IA da Meta que executa tarefas por você, conecta com seus apps e segue trabalhando mesmo com o app fechado.", M, 735, 33, W - 2 * M)
    els.append(El(L, 0.6))
    L = layer(); d = ImageDraw.Draw(L)
    y = rich(d, "Nesses primeiros dias de teste, separei [[5 funcionalidades que já automatizamos]] [[aqui dentro da V4]] pra te mostrar hoje.", M, 920, 33, W - 2 * M)
    rich(d, "**(Salva o post, porque a 05 é a minha favorita.)**", M, y + 12, 31, W - 2 * M)
    els.append(El(L, 0.95))
    L = layer(); cta(ImageDraw.Draw(L), "E a primeira começa\nantes das 7h da manhã"); els.append(El(L, 1.4, "left"))
    return bg, els


def chat_bubble(d, x, y, w, h, incoming=True):
    col = (32, 34, 38) if incoming else WINE_D
    d.rounded_rectangle([x, y, x + w, y + h], 26, fill=col)


def slide_01(idx, total):
    bg = base_bg()
    els = []
    L = layer(); d = ImageDraw.Draw(L); chrome(d, idx, total); els.append(El(L, 0, "fade"))
    L = layer(); d = ImageDraw.Draw(L); y = number(d, "01", 170); title(d, "V4 news", y + 30, 76); els.append(El(L, 0.2))
    L = layer(); d = ImageDraw.Draw(L)
    y = rich(d, "Toda manhã, ele roda o Instagram e o TikTok do nicho dos nossos clientes **atrás do que mais bombou nas últimas 24h.**", M, 500, 34, W - 2 * M)
    y = rich(d, "E manda a lista no WhatsApp do time de **conteúdo antes da gente abrir o notebook.**", M, y + 20, 34, W - 2 * M)
    els.append(El(L, 0.5))
    L = layer(); d = ImageDraw.Draw(L)
    rich(d, "[[Pauta quente chegando antes]] [[da concorrência perceber.]]", M, 860, 34, W - 2 * M, w_n=600)
    els.append(El(L, 0.85))
    # balão recebido
    L = layer(); d = ImageDraw.Draw(L)
    ax, ay = M + 42, 1010
    d.ellipse([ax - 40, ay - 40, ax + 40, ay + 40], fill=(32, 34, 38), outline=WINE, width=3)
    f = serif(40, 700, True); d.text((ax - tw(d, "M", f) / 2, ay - 30), "M", font=f, fill=WHITE)
    chat_bubble(d, M + 100, 960, 560, 132)
    d.text((M + 130, 978), "Nova notícia pra pauta!", font=serif(30, 700), fill=WHITE)
    d.text((M + 130, 1018), "Saiu agora:", font=serif(24, 400), fill=GREY2)
    blurbar(d, M + 130, 1058, 300, 12); blurbar(d, M + 450, 1058, 120, 12)
    d.text((M + 595, 1062), "09:14", font=osw(20, 400), fill=GREY)
    els.append(El(L, 1.25, "pop"))
    # balão enviado
    L = layer(); d = ImageDraw.Draw(L)
    chat_bubble(d, 330, 1112, 540, 86, incoming=False)
    d.text((356, 1124), "Muito obrigado, Muse!", font=serif(28, 700), fill=WHITE)
    d.text((356, 1160), "Vou usar agora na pauta do dia.", font=serif(22, 400), fill=(240, 220, 224))
    monogram(d, 890, 1116, 76)
    els.append(El(L, 1.8, "pop"))
    L = layer(); cta(ImageDraw.Draw(L), "E a próxima a gente usa pra\nespiar essa concorrência"); els.append(El(L, 2.3, "left"))
    return bg, els


def slide_02(idx, total):
    bg = base_bg()
    els = []
    L = layer(); d = ImageDraw.Draw(L); chrome(d, idx, total); els.append(El(L, 0, "fade"))
    L = layer(); d = ImageDraw.Draw(L); y = number(d, "02", 170); title(d, "Resumo do perfil", y + 30, 76); els.append(El(L, 0.2))
    L = layer(); d = ImageDraw.Draw(L)
    rich(d, "Toda segunda, ele olha os números do nosso Instagram e manda:", M, 500, 34, W - 2 * M)
    els.append(El(L, 0.45))
    items = ["Os posts que mais performaram", "O horário com mais alcance", "O que caiu em relação à semana passada"]
    for i, it in enumerate(items):
        L = layer(); d = ImageDraw.Draw(L)
        y0 = 610 + i * 92
        d.rounded_rectangle([M, y0, W - M, y0 + 74], 16, fill=CARD, outline=(44, 46, 52), width=2)
        check(d, M + 44, y0 + 37, 20)
        d.text((M + 84, y0 + 16), it, font=serif(30, 450), fill=WHITE)
        els.append(El(L, 0.75 + i * 0.3, "left"))
    L = layer(); d = ImageDraw.Draw(L)
    rich(d, "E daí surge o [[plano de ação da semana.]]", M, 900, 36, W - 2 * M)
    els.append(El(L, 1.75))
    # painel (sem números reais)
    L = layer(); d = ImageDraw.Draw(L)
    px, py, pw, phh = M, 985, W - 2 * M, 205
    d.rounded_rectangle([px, py, px + pw, py + phh], 22, fill=(18, 19, 22), outline=(48, 50, 56), width=2)
    monogram(d, px + 22, py + 18, 44)
    d.text((px + 80, py + 26), "@souadrianomuniz  ·  Instagram  ·  últimos 30 dias", font=osw(20, 400), fill=GREY)
    for k in range(4):
        tx = px + 22 + k * ((pw - 44) // 4)
        d.rounded_rectangle([tx, py + 78, tx + (pw - 44) // 4 - 14, py + 128], 10, fill=(30, 31, 36))
        blurbar(d, tx + 12, py + 90, 70, 9, (90, 94, 102)); blurbar(d, tx + 12, py + 108, 110, 10, (120, 124, 132))
    els.append(El(L, 2.1, "up"))

    def chart(p):
        C = layer(); dd = ImageDraw.Draw(C)
        x0, y0, x1, y1 = M + 22, 1140, W - M - 22, 1180
        pts = []
        n = 40
        for i in range(n + 1):
            u = i / n
            if u > p:
                break
            yy = y1 - (u * 0.75 + 0.12 * math.sin(u * 9)) * (y1 - y0)
            pts.append((x0 + u * (x1 - x0), yy))
        if len(pts) > 1:
            dd.line(pts, fill=(229, 72, 94), width=4)
            dd.ellipse([pts[-1][0] - 6, pts[-1][1] - 6, pts[-1][0] + 6, pts[-1][1] + 6], fill=WHITE)
        return C
    els.append(El(t0=2.5, dur=1.2, dyn=chart))
    L = layer(); cta(ImageDraw.Draw(L), "E tem uma que acabou com\na caixa de entrada lotada"); els.append(El(L, 2.9, "left"))
    return bg, els


def slide_03(idx, total):
    bg = base_bg(WINE)
    g = Image.linear_gradient("L").resize((W, H)).point(lambda v: int(v * 0.55))
    bg.paste(Image.new("RGBA", (W, H), (60, 4, 14, 255)), (0, 0), g)
    els = []
    L = layer(); d = ImageDraw.Draw(L); chrome(d, idx, total, inverse=True); els.append(El(L, 0, "fade"))
    L = layer(); d = ImageDraw.Draw(L); y = number(d, "03", 170, inverse=True); title(d, "Caixa de entrada em dia", y + 30, 70); els.append(El(L, 0.2))
    L = layer(); d = ImageDraw.Draw(L)
    y = rich(d, "Ele lê os e-mails que chegam, separa o que é urgente e resume o resto em poucas linhas.", M, 500, 34, W - 2 * M, col=(250, 228, 232))
    y = rich(d, "Quando precisa responder, **já deixa o rascunho pronto.**", M, y + 18, 34, W - 2 * M, col=(250, 228, 232))
    rich(d, "**Mas nada sai sem aprovação prévia.**", M, y + 18, 36, W - 2 * M, col=WHITE)
    els.append(El(L, 0.5))
    rows = [("URGENTE", WINE, WHITE), ("RESUMO", (230, 226, 220), (60, 60, 60)), ("RASCUNHO PRONTO", (30, 31, 36), WHITE),
            ("AGUARDANDO APROVAÇÃO", (245, 214, 140), (70, 50, 0))]
    L = layer(); d = ImageDraw.Draw(L)
    d.rounded_rectangle([M, 860, W - M, 1185], 24, fill=(245, 243, 239))
    d.text((M + 30, 880), "Caixa de entrada", font=serif(30, 700), fill=(27, 31, 36))
    els.append(El(L, 1.0, "up"))
    for i, (lab, c1, c2) in enumerate(rows):
        L = layer(); d = ImageDraw.Draw(L)
        y0 = 940 + i * 60
        f = osw(20, 600)
        lw = tw(d, lab, f) + 28
        d.rounded_rectangle([M + 30, y0, M + 30 + lw, y0 + 38], 19, fill=c1)
        d.text((M + 44, y0 + 5), lab, font=f, fill=c2)
        blurbar(d, M + 60 + lw, y0 + 12, 330 - (i % 2) * 70, 14, (200, 196, 190))
        blurbar(d, W - M - 120, y0 + 12, 80, 14, (215, 211, 205))
        els.append(El(L, 1.4 + i * 0.3, "left"))
    L = layer(); cta(ImageDraw.Draw(L), "E a próxima cuida\nda agenda inteira", inverse=True); els.append(El(L, 2.8, "left"))
    return bg, els


def slide_04(idx, total):
    bg = base_bg()
    els = []
    L = layer(); d = ImageDraw.Draw(L); chrome(d, idx, total); els.append(El(L, 0, "fade"))
    L = layer(); d = ImageDraw.Draw(L); y = number(d, "04", 170); title(d, "Agenda no automático", y + 30, 72); els.append(El(L, 0.2))
    L = layer(); d = ImageDraw.Draw(L)
    y = rich(d, "Alguém pediu uma reunião? **O Muse acha um horário livre na agenda** de todo mundo, manda o convite e ainda lembra a gente antes de começar.", M, 500, 34, W - 2 * M)
    rich(d, "[[Chega de 12 mensagens só pra marcar uma call.]]", M, y + 22, 32, W - 2 * M, w_n=600)
    els.append(El(L, 0.5))
    # calendário
    L = layer(); d = ImageDraw.Draw(L)
    cx0, cy0, cx1, cy1 = M, 830, W - M, 1185
    d.rounded_rectangle([cx0, cy0, cx1, cy1], 22, fill=CARD, outline=(44, 46, 52), width=2)
    days = ["SEG", "TER", "QUA", "QUI", "SEX"]
    colw = (cx1 - cx0 - 110) / 5
    for i, dd_ in enumerate(days):
        d.text((cx0 + 100 + i * colw + colw / 2 - 18, cy0 + 22), dd_, font=osw(22, 500), fill=GREY)
    for j, hh in enumerate(["09:00", "10:00", "11:00", "14:00", "15:00"]):
        yy = cy0 + 70 + j * 56
        d.text((cx0 + 22, yy + 6), hh, font=osw(20, 400), fill=GREY)
        d.line([(cx0 + 100, yy), (cx1 - 10, yy)], fill=(40, 42, 48), width=1)
    busy = [(0, 0), (1, 1), (2, 0), (2, 3), (3, 2), (4, 1), (0, 3), (4, 4), (1, 4)]
    for (i, j) in busy:
        x = cx0 + 100 + i * colw + 6
        yy = cy0 + 74 + j * 56
        d.rounded_rectangle([x, yy, x + colw - 12, yy + 46], 8, fill=(46, 48, 54))
    els.append(El(L, 1.0, "up"))
    L = layer(); d = ImageDraw.Draw(L)
    i, j = 3, 3
    x = cx0 + 100 + i * colw + 6; yy = cy0 + 74 + j * 56
    d.rounded_rectangle([x - 4, yy - 4, x + colw - 8, yy + 50], 10, fill=WINE)
    check(d, x + 22, yy + 23, 13, WHITE, WINE)
    d.text((x + 42, yy + 9), "Reunião", font=osw(22, 600), fill=WHITE)
    els.append(El(L, 1.7, "pop"))
    L = layer(); d = ImageDraw.Draw(L)
    bx, by = W - M - 330, 760
    d.rounded_rectangle([bx, by, bx + 330, by + 56], 28, fill=WHITE)
    d.text((bx + 24, by + 12), "Lembrete: começa em 10 min", font=serif(22, 600), fill=(27, 31, 36))
    els.append(El(L, 2.2, "pop"))
    L = layer(); cta(ImageDraw.Draw(L), "E a minha favorita foi o\npróprio Muse que construiu"); els.append(El(L, 2.7, "left"))
    return bg, els


def slide_05(idx, total):
    bg = base_bg()
    els = []
    L = layer(); d = ImageDraw.Draw(L); chrome(d, idx, total); els.append(El(L, 0, "fade"))
    L = layer(); d = ImageDraw.Draw(L); y = number(d, "05", 170); title(d, "Spaces", y + 30, 76); els.append(El(L, 0.2))
    L = layer(); d = ImageDraw.Draw(L)
    y = rich(d, "Essa veio junto com o lançamento no Brasil e se chama **Spaces.**", M, 500, 34, W - 2 * M)
    y = rich(d, "**Você descreve uma ferramenta** que tá faltando na sua rotina e o [[Muse constrói ela dentro do app.]]", M, y + 18, 34, W - 2 * M)
    rich(d, "A gente pediu um painel pra organizar as pautas da semana. **Ele montou.**", M, y + 18, 34, W - 2 * M)
    els.append(El(L, 0.5))
    cards = [("Painel de pautas", "doc"), ("Roteiro de vídeo", "play"), ("Relatório da semana", "bars")]
    for i, (lab, ic) in enumerate(cards):
        L = layer(); d = ImageDraw.Draw(L)
        y0 = 875 + i * 105
        d.rounded_rectangle([M, y0, W - M, y0 + 88], 18, fill=CARD, outline=(44, 46, 52), width=2)
        ix, iy = M + 26, y0 + 20
        d.rounded_rectangle([ix, iy, ix + 48, iy + 48], 10, outline=(229, 72, 94), width=3)
        if ic == "doc":
            for k in range(3):
                d.line([(ix + 12, iy + 14 + k * 10), (ix + 36, iy + 14 + k * 10)], fill=(229, 72, 94), width=3)
        elif ic == "play":
            d.polygon([(ix + 18, iy + 12), (ix + 18, iy + 36), (ix + 36, iy + 24)], fill=(229, 72, 94))
        else:
            for k, hgt in enumerate([12, 20, 28]):
                d.rectangle([ix + 11 + k * 10, iy + 38 - hgt, ix + 17 + k * 10, iy + 38], fill=(229, 72, 94))
        d.text((M + 100, y0 + 14), lab, font=serif(28, 600), fill=WHITE)
        d.text((M + 100, y0 + 50), "Criando…", font=osw(20, 400), fill=GREY)
        d.rounded_rectangle([M + 400, y0 + 38, W - M - 30, y0 + 50], 6, fill=(44, 46, 52))
        els.append(El(L, 1.1 + i * 0.3, "left"))

        def bar(p, y0=y0, i=i):
            C = layer(); dd = ImageDraw.Draw(C)
            full = (W - M - 30) - (M + 400)
            frac = min(1.0, p) * (1.0 if i == 0 else (0.72 if i == 1 else 0.45))
            dd.rounded_rectangle([M + 400, y0 + 38, M + 400 + max(12, full * frac), y0 + 50], 6, fill=WINE if i else (229, 72, 94))
            return C
        els.append(El(t0=1.5 + i * 0.3, dur=1.6, dyn=bar))
    L = layer(); cta(ImageDraw.Draw(L), "Agora, a pergunta que todo\nmundo faz nos comentários"); els.append(El(L, 3.0, "left"))
    return bg, els


def perm_card(d, x, y, w, h, label, status, kind):
    d.rounded_rectangle([x, y, x + w, y + h], 20, fill=CARD, outline=(44, 46, 52), width=2)
    cx, cy = x + w // 2, y + 70
    col = (229, 72, 94)
    if kind == "mail":
        d.rounded_rectangle([cx - 38, cy - 26, cx + 38, cy + 26], 6, outline=col, width=4)
        d.line([(cx - 36, cy - 22), (cx, cy + 6), (cx + 36, cy - 22)], fill=col, width=4)
    elif kind == "cal":
        d.rounded_rectangle([cx - 36, cy - 30, cx + 36, cy + 30], 8, outline=col, width=4)
        d.line([(cx - 36, cy - 12), (cx + 36, cy - 12)], fill=col, width=4)
        for k in range(3):
            d.rectangle([cx - 22 + k * 18, cy + 2, cx - 12 + k * 18, cy + 12], fill=col)
    else:
        d.rounded_rectangle([cx - 34, cy - 34, cx + 34, cy + 34], 18, outline=col, width=4)
        d.ellipse([cx - 14, cy - 14, cx + 14, cy + 14], outline=col, width=4)
        d.ellipse([cx + 18, cy - 24, cx + 24, cy - 18], fill=col)
    f = serif(28, 650)
    d.text((cx - tw(d, label, f) / 2, y + 120), label, font=f, fill=WHITE)
    fs = osw(20, 500)
    sw = tw(d, status, fs) + 56
    sx, sy = cx - sw / 2, y + 168
    if status == "PERMITIDO":
        d.rounded_rectangle([sx, sy, sx + sw, sy + 40], 20, fill=WINE)
        check(d, sx + 22, sy + 20, 11, WHITE, WINE)
        d.text((sx + 40, sy + 7), status, font=fs, fill=WHITE)
    elif status == "PEDIR APROVAÇÃO":
        d.rounded_rectangle([sx, sy, sx + sw, sy + 40], 20, outline=(229, 72, 94), width=2)
        d.text((sx + 40, sy + 7), status, font=fs, fill=(229, 72, 94))
        d.polygon([(sx + 22, sy + 8), (sx + 32, sy + 13), (sx + 30, sy + 26), (sx + 22, sy + 32), (sx + 14, sy + 26), (sx + 12, sy + 13)], outline=(229, 72, 94))
    else:
        d.rounded_rectangle([sx, sy, sx + sw, sy + 40], 20, fill=(40, 42, 48))
        d.rounded_rectangle([sx + 10, sy + 12, sx + 34, sy + 28], 8, fill=(80, 84, 92))
        d.ellipse([sx + 10, sy + 12, sx + 26, sy + 28], fill=GREY)
        d.text((sx + 42, sy + 7), status, font=fs, fill=GREY)


def slide_dados(idx, total):
    bg = base_bg()
    els = []
    L = layer(); d = ImageDraw.Draw(L); chrome(d, idx, total); els.append(El(L, 0, "fade"))
    L = layer(); d = ImageDraw.Draw(L); title(d, "E os dados?", 200, 84); els.append(El(L, 0.2))
    L = layer(); d = ImageDraw.Draw(L)
    rich(d, "[[A preocupação é real,]] e a gente leva a sério. Por isso, aqui a regra é simples: **o Muse só acessa o que a tarefa precisa.**", M, 330, 34, W - 2 * M)
    els.append(El(L, 0.5))
    L = layer(); d = ImageDraw.Draw(L)
    rich(d, "A própria Meta deixa você escolher **quais apps conectar, quanto acesso dar, desconectar quando quiser** e até tirar suas conversas do treino da IA dela.", M, 520, 34, W - 2 * M)
    els.append(El(L, 0.9))
    cw = (W - 2 * M - 40) // 3
    for i, (lab, st, k) in enumerate([("E-mail", "PERMITIDO", "mail"), ("Agenda", "PEDIR APROVAÇÃO", "cal"), ("Instagram", "SEM ACESSO", "cam")]):
        L = layer(); d = ImageDraw.Draw(L)
        perm_card(d, M + i * (cw + 20), 820, cw, 240, lab, st, k)
        els.append(El(L, 1.4 + i * 0.3, "pop"))
    L = layer(); cta(ImageDraw.Draw(L), "Mas tem um detalhe que quase\nninguém fala sobre IA no marketing"); els.append(El(L, 2.6, "left"))
    return bg, els


def slide_fim(idx, total):
    bg = base_bg()
    els = []
    L = layer(); d = ImageDraw.Draw(L); chrome(d, idx, total); els.append(El(L, 0, "fade"))
    L = layer(); d = ImageDraw.Draw(L)
    f = serif(70, 640)
    d.text((M, 190), "No fim, a IA só", font=f, fill=WHITE)
    d.text((M, 270), "acelera o", font=f, fill=WHITE)
    fi = serif(78, 650, True)
    d.text((M, 352), "processo que você", font=fi, fill=(229, 72, 94))
    d.text((M, 440), "já tem.", font=fi, fill=(229, 72, 94))
    els.append(El(L, 0.2))
    # fluxo desenhado: processo bom x ruim
    rows = [("Processo que funciona", "IA", "Tempo pra pensar no que importa", True), ("Processo ruim", "IA", "Você só erra mais rápido", False)]
    for i, (a, b, c, good) in enumerate(rows):
        L = layer(); d = ImageDraw.Draw(L)
        y0 = 600 + i * 190
        bw1, bw2 = 300, 110
        d.rounded_rectangle([M, y0, M + bw1, y0 + 120], 18, fill=CARD, outline=(44, 46, 52), width=2)
        rich(d, a, M + 22, y0 + 22, 28, bw1 - 44, col=WHITE, lead=1.25, w_n=600)
        ax = M + bw1 + 20
        d.line([(ax, y0 + 60), (ax + 50, y0 + 60)], fill=(229, 72, 94), width=4)
        d.polygon([(ax + 60, y0 + 60), (ax + 46, y0 + 50), (ax + 46, y0 + 70)], fill=(229, 72, 94))
        bx = ax + 72
        d.ellipse([bx, y0 + 5, bx + bw2, y0 + 115], fill=WINE)
        fb = osw(38, 600); d.text((bx + (bw2 - tw(d, b, fb)) / 2, y0 + 33), b, font=fb, fill=WHITE)
        cx = bx + bw2 + 20
        d.line([(cx, y0 + 60), (cx + 50, y0 + 60)], fill=(229, 72, 94), width=4)
        d.polygon([(cx + 60, y0 + 60), (cx + 46, y0 + 50), (cx + 46, y0 + 70)], fill=(229, 72, 94))
        rx = cx + 72
        d.rounded_rectangle([rx, y0, W - M, y0 + 120], 18, fill=WHITE if good else (40, 42, 48))
        rich(d, c, rx + 22, y0 + 22, 27, W - M - rx - 44, col=(27, 31, 36) if good else GREY2, lead=1.25, w_n=600)
        els.append(El(L, 0.8 + i * 0.6, "left"))
    L = layer(); d = ImageDraw.Draw(L)
    rich(d, "[[Marketing só é marketing quando vende.]]", M, 1010, 40, W - 2 * M, w_n=650)
    els.append(El(L, 2.1, "pop"))
    L = layer(); cta(ImageDraw.Draw(L), "Então, o seu processo\ntá pronto pra isso?"); els.append(El(L, 2.6, "left"))
    return bg, els


def slide_presente(idx, total):
    bg = base_bg()
    els = []
    L = layer(); d = ImageDraw.Draw(L); chrome(d, idx, total); els.append(El(L, 0, "fade"))
    L = layer(); d = ImageDraw.Draw(L)
    rich(d, "**Presente** pra quem chegou até aqui", M, 190, 30, W - 2 * M)
    rich(d, "[[Comente “MUSE”]] aqui embaixo que eu te mando no direct o código de uso da V4.", M, 250, 44, W - 2 * M, col=WHITE, lead=1.35, w_n=500)
    els.append(El(L, 0.25))
    L = layer()
    ph = photo(FOT / "1YtKmFpCueIqMRV-JyGsL2h0w4nDIfaQi.jpg", W - 2 * M, 500, focus=0.22, fx=0.55, zoom=1.0)
    ph = Image.blend(ph, Image.new("RGB", ph.size, (0, 0, 0)), 0.12)
    rounded_paste(L, ph.convert("RGBA"), M, 520, 26)
    els.append(El(L, 0.7, "up"))
    L = layer(); d = ImageDraw.Draw(L)
    rich(d, "Com ele, você ganha **1 bilhão de** [[tokens grátis]] pra colocar o Muse pra trabalhar no seu negócio.", M, 1060, 36, W - 2 * M)
    els.append(El(L, 1.3))
    return bg, els


SLIDES = [slide_cover, slide_01, slide_02, slide_03, slide_04, slide_05, slide_dados, slide_fim, slide_presente]


def main(out):
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    n = len(SLIDES)
    clips = []
    for i, fn in enumerate(SLIDES, 1):
        bg, els = fn(i, n)
        last = compose(bg, els, 99).convert("RGB")
        last.save(out / f"{i:02d}.png")
        mp4 = out / f"{i:02d}.mp4"
        p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                              "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18",
                              "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(mp4)], stdin=subprocess.PIPE)
        frames = int(DUR * FPS)
        for k in range(frames):
            p.stdin.write(compose(bg, els, k / FPS).convert("RGB").tobytes())
        p.stdin.close()
        p.wait()
        clips.append(mp4)
        print(out / f"{i:02d}.png", mp4)
    lst = out / "clips.txt"
    lst.write_text("".join(f"file '{c.name}'\n" for c in clips))
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(lst), "-c", "copy",
                    str(out / "reel.mp4")], check=True)
    lst.unlink()
    print(out / "reel.mp4")


if __name__ == "__main__":
    main(sys.argv[1])
