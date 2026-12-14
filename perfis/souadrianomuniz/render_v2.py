#!/usr/bin/env python3
"""Renderizador V2 do @souadrianomuniz — executa a DIREÇÃO VISUAL dos e-mails da Muse (templates A, B, C e D).

Uso (na raiz do repositório):
    python3 perfis/souadrianomuniz/render_v2.py perfis/souadrianomuniz/posts/AAAA-MM-DD_tema/post.json

Regra de ouro: os e-mails "V2 — DIREÇÃO VISUAL COMPLETA" mandam executar exatamente o que está escrito.
Este renderizador não acrescenta nada por conta própria (sem assinatura, sem @ no rodapé, sem faixa lateral),
só desenha os elementos que o post.json pedir.

Cores padrão da Muse: preto #0A0A0A, branco #FFFFFF, vermelho vivo #E30613, vermelho-vinho #A6192E, cinza #9CA3AF.
Fontes (regra V3 da Muse): SOMENTE Playfair Display (serifada) e Oswald/Anton (sans). Oswald e Playfair ficam em fonts/.

post.json:
{"size": [1080, 1350],          (1080x1080 para 1:1)
 "slides": [ {"t": "<tipo>", ...}, ... ]}

Tipos de slide
- C_cover  (Template C, capa editorial; com "photo": texto na metade de cima, foto inteira na metade de baixo — "split" 0.5): label, counter ("01/05"), title [linhas; "!linha" = sobre bloco vermelho vivo],
           subtitle, arrow (true = "arrasta →" no canto inferior direito). Alinhado à esquerda, margem 90.
- C_point  (Template C, slide interno): num ("01", grande em vermelho vivo) OU label (etiqueta vermelha), title (texto;
           quebra automática; aceita lista de linhas), text (apoio), bg (padrão preto).
- C_close  (Template C, fecho): bg (#A6192E), num (opcional, branco), title, text, align ("center"|"left").
- A        (foto + frase, o padrão do feed): photo, focus/focus_x, dark (escurece tudo, 0.38), grad (gradiente preto à esquerda, 0.85),
           zoom (aproxima a foto para empurrar o Adriano para a direita), blur (opcional, foto desfocada como em "Disciplina é aparecer"), handle (true: "@souadrianomuniz" + linha fina no topo),
           size (fonte serifada, padrão 104, reduz sozinha para caber em text_width=56% da largura), top (0.25),
           lines: "[palavra]" = itálico semibold sobre bloco vinho; "*palavra*" = itálico; "---" = traço vinho 90 px;
           linha terminada em "~" = sublinhado vinho; linha começando com "_" = frase secundária em itálico menor (small=0.46).
- B        (frase editorial; fundo preto ou "photo" escurecida/blur): lines (CAIXA ALTA serifada, centralizada; "!linha" sobre bloco vinho),
           secondary (itálico menor, abaixo de um traço vinho curto).
- D_photo  (foto crua): photo, focus/focus_x; mode "cover" (recorte 4:5) ou "asis" (só redimensiona, para capa pronta).
           Nenhum elemento por cima.
- D_text   (fecho em texto serifado): bg, lines (serifada caixa baixa, alinhada à esquerda, margem 90; "---" = traço vinho).
Caminhos de foto relativos à pasta do post.json. Saída: 01.png, 02.png... na pasta do post.json.
"""
import json
import re
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageOps

try:
    import pillow_heif
    pillow_heif.register_heif_opener()
except Exception:
    pass

HERE = Path(__file__).resolve().parent
FD = HERE / "fonts"
GF = "/usr/share/fonts/truetype/google-fonts/ofl/"
ANTON = GF + "anton/Anton-Regular.ttf"
MONT = GF + "montserrat/Montserrat[wght].ttf"

BLACK, WHITE = (10, 10, 10), (255, 255, 255)
RED, WINE, GREY = (227, 6, 19), (166, 25, 46), (156, 163, 175)
M = 90
W, H = 1080, 1350


def hexc(c, default):
    if not c:
        return default
    c = c.lstrip("#")
    return tuple(int(c[i:i + 2], 16) for i in (0, 2, 4))


