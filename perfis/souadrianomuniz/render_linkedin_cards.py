#!/usr/bin/env python3
"""Renderizador LinkedIn "cards" do Adriano Muniz (PADRÃO desde 20/12/2026, pedido do Adriano).

Modelo: o post "Contrate pelo que a pessoa faz, não pelo que ela fala." (referencias/linkedin-modelo-cards.jpg),
que foi o de melhor alcance dele. Vale para imagem única e para carrossel em documento (PDF).

Linha visual:
- Fundo cinza-claro #F3F2EF, sem foto. Filete azul curto no topo + kicker azul em caixa alta ("PESSOAS · CONTRATAÇÃO").
- Título em sans muito pesado (Open Sans ExtraBold), preto; complemento logo abaixo em sans regular (subtitle).
- Cartões brancos com borda cinza fina e cantos arredondados: rótulo azul em negrito + texto preto.
- Frase de conclusão em negrito abaixo dos cartões.
- Rodapé: linha fina, "ADRIANO MUNIZ" à esquerda e "Gestão · Vendas · IA" em cinza à direita.
- No carrossel: contador "02/07" no alto à direita e "Arraste" + seta desenhada em azul acima do rodapé (menos na última página).

Uso (na raiz do repositório):
    python3 perfis/souadrianomuniz/render_linkedin_cards.py perfis/souadrianomuniz/posts-9h/AAAA-MM-DD_slug/linkedin/post.json

post.json: {"size": [1080, 1350], "pdf": "Nome - Adriano Muniz.pdf", "slides": [ {...}, ... ]}
Cada slide (um só tipo, campos opcionais):
- kicker      : "PESSOAS · CONTRATAÇÃO" (caixa alta automática)
- title       : [linhas] em ExtraBold (tamanho automático; "size" força, padrão 72)
- subtitle    : texto regular logo abaixo do título (quebra automática)
- cards       : [{"label": "Em vez de perguntar", "text": "\"Você é organizado?\""}, ...]  (2 a 4 por página)
                "label" pode faltar (cartão só com texto). "num": true numera os rótulos (1, 2, 3…) em badge azul.
- flow        : true = setas azuis entre os cartões (processo / passo a passo)
- conclusion  : frase final em negrito (ex.: "Evidência vale mais que discurso.")
- text        : parágrafo regular (alternativa aos cartões, para páginas de explicação)
- cta         : botão azul contornado (só no fecho, ex.: "Salve para a próxima contratação")
Saída: 01.png, 02.png… e o PDF na pasta do post.json (com 1 página só sai o PNG e o PDF de 1 página).
"""
import json
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
OPEN = HERE / "fonts" / "OpenSans-Variable.ttf"

W, H = 1080, 1350
M = 72
BG, INK, BLUE, GREY, BORDER, CARD = (243, 242, 239), (20, 20, 20), (10, 102, 194), (102, 102, 102), (214, 214, 214), (255, 255, 255)
BODY = (40, 40, 40)


def font(size, weight=400):
    f = ImageFont.truetype(str(OPEN), size)
    try:
        f.set_variation_by_axes([weight, 100])  # wght, wdth
    except Exception:
        pass
    return f


def tw(d, s, f):
    return d.textlength(s, font=f)


def wrap(d, text, f, maxw):
    out, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if tw(d, t, f) <= maxw or not cur:
            cur = t
        else:
            out.append(cur)
            cur = w
    if cur:
        out.append(cur)
    return out


def spaced(d, x, y, s, f, col, track=1.5):
    for ch in s:
        d.text((x, y), ch, font=f, fill=col)
        x += tw(d, ch, f) + track
    return x


def text_block(d, text, x, y, f, col, maxw, lead):
    for ln in wrap(d, text, f, maxw):
        d.text((x, y), ln, font=f, fill=col)
        y += lead
    return y


def card_height(d, c, maxw, fl, ft, numbered):
    inner = maxw - 60 - (64 if numbered else 0)
    h = 30
    if c.get("label"):
        h += 44
    h += len(wrap(d, c["text"], ft, inner)) * 46
    return h + 26


