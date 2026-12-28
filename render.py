#!/usr/bin/env python3
"""Renderiza um carrossel 1080x1350 na identidade visual da Sales Elevator.

Uso: python3 render.py posts/AAAA-MM-DD_tema/slides.json

Identidade (extraida do @saleselevatoroficial e do site saleselevator.com.br):
- Logo no topo de TODOS os slides: chevrons laranja + "SALES / ELEVATOR" + "ACELERADORA COMERCIAL"
- Laranja #F96500 (sombra #C25200), preto #0D0D0D, cinza texto #33373D, fundo claro #F7F9FC
- Tipografia Montserrat pesada, texto centralizado
- Destaque em laranja: [palavra] dentro da linha
- Tarja laranja com texto branco em italico maiusculo: linha comecando com "!"

Formato do JSON:
{
  "slides": [
    {"bg": "light|dark|orange",
     "style": "condensed (opcional: título em fonte condensada caixa alta, como nas capas com foto do perfil)",
     "photo": "foto.jpg (opcional: foto de fundo com gradiente escuro; caminho relativo à pasta do post)",
     "kicker": "selo pequeno acima do titulo (opcional)",
     "title": ["Linha com [destaque]", "!LINHA EM TARJA"],
     "body": "paragrafo (opcional; [destaque] tambem funciona)",
     "items": ["item 1", "item 2"]   (opcional, lista numerada)
    }
  ]
}
Os PNGs saem na mesma pasta do JSON: 01.png, 02.png ...
"""
import json
import re
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

W, H = 1080, 1350
M = 90
ORANGE, ORANGE_D = (249, 101, 0), (194, 82, 0)
BLACK, INK, LIGHT, WHITE = (13, 13, 13), (51, 55, 61), (247, 249, 252), (255, 255, 255)
FDIR = "/usr/share/fonts/truetype/google-fonts/ofl/montserrat/"
ANTON = "/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf"


def mfont(size, weight="ExtraBold", italic=False):
    f = ImageFont.truetype(FDIR + ("Montserrat-Italic[wght].ttf" if italic else "Montserrat[wght].ttf"), size)
    f.set_variation_by_name((weight + " Italic") if italic else weight)
    return f


def segments(text):
    """'a [b] c' -> [('a ', False), ('b', True), (' c', False)]"""
    out = []
    for part in re.split(r"(\[[^\]]+\])", text):
        if part:
            out.append((part[1:-1], True) if part.startswith("[") else (part, False))
    return out


def plain(text):
    return text.replace("[", "").replace("]", "")


def draw_rich_centered(d, y, text, fnt, color, hl=ORANGE):
    segs = segments(text)
    total = sum(d.textlength(s, font=fnt) for s, _ in segs)
    x = (W - total) / 2
    for s, h in segs:
        d.text((x, y), s, font=fnt, fill=hl if h else color)
        x += d.textlength(s, font=fnt)


def wrap(d, text, fnt, width):
    lines, cur = [], ""
    for word in text.split():
        test = (cur + " " + word).strip()
        if d.textlength(plain(test), font=fnt) <= width:
            cur = test
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    # mantem colchetes balanceados em cada linha
    fixed, open_ = [], False
    for ln in lines:
        if open_:
            ln = "[" + ln
        open_ = ln.count("[") > ln.count("]")
        if open_:
            ln = ln + "]"
        fixed.append(ln)
    return fixed


def draw_logo(d, dark_bg):
    """Logo centralizado no topo."""
    s = 2.0  # escala do viewBox 38x38 do logo.svg do site
    word_col = WHITE if dark_bg else BLACK
    f1 = mfont(34, "Black")
    f2 = mfont(11, "SemiBold")
    tw = max(d.textlength("ELEVATOR", font=f1), d.textlength("ACELERADORA COMERCIAL", font=f2))
    total = 38 * s + 14 + tw
    x0, y0 = (W - total) / 2, 58
    for pts, col in (([(5, 28), (19, 14), (33, 28), (29, 28), (19, 18), (9, 28)], ORANGE_D),
                     ([(5, 20), (19, 6), (33, 20), (29, 20), (19, 10), (9, 20)], ORANGE)):
        d.polygon([(x0 + px * s, y0 + py * s) for px, py in pts], fill=col)
    tx = x0 + 38 * s + 14
    d.text((tx, y0 + 4), "SALES", font=f1, fill=word_col)
    d.text((tx, y0 + 36), "ELEVATOR", font=f1, fill=ORANGE)
    d.text((tx + 1, y0 + 76), "ACELERADORA COMERCIAL", font=f2,
           fill=(190, 190, 190) if dark_bg else (150, 150, 150))