def var(path, size, name):
    f = ImageFont.truetype(str(path), size)
    try:
        f.set_variation_by_name(name)
    except Exception:
        pass
    return f


def anton(s):
    return ImageFont.truetype(ANTON, s)


def mont(s, w="Regular"):
    """Sans de apoio = Oswald (a Muse V3 só permite Playfair Display e Oswald/Anton)."""
    m = {"Bold": "SemiBold", "Medium": "Regular", "ExtraBold": "Bold", "Black": "Bold"}
    return var(FD / "Oswald.ttf", s, m.get(w, w))


def serif(s, w="Regular"):
    return var(FD / "PlayfairDisplay.ttf", s, w)


def serif_i(s, w="Italic"):
    return var(FD / "PlayfairDisplay-Italic.ttf", s, w)


def wrap(d, text, fnt, width):
    lines, cur = [], ""
    for word in text.split():
        t = (cur + " " + word).strip()
        if d.textlength(t, font=fnt) <= width or not cur:
            cur = t
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def balanced(d, text, fnt, width):
    """Quebra em linhas equilibradas (evita palavra sozinha na última linha)."""
    base = wrap(d, text, fnt, width)
    n = len(base)
    if n < 2:
        return base
    words = text.split()
    best, best_w = base, max(d.textlength(l, font=fnt) for l in base)
    import itertools
    for cuts in itertools.combinations(range(1, len(words)), n - 1):
        parts = [" ".join(words[a:b]) for a, b in zip((0,) + cuts, cuts + (len(words),))]
        mw = max(d.textlength(x, font=fnt) for x in parts)
        if mw <= width and mw < best_w:
            best, best_w = parts, mw
    return best


def sentences(text):
    parts = [x.strip() for x in re.split(r"(?<=[.!?])\s+", text) if x.strip()]
    return parts


def fit_size(d, lines, maker, maxw, start, minimum=40):
    s = start
    while s > minimum:
        f = maker(s)
        if max(d.textlength(l, font=f) for l in lines) <= maxw:
            return s
        s -= 2
    return minimum


def load_photo(path, base, focus=0.35, focus_x=0.5, mode="cover", zoom=1.0):
    src = Path(path) if Path(path).is_absolute() else Path(base) / path
    im = ImageOps.exif_transpose(Image.open(src)).convert("RGB")
    if mode == "asis":
        return im.resize((W, H), Image.LANCZOS)
    sc = max(W / im.width, H / im.height) * zoom
    im = im.resize((round(im.width * sc), round(im.height * sc)), Image.LANCZOS)
    l = int((im.width - W) * focus_x)
    t = int((im.height - H) * focus)
    return im.crop((l, t, l + W, t + H))


def load_box(path, base, bw, bh, focus=0.4, focus_x=0.5, zoom=1.0):
    src = Path(path) if Path(path).is_absolute() else Path(base) / path
    im = ImageOps.exif_transpose(Image.open(src)).convert("RGB")
    sc = max(bw / im.width, bh / im.height) * zoom
    im = im.resize((round(im.width * sc), round(im.height * sc)), Image.LANCZOS)
    l = int((im.width - bw) * focus_x)
    t = int((im.height - bh) * focus)
    return im.crop((l, t, l + bw, t + bh))


def arrow(d, color=WHITE):
    """"arrasta →" (a seta é desenhada: Oswald não tem o caractere →)."""
    f = mont(30, "Light")
    t = "arrasta"
    aw = 34
    x = W - M - aw - 12 - d.textlength(t, font=f)
    y = H - 92
    d.text((x, y), t, font=f, fill=color)
    bb = d.textbbox((x, y), t, font=f)
    cy = (bb[1] + bb[3]) // 2 + 1
    x1 = W - M - aw
    d.line([(x1, cy), (W - M, cy)], fill=color, width=2)
    d.line([(W - M - 10, cy - 8), (W - M, cy)], fill=color, width=2)
    d.line([(W - M - 10, cy + 8), (W - M, cy)], fill=color, width=2)


