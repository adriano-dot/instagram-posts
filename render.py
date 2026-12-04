#!/usr/bin/env python3
"""Renderiza um carrossel 1080x1350 a partir de um slides.json.

Uso: python3 render.py posts/AAAA-MM-DD_tema/slides.json

Formato do JSON:
{
  "brand": "SALES ELEVATOR",
  "slides": [
    {"bg": "dark|light|gradient",
     "kicker": "texto pequeno acima do titulo (opcional)",
     "title": ["LINHA 1", "!LINHA EM TARJA VERMELHA", "LINHA 3"],
     "body": "paragrafo (opcional)",
     "items": ["item 1", "item 2"]  (opcional, lista numerada)
    }
  ]
}
Os PNGs saem na mesma pasta do JSON: 01.png, 02.png ...
"""
import json
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

W, H = 1080, 1350
M = 80
BLACK, WHITE, RED, GRAY = (9, 9, 9), (255, 255, 255), (229, 9, 20), (245, 245, 245)
ANTON = "/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf"
INTER = "/usr/share/fonts/opentype/inter/Inter-{}.otf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    lines, cur = [], ""
    for word in text.split():
        test = (cur + " " + word).strip()
        if draw.textlength(test, font=fnt) <= width:
            cur = test
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def background(bg):
    if bg == "gradient":
        img = Image.new("RGB", (W, H), BLACK)
        px = img.load()
        for y in range(H):
            t = max(0.0, (y - H * 0.35) / (H * 0.65))
            c = tuple(int(BLACK[i] + (RED[i] - BLACK[i]) * t) for i in range(3))
            for x in range(W):
                px[x, y] = c
        return img, WHITE
    if bg == "light":
        return Image.new("RGB", (W, H), GRAY), BLACK
    return Image.new("RGB", (W, H), BLACK), WHITE


def render_slide(s, idx, total, brand):
    img, fg = background(s.get("bg", "dark"))
    d = ImageDraw.Draw(img)
    muted = (120, 120, 120) if fg == BLACK else (170, 170, 170)

    # topo: marca + paginacao
    f_top = font(INTER.format("Bold"), 26)
    d.text((M, 70), brand, font=f_top, fill=fg)
    pg = f"{idx:02d}/{total:02d}"
    d.text((W - M - d.textlength(pg, font=f_top), 70), pg, font=f_top, fill=muted)
    d.rectangle([M, 112, M + 60, 118], fill=RED)

    maxw = W - 2 * M
    blocks = []  # (altura, funcao de desenho)

    kicker = s.get("kicker")
    if kicker:
        fk = font(INTER.format("SemiBold"), 34)
        blocks.append((60, lambda y, fk=fk: d.text((M, y), kicker.upper(), font=fk, fill=RED if fg == BLACK or s.get("bg") == "dark" else RED)))

    title = s.get("title", [])
    if title:
        size = 150
        while size > 60:
            ft = font(ANTON, size)
            widest = max(d.textlength(t.lstrip("!"), font=ft) + (40 if t.startswith("!") else 0) for t in title)
            if widest <= maxw:
                break
            size -= 4
        ft = font(ANTON, size)
        lh = int(size * 1.24)

        def draw_title(y, ft=ft, lh=lh, size=size):
            for t in title:
                tag = t.startswith("!")
                txt = t.lstrip("!")
                if tag:
                    bb = d.textbbox((M + 20, y), txt, font=ft)
                    pad = int(size * 0.09)
                    d.rectangle([M, bb[1] - pad, bb[2] + 20, bb[3] + pad], fill=RED)
                    d.text((M + 20, y), txt, font=ft, fill=WHITE)
                else:
                    d.text((M, y), txt, font=ft, fill=fg)
                y += lh
        blocks.append((lh * len(title) + 40, draw_title))

    body = s.get("body")
    if body:
        fb = font(INTER.format("Regular"), 40)
        lines = []
        for para in body.split("\n"):
            lines += wrap(d, para, fb, maxw) + [""]
        lines = lines[:-1]

        def draw_body(y, fb=fb, lines=lines):
            for ln in lines:
                d.text((M, y), ln, font=fb, fill=fg)
                y += 56
        blocks.append((56 * len(lines) + 30, draw_body))

    items = s.get("items")
    if items:
        fi = font(INTER.format("SemiBold"), 40)
        fn = font(ANTON, 56)
        rows = [wrap(d, it, fi, maxw - 100) for it in items]

        def draw_items(y, rows=rows):
            for n, r in enumerate(rows, 1):
                d.text((M, y - 8), f"{n:02d}", font=fn, fill=RED)
                yy = y
                for ln in r:
                    d.text((M + 100, yy), ln, font=fi, fill=fg)
                    yy += 54
                y = yy + 34
        blocks.append((sum(54 * len(r) + 34 for r in rows), draw_items))

    total_h = sum(h for h, _ in blocks)
    y = max(180, (H - total_h) // 2 - 20)
    for h, fn_draw in blocks:
        fn_draw(y)
        y += h

    # rodape
    fbot = font(INTER.format("Bold"), 28)
    if idx < total:
        t = "ARRASTA  →"
        d.text((W - M - d.textlength(t, font=fbot), H - 110), t, font=fbot, fill=fg)
    return img


def main(spec_path):
    spec_path = Path(spec_path)
    spec = json.loads(spec_path.read_text(encoding="utf-8"))
    slides = spec["slides"]
    brand = spec.get("brand", "")
    for i, s in enumerate(slides, 1):
        out = spec_path.parent / f"{i:02d}.png"
        render_slide(s, i, len(slides), brand).save(out, "PNG")
        print(out)


if __name__ == "__main__":
    main(sys.argv[1])
