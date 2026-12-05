#!/usr/bin/env python3
"""Renderiza um carrossel 1080x1350 na identidade visual de Adriano Muniz (@souadrianomuniz).

Uso (a partir da raiz do repositório):
    python3 perfis/souadrianomuniz/render.py perfis/souadrianomuniz/posts/AAAA-MM-DD_tema/slides.json

Identidade (extraída das artes do próprio perfil no Drive: capas, postagens estáticas e destaques, out/2026):
- Preto profundo #0A0A0A, vermelho #FC1A1B, branco. Nada de outras cores de destaque.
- Assinatura no topo de TODOS os slides: "ADRIANO MUNIZ" (MUNIZ em vermelho) + linha vermelha + "GESTÃO & VENDAS".
- Faixa vertical vermelha na borda esquerda (como na capa "Um dia na matriz da V4").
- Títulos em fonte condensada pesada (Anton), CAIXA ALTA, com palavras-chave em vermelho.
- Selo (kicker) em letras espaçadas com ponto vermelho (ex.: "ROTINA  •  FAMÍLIA").
- Texto corrido em Montserrat.

Formato do JSON:
{
  "slides": [
    {"bg": "dark|light|red",            (padrão dark)
     "photo": "caminho/da/foto.jpg",     (opcional; relativo à pasta do post ou absoluto; foto de fundo com gradiente)
     "focus": 0.35,                      (opcional; 0 = topo, 1 = base da foto para o recorte vertical)
     "focus_x": 0.5,                     (opcional; 0 = esquerda, 1 = direita para fotos horizontais)
     "kicker": "Selo curto",
     "title": ["Linha com [destaque]", "!LINHA EM TARJA VERMELHA"],
     "body": "parágrafo ([destaque] funciona)",
     "items": ["item 1", "item 2"],
     "quote": "frase em destaque (opcional, aspas grandes)"
    }
  ]
}
Os PNGs saem na mesma pasta do JSON: 01.png, 02.png ...
"""
import json
import re
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageOps

try:  # fotos do iPhone (HEIC)
    import pillow_heif
    pillow_heif.register_heif_opener()
except Exception:
    pass

W, H = 1080, 1350
M = 96
RED, RED_D = (252, 26, 27), (180, 14, 16)
BLACK, WHITE, LIGHT, GREY = (10, 10, 10), (255, 255, 255), (244, 244, 242), (170, 170, 170)
FDIR = "/usr/share/fonts/truetype/google-fonts/ofl/montserrat/"
ANTON = "/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf"
HANDLE = "@souadrianomuniz"


def mfont(size, weight="ExtraBold"):
    f = ImageFont.truetype(FDIR + "Montserrat[wght].ttf", size)
    f.set_variation_by_name(weight)
    return f


def anton(size):
    return ImageFont.truetype(ANTON, size)


def segments(text):
    out = []
    for part in re.split(r"(\[[^\]]+\])", text):
        if part:
            out.append((part[1:-1], True) if part.startswith("[") else (part, False))
    return out


def plain(text):
    return text.replace("[", "").replace("]", "")


def spaced(d, xy, text, fnt, fill, track):
    x, y = xy
    for ch in text:
        d.text((x, y), ch, font=fnt, fill=fill)
        x += d.textlength(ch, font=fnt) + track
    return x


def spaced_len(d, text, fnt, track):
    return sum(d.textlength(c, font=fnt) + track for c in text) - track


def draw_rich_centered(d, y, text, fnt, color, hl=RED):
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
    fixed, open_ = [], False
    for ln in lines:
        if open_:
            ln = "[" + ln
        open_ = ln.count("[") > ln.count("]")
        if open_:
            ln = ln + "]"
        fixed.append(ln)
    return fixed