# ---------- Template C ----------
def c_cover(s, base):
    """Capa editorial. Com "photo": metade de cima preta com o texto, metade de baixo a foto inteira (sem texto por cima)."""
    img = Image.new("RGB", (W, H), hexc(s.get("bg"), BLACK))
    split = int(H * s.get("split", 0.5)) if s.get("photo") else H
    if s.get("photo"):
        ph = load_box(s["photo"], base, W, H - split, s.get("focus", 0.4), s.get("focus_x", 0.5), s.get("zoom", 1.0))
        fade = int(s.get("fade", 160))  # foto "sai" do preto, como na capa "ANOTEI 7 LIÇÕES" do feed
        mask = Image.new("L", ph.size, 255)
        md = ImageDraw.Draw(mask)
        for yy in range(min(fade, ph.height)):
            md.line([(0, yy), (W, yy)], fill=int(255 * yy / fade))
        img.paste(ph, (0, split), mask)
    d = ImageDraw.Draw(img)
    fl = mont(28, "SemiBold")
    if s.get("handle_top"):  # "@souadrianomuniz" no topo esquerdo, Oswald pequeno branco
        d.text((M, 68), s["handle_top"], font=mont(28, "Regular"), fill=WHITE)
    if s.get("label"):
        x = M
        for ch in s["label"].upper():
            d.text((x, 70), ch, font=fl, fill=RED)
            x += d.textlength(ch, font=fl) + 3
    if s.get("counter"):
        fc = mont(28, "Regular")
        d.text((W - M - d.textlength(s["counter"], font=fc), 70), s["counter"], font=fc, fill=GREY)
    title = [t.upper() for t in s["title"]]
    plain = [t[1:] if t.startswith("!") else t for t in title]
    fsub = mont(34, "Light")
    sub = wrap(d, s.get("subtitle", ""), fsub, W - 2 * M) if s.get("subtitle") else []
    top, bottom = 150, split - 40
    size = fit_size(d, plain, anton, W - 2 * M + 10, 150)
    while size > 40:
        lh = int(size * 1.25)
        total = lh * len(title) + (24 + 46 * len(sub) if sub else 0)
        if total <= bottom - top:
            break
        size -= 2
    ft = anton(size)
    lh = int(size * 1.25)
    total = lh * len(title) + (24 + 46 * len(sub) if sub else 0)
    y = top + (bottom - top - total) // 2 if not s.get("photo") else bottom - total
    for t in title:
        if t.startswith("!"):
            txt = t[1:]
            bb = d.textbbox((M, y), txt, font=ft)
            pad = int(size * 0.10)
            d.rectangle([M - 16, bb[1] - pad, bb[2] + 16, bb[3] + pad], fill=hexc(s.get("block"), RED))
            d.text((M, y), txt, font=ft, fill=WHITE)
        else:
            d.text((M, y), t, font=ft, fill=WHITE)
        y += lh
    y += 24
    for ln in sub:
        d.text((M, y), ln, font=fsub, fill=WHITE)
        y += 46
    if s.get("arrow", True):
        arrow(d)
    return img