def render(s, idx, total):
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    maxw = W - 2 * M
    carousel = total > 1

    # topo: filete azul + kicker + contador
    d.rectangle([M, 64, M + 60, 69], fill=BLUE)
    y = 92
    if s.get("kicker"):
        spaced(d, M, y, s["kicker"].upper(), font(26, 700), BLUE, 1.2)
    if carousel:
        c = f"{idx:02d}/{total:02d}"
        fc = font(24, 600)
        d.text((W - M - tw(d, c, fc), y + 2), c, font=fc, fill=GREY)
    y += 66 if s.get("kicker") else 20

    # título
    size = s.get("size", 72)
    lines = s.get("title", [])
    while size > 44 and any(tw(d, ln, font(size, 800)) > maxw for ln in lines):
        size -= 2
    ft = font(size, 800)
    for ln in lines:
        d.text((M, y), ln, font=ft, fill=INK)
        y += int(size * 1.08)
    if s.get("subtitle"):
        y = text_block(d, s["subtitle"], M, y + 14, font(36, 400), BODY, maxw, 50)
    y += 34

    if s.get("text"):
        y = text_block(d, s["text"], M, y, font(36, 400), BODY, maxw, 54) + 30

    # cartões
    cards = s.get("cards", [])
    numbered = s.get("num", False)
    fl, ftx = font(28, 700), font(34, 400)
    for i, c in enumerate(cards):
        h = card_height(d, c, maxw, fl, ftx, numbered)
        d.rounded_rectangle([M, y, M + maxw, y + h], 14, fill=CARD, outline=BORDER, width=2)
        x0 = M + 32
        if numbered:
            cy = y + h // 2
            d.ellipse([x0, cy - 24, x0 + 48, cy + 24], fill=BLUE)
            n = str(i + 1)
            fn = font(26, 700)
            d.text((x0 + 24 - tw(d, n, fn) / 2, cy - 18), n, font=fn, fill=(255, 255, 255))
            x0 += 64
        cy = y + 30
        if c.get("label"):
            d.text((x0, cy), c["label"], font=fl, fill=BLUE)
            cy += 44
        text_block(d, c["text"], x0, cy, ftx, INK, maxw - (x0 - M) - 32, 46)
        y += h
        if s.get("flow") and i < len(cards) - 1:
            ax = M + maxw // 2
            d.line([(ax, y + 6), (ax, y + 24)], fill=BLUE, width=4)
            d.polygon([(ax - 10, y + 20), (ax + 10, y + 20), (ax, y + 32)], fill=BLUE)
            y += 38
        else:
            y += 26

    if s.get("conclusion"):
        y += 30
        y = text_block(d, s["conclusion"], M, y, font(38, 800), INK, maxw, 52)

    if s.get("cta"):
        y += 40
        fc = font(30, 700)
        cw = tw(d, s["cta"], fc)
        d.rounded_rectangle([M, y, M + cw + 64, y + 76], 38, outline=BLUE, width=3)
        d.text((M + 32, y + 18), s["cta"], font=fc, fill=BLUE)
        y += 76

    # rodapé
    if y > H - 170:
        print(f"AVISO: página {idx:02d} encosta no rodapé (y={y}); encurte o texto.", file=sys.stderr)
    if carousel and idx < total:
        fa = font(26, 700)
        a = "Arraste"
        ax = W - M - 34
        d.text((ax - 12 - tw(d, a, fa), H - 152), a, font=fa, fill=BLUE)
        ay = H - 134
        d.line([(ax, ay), (ax + 28, ay)], fill=BLUE, width=4)
        d.polygon([(ax + 34, ay), (ax + 22, ay - 9), (ax + 22, ay + 9)], fill=BLUE)
    d.line([(M, H - 104), (W - M, H - 104)], fill=BORDER, width=2)
    spaced(d, M, H - 76, "ADRIANO MUNIZ", font(24, 700), INK, 1.0)
    fr = font(24, 600)
    r = "Gestão · Vendas · IA"
    d.text((W - M - tw(d, r, fr), H - 76), r, font=fr, fill=GREY)
    return img


def main(p):
    p = Path(p)
    cfg = json.loads(p.read_text())
    base = p.parent
    slides = cfg["slides"]
    imgs = []
    for i, s in enumerate(slides, 1):
        im = render(s, i, len(slides))
        im.save(base / f"{i:02d}.png")
        imgs.append(im)
        print(base / f"{i:02d}.png")
    pdf = base / cfg.get("pdf", "carrossel.pdf")
    imgs[0].save(pdf, save_all=True, append_images=imgs[1:], resolution=150)
    print(pdf)


if __name__ == "__main__":
    main(sys.argv[1])