def draw_header(d, dark, on_red=False):
    """Assinatura: ADRIANO MUNIZ ——— GESTÃO & VENDAS."""
    accent = BLACK if on_red else RED
    f = mfont(25, "ExtraBold")
    f2 = mfont(22, "SemiBold")
    y = 62
    name_col = WHITE if dark else BLACK
    x = spaced(d, (M, y), "ADRIANO ", f, name_col, 4)
    x = spaced(d, (x, y), "MUNIZ", f, accent, 4)
    right = "GESTÃO & VENDAS"
    rw = spaced_len(d, right, f2, 5)
    spaced(d, (W - M - rw, y + 2), right, f2, (225, 225, 225) if dark else (60, 60, 60), 5)
    d.rectangle([x + 28, y + 15, W - M - rw - 28, y + 17], fill=accent)


def cover_crop(im, focus=0.35, focus_x=0.5):
    im = ImageOps.exif_transpose(im).convert("RGB")
    sc = max(W / im.width, H / im.height)
    im = im.resize((int(im.width * sc) + 1, int(im.height * sc) + 1), Image.LANCZOS)
    l = int((im.width - W) * focus_x)
    t = int((im.height - H) * focus)
    return im.crop((l, t, l + W, t + H))


def background(s, base_dir):
    bg = s.get("bg", "dark")
    photo = s.get("photo")
    if photo:
        src = Path(photo) if Path(photo).is_absolute() else Path(base_dir) / photo
        im = cover_crop(Image.open(src), s.get("focus", 0.35), s.get("focus_x", 0.5))
        ov = Image.new("L", (W, H))
        od = ImageDraw.Draw(ov)
        for y in range(H):
            top = max(0.0, (240 - y) / 240) * 0.75          # escurece o topo (assinatura)
            bot = max(0.0, (y - H * 0.38) / (H * 0.62)) * 0.93  # gradiente forte embaixo (texto)
            od.line([(0, y), (W, y)], fill=int(255 * min(0.95, 0.18 + top + bot)))
        im = Image.composite(Image.new("RGB", (W, H), BLACK), im, ov)
        return im, WHITE, True
    if bg == "red":
        img = Image.new("RGB", (W, H), RED)
        d = ImageDraw.Draw(img)
        for y in range(H):  # leve gradiente para dar profundidade
            t = y / H
            d.line([(0, y), (W, y)], fill=tuple(int(RED[i] + (RED_D[i] - RED[i]) * t) for i in range(3)))
        return img, WHITE, True
    if bg == "light":
        return Image.new("RGB", (W, H), LIGHT), BLACK, False
    return Image.new("RGB", (W, H), BLACK), WHITE, True