def c_point(s, base):
    img = Image.new("RGB", (W, H), hexc(s.get("bg"), BLACK))
    d = ImageDraw.Draw(img)
    if s.get("counter"):
        fc = mont(28, "Regular")
        d.text((W - M - d.textlength(s["counter"], font=fc), 70), s["counter"], font=fc, fill=GREY)
    blocks = []
    if s.get("num"):
        fn = anton(230)
        blocks.append(("num", s["num"], fn, 260))
    if s.get("label"):
        ls = int(s.get("label_size", 30))  # rótulo maior quando a Muse pede destaque (ex.: "TOQUE 1")
        fl = mont(ls, "Bold")
        blocks.append(("label", s["label"].upper(), fl, ls + 50))
    title = s["title"] if isinstance(s["title"], list) else None
    ft = anton(100)
    if title is None:
        title = balanced(d, s["title"].upper(), ft, W - 2 * M)
    else:
        title = [t.upper() for t in title]
    size = fit_size(d, title, anton, W - 2 * M, 100, 60)
    ft = anton(size)
    blocks.append(("title", title, ft, int(size * 1.18) * len(title) + 30))
    if s.get("text"):
        fx = mont(46, "Light")
        tx = wrap(d, s["text"], fx, W - 2 * M)
        blocks.append(("text", tx, fx, 64 * len(tx)))
    total = sum(b[3] for b in blocks)
    y = max(170, (H - total) // 2)
    numcol = WHITE if s.get("bg") and hexc(s.get("bg"), BLACK) != BLACK else RED
    for kind, val, f, h in blocks:
        if kind == "num":
            d.text((M - 6, y - 40), val, font=f, fill=hexc(s.get("num_color"), numcol))
        elif kind == "label":
            x = M
            for ch in val:
                d.text((x, y), ch, font=f, fill=RED)
                x += d.textlength(ch, font=f) + 3
        elif kind == "title":
            yy = y
            for ln in val:
                d.text((M, yy), ln, font=f, fill=WHITE)
                yy += int(f.size * 1.18)
        else:
            yy = y
            for ln in val:
                d.text((M, yy), ln, font=f, fill=WHITE)
                yy += 64
        y += h
    if s.get("arrow"):
        arrow(d)
    return img


def c_close(s, base):
    s = dict(s)
    s.setdefault("bg", "#A6192E")
    align = s.get("align", "center")
    img = Image.new("RGB", (W, H), hexc(s["bg"], WINE))
    d = ImageDraw.Draw(img)
    if s.get("counter"):
        fc = mont(28, "Regular")
        d.text((W - M - d.textlength(s["counter"], font=fc), 70), s["counter"], font=fc, fill=WHITE)
    ft0 = anton(100)
    if isinstance(s["title"], list):
        title = s["title"]
    else:
        title = []
        for sent in sentences(s["title"].upper()):
            title += balanced(d, sent, ft0, W - 2 * M)
    title = [t.upper() for t in title]
    size = fit_size(d, title, anton, W - 2 * M, 104, 60)
    ft = anton(size)
    lh = int(size * 1.18)
    fx = mont(46, "Light")
    tx = wrap(d, s.get("text", ""), fx, W - 2 * M) if s.get("text") else []
    fn = anton(200)
    total = (240 if s.get("num") else 0) + lh * len(title) + (40 + 58 * len(tx) if tx else 0)
    y = (H - total) // 2

    def put(text, f, yy, col=WHITE):
        x = M if align == "left" else (W - d.textlength(text, font=f)) / 2
        d.text((x, yy), text, font=f, fill=col)
    if s.get("num"):
        put(s["num"], fn, y - 30)
        y += 240
    for ln in title:
        put(ln, ft, y)
        y += lh
    y += 40
    for ln in tx:
        put(ln, fx, y)
        y += 58
    return img


# ---------- Template A ----------
def rich_line(d, x, y, line, f, fi, col=WHITE, block=WINE, fib=None):
    """Marcação: [palavra] = itálico (semibold) sobre bloco vinho; *palavra* = itálico solto.
    Linha terminando em "~" ganha sublinhado vinho (como no post "Disciplina é aparecer")."""
    under = line.endswith("~")
    line = line.rstrip("~")
    x0 = x
    fib = fib or fi
    for part in re.split(r"(\[[^\]]+\]|\*[^*]+\*)", line):
        if not part:
            continue
        if part.startswith("["):
            t = part[1:-1]
            bb = d.textbbox((x, y), t, font=fib)
            # altura do bloco fixa pela fonte (ascendente "Hl" a descendente "g"), igual em todos os slides,
            # em vez da altura de cada palavra (que deixava blocos de tamanhos diferentes e invadindo a linha de cima)
            ref = d.textbbox((x, y), "Hlg", font=fib)
            d.rectangle([bb[0] - 12, ref[1] - int(f.size * 0.09), bb[2] + 14, ref[3] + int(f.size * 0.07)], fill=block)
            d.text((x, y), t, font=fib, fill=col)
            x += d.textlength(t, font=fib)
        elif part.startswith("*"):
            t = part[1:-1]
            d.text((x, y), t, font=fi, fill=col)
            x += d.textlength(t, font=fi)
        else:
            d.text((x, y), part, font=f, fill=col)
            x += d.textlength(part, font=f)
    if under:
        yy = y + int(f.size * 1.12)
        d.rectangle([x0, yy, x, yy + 4], fill=block)
    return x


def line_w(d, line, f, fi, fib):
    w = 0
    for part in re.split(r"(\[[^\]]+\]|\*[^*]+\*)", line.rstrip("~")):
        if part.startswith("["):
            w += d.textlength(part[1:-1], font=fib)
        elif part.startswith("*"):
            w += d.textlength(part[1:-1], font=fi)
        elif part:
            w += d.textlength(part, font=f)
    return w


def darken(img, k):
    return Image.blend(img, Image.new("RGB", img.size, BLACK), k)


def handle_bar(d, text="@souadrianomuniz"):
    fh = mont(24, "Regular")
    d.text((50, 64), text, font=fh, fill=(215, 215, 215))
    x0 = 50 + d.textlength(text, font=fh) + 22
    d.line([(x0, 78), (W - 50, 78)], fill=(170, 170, 170), width=1)


def template_a(s, base):
    """Foto real + frase serifada (cópia do post do feed "O problema não é vender pouco.", 1,1 mil views).
    Medidas tiradas do post original em 1080x1350: margem 91, @ no topo em y≈80, linhas Playfair ~92 px com
    entrelinha apertada (0,9), traço vinho 104x4, linha final "[palavra]" sozinha = itálico negrito ~1,3x sobre bloco vinho."""
    from PIL import ImageFilter
    img = load_photo(s["photo"], base, s.get("focus", 0.3), s.get("focus_x", 0.5), zoom=s.get("zoom", 1.0))
    if s.get("blur"):
        img = img.filter(ImageFilter.GaussianBlur(s["blur"]))
    img = darken(img, s.get("dark", 0.3))
    g = s.get("grad", 0.78)
    ov = Image.new("L", (W, H))
    od = ImageDraw.Draw(ov)
    reach = W * s.get("grad_reach", 0.75)
    for x in range(W):
        a = g * max(0.0, 1 - x / reach) ** 1.2
        od.line([(x, 0), (x, H)], fill=int(255 * a))
    img = Image.composite(Image.new("RGB", (W, H), BLACK), img, ov)
    d = ImageDraw.Draw(img)
    if s.get("handle", True):
        fh = var(MONT, 22, "Medium") if s.get("handle_font", "montserrat") == "montserrat" else mont(24, "Regular")
        h = "@souadrianomuniz"
        d.text((73, 68), h, font=fh, fill=(200, 200, 200))
        x0 = 73 + d.textlength(h, font=fh) + 16
        d.line([(x0, 81), (W, 81)], fill=(190, 190, 190), width=2)
    size = s.get("size", 92)
    x = s.get("x", 91)
    maxw = W * s.get("text_width", 0.56)
    norm = [l for l in s["lines"] if l != "---" and not l.startswith("_") and not (l.startswith("[") and l.endswith("]"))]
    while size > 50:
        f, fi, fib = serif(size, s.get("weight", "SemiBold")), serif_i(size, "Medium Italic"), serif_i(size, "Bold Italic")
        if not norm or max(line_w(d, l, f, fi, fib) for l in norm) <= maxw:
            break
        size -= 2
    big = int(size * s.get("big", 1.45))
    fb = serif_i(big, "Bold Italic")
    lh = int(size * s.get("leading", 0.9))
    y = int(H * s.get("top", 0.215))
    for ln in s["lines"]:
        if ln == "---":
            y += int(size * 0.62)
            d.rectangle([x, y, x + 104, y + 4], fill=WINE)
            y += int(size * 0.55)
            continue
        if ln.startswith("_"):
            # frase secundária: itálico serifado menor (como "Ele nasce de processo..." no feed)
            fs = serif_i(int(size * s.get("small", 0.46)), "Italic")
            d.text((x, y), ln[1:], font=fs, fill=(225, 225, 225))
            y += int(size * s.get("small", 0.46) * 1.3)
            continue
        if ln.startswith("[") and ln.endswith("]") and ln.count("[") == 1:
            t = ln[1:-1]
            y += int(size * s.get("solo_gap", 0.3))  # respiro para o bloco não encostar nas descendentes (g, p, ç) da linha de cima
            bb = d.textbbox((x, y), t, font=fb)
            d.rectangle([x - 12, bb[1] - int(big * 0.17), bb[2] + 22, bb[3] + int(big * 0.15)], fill=WINE)
            d.text((x, y), t, font=fb, fill=WHITE)
            y += int(big * 1.0)
            continue
        inline = "[" in ln
        if inline:  # respiro para o bloco vinho não encostar nas letras da linha de cima nem da de baixo
            y += int(size * s.get("block_gap", 0.2))
        rich_line(d, x, y, ln, f, fi, fib=fib)
        y += lh + (int(size * s.get("block_gap", 0.2)) if inline else 0)
    return img


# ---------- Template B ----------
def template_b(s, base):
    from PIL import ImageFilter
    if s.get("photo"):
        img = load_photo(s["photo"], base, s.get("focus", 0.4), s.get("focus_x", 0.5))
        if s.get("blur"):
            img = img.filter(ImageFilter.GaussianBlur(s["blur"]))
        img = darken(img, s.get("dark", 0.6))
    else:
        img = Image.new("RGB", (W, H), hexc(s.get("bg"), BLACK))
    d = ImageDraw.Draw(img)
    lines = [l.upper() for l in s["lines"]]
    plain = [l[1:] if l.startswith("!") else l for l in lines]
    size = fit_size(d, plain, lambda z: serif(z, "Regular"), W - 2 * M - 40, s.get("size", 92), 40)
    f = serif(size, "Regular")
    lh = int(size * 1.35)
    fs = serif_i(40)
    sec = wrap(d, s.get("secondary", ""), fs, W - 2 * M - 60) if s.get("secondary") else []
    total = lh * len(lines) + (60 + 56 * len(sec) if sec else 0)
    y = (H - total) // 2
    for l in lines:
        t = l[1:] if l.startswith("!") else l
        x = (W - d.textlength(t, font=f)) / 2
        if l.startswith("!"):
            bb = d.textbbox((x, y), t, font=f)
            d.rectangle([bb[0] - 22, bb[1] - 14, bb[2] + 22, bb[3] + 16], fill=WINE)
        d.text((x, y), t, font=f, fill=WHITE)
        y += lh
    if sec:
        y += 10
        d.rectangle([(W - 70) / 2, y, (W + 70) / 2, y + 4], fill=WINE)
        y += 46
        for ln in sec:
            d.text(((W - d.textlength(ln, font=fs)) / 2, y), ln, font=fs, fill=WHITE)
            y += 56
    return img


# ---------- Template D ----------
def d_photo(s, base):
    return load_photo(s["photo"], base, s.get("focus", 0.35), s.get("focus_x", 0.5), s.get("mode", "cover"), s.get("zoom", 1.0))


def d_text(s, base):
    img = Image.new("RGB", (W, H), hexc(s.get("bg"), BLACK))
    d = ImageDraw.Draw(img)
    size = s.get("size", 70)
    f, fi = serif(size), serif_i(size)
    rows = []
    for ln in s["lines"]:
        rows += ["---"] if ln == "---" else wrap(d, ln, f, W - 2 * M)
    total = sum(70 if r == "---" else int(size * 1.3) for r in rows)
    y = (H - total) // 2
    for r in rows:
        if r == "---":
            d.rectangle([M, y + 20, M + 90, y + 25], fill=WINE)
            y += 70
        else:
            rich_line(d, M, y, r, f, fi)
            y += int(size * 1.3)
    return img


KINDS = {"C_cover": c_cover, "C_point": c_point, "C_close": c_close, "A": template_a,
         "B": template_b, "D_photo": d_photo, "D_text": d_text}


def main(p):
    global W, H
    p = Path(p)
    spec = json.loads(p.read_text(encoding="utf-8"))
    W, H = spec.get("size", [1080, 1350])
    for i, s in enumerate(spec["slides"], 1):
        out = p.parent / f"{i:02d}.png"
        KINDS[s["t"]](s, p.parent).save(out, "PNG")
        print(out)


if __name__ == "__main__":
    main(sys.argv[1])