def background(bg, photo=None, base_dir=None):
    if photo:
        # foto de fundo (cover) com gradiente escuro para leitura
        src = Path(photo) if Path(photo).is_absolute() else Path(base_dir) / photo
        im = Image.open(src).convert("RGB")
        sc = max(W / im.width, H / im.height)
        im = im.resize((int(im.width * sc) + 1, int(im.height * sc) + 1), Image.LANCZOS)
        l, t = (im.width - W) // 2, (im.height - H) // 3
        im = im.crop((l, t, l + W, t + H))
        ov = Image.new("L", (W, H))
        od = ImageDraw.Draw(ov)
        for y in range(H):
            k = 0.35 + 0.55 * max(0.0, (y - H * 0.25) / (H * 0.75))
            od.line([(0, y), (W, y)], fill=int(255 * min(0.92, k)))
        im = Image.composite(Image.new("RGB", (W, H), BLACK), im, ov)
        return im, WHITE, True
    if bg == "orange":
        img = Image.new("RGB", (W, H), BLACK)
        d = ImageDraw.Draw(img)
        for y in range(H):
            t = max(0.0, (y - H * 0.30) / (H * 0.70)) ** 1.2
            c = tuple(int(BLACK[i] + (ORANGE[i] - BLACK[i]) * t) for i in range(3))
            d.line([(0, y), (W, y)], fill=c)
        return img, WHITE, True
    if bg == "dark":
        return Image.new("RGB", (W, H), BLACK), WHITE, True
    return Image.new("RGB", (W, H), LIGHT), BLACK, False