def render_slide(s, idx, total, base_dir):
    img, fg, dark = background(s, base_dir)
    d = ImageDraw.Draw(img)
    on_red = s.get("bg") == "red" and not s.get("photo")
    hl = BLACK if on_red else RED
    body_col = WHITE if on_red else ((220, 220, 220) if dark else (45, 45, 45))
    d.rectangle([0, 0, 13, H], fill=BLACK if on_red else RED)  # faixa lateral
    draw_header(d, dark, on_red)
    maxw = W - 2 * M
    blocks = []

    kicker = s.get("kicker")
    if kicker:
        fk = mfont(24, "Bold")
        txt = kicker.upper()
        kw = spaced_len(d, txt, fk, 6)

        def draw_k(y, fk=fk, txt=txt, kw=kw):
            x = (W - kw) / 2
            spaced(d, (x, y), txt, fk, WHITE if dark else BLACK, 6)
            d.rectangle([(W - 90) / 2, y + 48, (W + 90) / 2, y + 53], fill=WHITE if on_red else RED)
        blocks.append((96, draw_k))

    title = [("!" + plain(t[1:]).upper()) if t.startswith("!") else t.upper() for t in s.get("title", [])]
    if title:
        size = 132 if s.get("photo") else 168  # em foto, título menor para não cobrir o rosto
        while size > 60:
            ft = anton(size)
            widest = max((d.textlength(plain(t[1:]), font=ft) + 70) if t.startswith("!")
                         else d.textlength(plain(t), font=ft) for t in title)
            if widest <= maxw:
                break
            size -= 4
        ft = anton(size)
        lh = int(size * 1.2)

        def draw_t(y, ft=ft, lh=lh, size=size):
            for t in title:
                if t.startswith("!"):
                    txt = plain(t[1:])
                    tw = d.textlength(txt, font=ft)
                    x = (W - tw) / 2
                    bb = d.textbbox((x, y), txt, font=ft)
                    pad = int(size * 0.06)
                    d.rectangle([bb[0] - 30, bb[1] - pad, bb[2] + 30, bb[3] + pad],
                                fill=BLACK if on_red else RED)
                    d.text((x, y), txt, font=ft, fill=WHITE)
                else:
                    draw_rich_centered(d, y, t, ft, fg, hl=hl)
                y += lh
        blocks.append((lh * len(title) + 40, draw_t))

    quote = s.get("quote")
    if quote:
        fq = mfont(44, "Bold")
        ql = wrap(d, quote, fq, maxw - 40)

        def draw_q(y, fq=fq, ql=ql):
            fqm = anton(150)
            d.text(((W - d.textlength("“", font=fqm)) / 2, y - 30), "“", font=fqm, fill=hl)
            y += 110
            for ln in ql:
                draw_rich_centered(d, y, ln, fq, fg, hl=hl)
                y += 60
        blocks.append((110 + 60 * len(ql) + 30, draw_q))

    body = s.get("body")
    if body:
        fb = mfont(36, "Medium")
        lines = []
        for para in body.split("\n"):
            lines += wrap(d, para, fb, maxw - 30) + [""]
        lines = lines[:-1]

        def draw_b(y, fb=fb, lines=lines):
            for ln in lines:
                draw_rich_centered(d, y, ln, fb, body_col, hl=hl if not on_red else WHITE)
                y += 52
        blocks.append((52 * len(lines) + 30, draw_b))

    items = s.get("items")
    if items:
        fi = mfont(34, "SemiBold")
        fn = anton(58)
        rows = [wrap(d, it, fi, maxw - 140) for it in items]
        line_col = (60, 60, 60) if dark else (210, 210, 210)

        def draw_i(y, rows=rows):
            for n, r in enumerate(rows, 1):
                h = 48 * len(r) + 40
                num = f"{n:02d}"
                d.text((M, y + h / 2 - 42), num, font=fn, fill=hl)
                yy = y + 20
                for ln in r:
                    x = M + 110
                    for sg, h_ in segments(ln):
                        d.text((x, yy), sg, font=fi, fill=hl if h_ else fg)
                        x += d.textlength(sg, font=fi)
                    yy += 48
                d.line([(M + 110, y + h + 8), (W - M, y + h + 8)], fill=line_col, width=2)
                y += h + 24
        blocks.append((sum(48 * len(r) + 40 + 24 for r in rows), draw_i))

    top, bottom = 200, H - 130
    total_h = sum(h for h, _ in blocks)
    y = max(top, top + (bottom - top - total_h) // 2)
    if s.get("photo"):
        y = max(top, bottom - total_h - 10)
    for h, fn_draw in blocks:
        fn_draw(y)
        y += h

    # rodapé: @ à esquerda, paginação/arrasta à direita
    ff = mfont(22, "Bold")
    foot = WHITE if dark else BLACK
    spaced(d, (M, H - 76), HANDLE.upper(), ff, foot, 3)
    t = "ARRASTA  →" if idx < total else f"{idx:02d}/{total:02d}"
    spaced(d, (W - M - spaced_len(d, t, ff, 3), H - 76), t, ff, foot, 3)
    bw = (W - 2 * M) / total  # barra de progresso
    d.rectangle([M, H - 100, W - M, H - 98], fill=(70, 70, 70) if dark else (200, 200, 200))
    d.rectangle([M + bw * (idx - 1), H - 102, M + bw * idx, H - 96], fill=WHITE if on_red else RED)
    return img


def main(spec_path):
    spec_path = Path(spec_path)
    spec = json.loads(spec_path.read_text(encoding="utf-8"))
    slides = spec["slides"]
    for i, s in enumerate(slides, 1):
        out = spec_path.parent / f"{i:02d}.png"
        render_slide(s, i, len(slides), spec_path.parent).save(out, "PNG")
        print(out)


if __name__ == "__main__":
    main(sys.argv[1])