def render_slide(s, idx, total):
    img, fg, dark = background(s.get("bg", "light"), s.get("photo"), BASE_DIR)
    d = ImageDraw.Draw(img)
    body_col = (215, 215, 215) if dark else INK
    draw_logo(d, dark)
    maxw = W - 2 * M
    blocks = []

    kicker = s.get("kicker")
    if kicker:
        fk = mfont(24, "Bold")
        txt = kicker.upper()
        kw = d.textlength(txt, font=fk)

        def draw_k(y, fk=fk, txt=txt, kw=kw):
            x = (W - kw - 26) / 2 + 26
            d.rounded_rectangle([x - 52, y - 10, x + kw + 26, y + 40], radius=25, outline=ORANGE, width=2)
            d.ellipse([x - 32, y + 8, x - 18, y + 22], fill=ORANGE)
            d.text((x, y), txt, font=fk, fill=ORANGE)
        blocks.append((90, draw_k))

    title = s.get("title", [])
    cond = s.get("style") == "condensed"
    if cond:
        title = [("!" + plain(t[1:]).upper()) if t.startswith("!") else t.upper() for t in title]
    if title:
        size = 150 if cond else 112
        while size > 54:
            ft, fti = (ImageFont.truetype(ANTON, size),) * 2 if cond else (mfont(size, "Black"), mfont(size, "Black", italic=True))
            widest = max((d.textlength(plain(t[1:]).upper(), font=fti) + 80) if t.startswith("!")
                         else d.textlength(plain(t), font=ft) for t in title)
            if widest <= maxw:
                break
            size -= 4
        ft, fti = (ImageFont.truetype(ANTON, size),) * 2 if cond else (mfont(size, "Black"), mfont(size, "Black", italic=True))
        lh = int(size * (1.12 if cond else 1.24))

        def draw_t(y, ft=ft, fti=fti, lh=lh, size=size):
            for i, t in enumerate(title):
                if t.startswith("!"):
                    if i > 0:  # respiro para a tarja nao cobrir a linha de cima
                        y += int(size * (0.16 if cond else 0.06))
                    txt = plain(t[1:]).upper()
                    tw = d.textlength(txt, font=fti)
                    x = (W - tw) / 2
                    bb = d.textbbox((x, y), txt, font=fti)
                    pad = int(size * 0.12)
                    sk = int(size * 0.12)  # tarja inclinada, como nos posts da marca
                    d.polygon([(bb[0] - 28 + sk, bb[1] - pad), (bb[2] + 28 + sk, bb[1] - pad),
                               (bb[2] + 28 - sk, bb[3] + pad), (bb[0] - 28 - sk, bb[3] + pad)], fill=ORANGE)
                    d.text((x, y), txt, font=fti, fill=WHITE)
                else:
                    draw_rich_centered(d, y, t, ft, fg)
                y += lh
        extra = sum(int(size * (0.16 if cond else 0.06)) for i, t in enumerate(title) if i > 0 and t.startswith("!"))
        if cond and title[-1].startswith("!"):  # tarja na ultima linha (com descendentes como Ç) nao pode cobrir o body
            extra += int(size * 0.42)
        blocks.append((lh * len(title) + 30 + extra, draw_t))

    body = s.get("body")
    if body:
        fb = mfont(36, "Medium")
        lines = []
        for para in body.split("\n"):
            lines += wrap(d, para, fb, maxw - 40) + [""]
        lines = lines[:-1]

        def draw_b(y, fb=fb, lines=lines):
            for ln in lines:
                draw_rich_centered(d, y, ln, fb, body_col, hl=WHITE if s.get("bg") == "orange" else ORANGE)
                y += 52
        blocks.append((52 * len(lines) + 30, draw_b))

    items = s.get("items")
    if items:
        fi = mfont(34, "SemiBold")
        fn = mfont(30, "Black")
        rows = [wrap(d, it, fi, maxw - 150) for it in items]
        card_col = (32, 32, 32) if dark else WHITE

        def draw_i(y, rows=rows):
            for n, r in enumerate(rows, 1):
                h = 48 * len(r) + 44
                d.rounded_rectangle([M, y, W - M, y + h], radius=22, fill=card_col,
                                    outline=None if dark else (226, 230, 236), width=2)
                cy = y + h / 2
                d.ellipse([M + 28, cy - 30, M + 88, cy + 30], fill=ORANGE)
                num = str(n)
                d.text((M + 58 - d.textlength(num, font=fn) / 2, cy - 20), num, font=fn, fill=WHITE)
                yy = y + 22
                for ln in r:
                    x = M + 115
                    for sg, hl in segments(ln):
                        d.text((x, yy), sg, font=fi, fill=ORANGE if hl else fg)
                        x += d.textlength(sg, font=fi)
                    yy += 48
                y += h + 18
        blocks.append((sum(48 * len(r) + 44 + 18 for r in rows), draw_i))

    top, bottom = 210, H - 140
    total_h = sum(h for h, _ in blocks)
    y = max(top, top + (bottom - top - total_h) // 2)
    if s.get("photo"):  # texto no terço inferior, sobre a parte mais escura
        y = max(top, bottom - total_h - 20)
    for h, fn_draw in blocks:
        fn_draw(y)
        y += h

    # rodape
    ff = mfont(22, "Bold")
    d.rectangle([(W - 60) / 2, H - 96, (W + 60) / 2, H - 91], fill=ORANGE)
    t = "ARRASTA PARA O LADO  →" if idx < total else "saleselevator.com.br"
    d.text(((W - d.textlength(t, font=ff)) / 2, H - 74), t, font=ff, fill=WHITE if dark else INK)
    return img


BASE_DIR = "."


def main(spec_path):
    global BASE_DIR
    spec_path = Path(spec_path)
    BASE_DIR = str(spec_path.parent)
    spec = json.loads(spec_path.read_text(encoding="utf-8"))
    slides = spec["slides"]
    for i, s in enumerate(slides, 1):
        out = spec_path.parent / f"{i:02d}.png"
        render_slide(s, i, len(slides)).save(out, "PNG")
        print(out)


if __name__ == "__main__":
    main(sys.argv[1])
