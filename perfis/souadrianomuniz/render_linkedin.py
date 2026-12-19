#!/usr/bin/env python3
"""Renderizador LinkedIn do Adriano Muniz — carrossel em documento (PDF) + PNGs, identidade corporativa.

Uso (na raiz do repositório):
    python3 perfis/souadrianomuniz/render_linkedin.py perfis/souadrianomuniz/posts-9h/AAAA-MM-DD_slug/linkedin/post.json

Identidade LinkedIn (pedido do Adriano em 12/12/2026): mais corporativa que o Instagram, para gestores salvarem e
compartilharem. Fundo claro (#F5F3EF), grafite (#1B1F24), vinho #A6192E como única cor de destaque, cinza #6B7280.
Títulos em Playfair Display; textos em Montserrat. Cabeçalho "ADRIANO MUNIZ · GESTÃO & VENDAS" + contador; rodapé com
linha fina, nome e seta. Foto é opcional (dele ou de banco de imagens que ele subir no Drive); nunca imagem gerada por IA.

post.json: {"size": [1080, 1350], "slides": [ {"t": "<tipo>", ...} ], "pdf": "carrossel.pdf"}
Tipos:
- L_cover : kicker, title [linhas; "[trecho]" = vinho], subtitle, photo (opcional; painel na parte de baixo),
            focus/focus_x/zoom, photo_h (fração da altura, 0.42), dark (0 = foto limpa).
- L_point : num ("01"), title (linhas), text (parágrafo; quebra automática), bg ("light"|"dark"),
            photo (opcional: imagem de banco de imagens em faixa no topo; photo_h em px, 380), focus/focus_x/zoom.
- L_flow  : fluxo/processo desenhado (sem foto): title (linhas), steps [{"title": ..., "text": ...}, ...] (3 a 5),
            loop (true: seta de volta do último para o primeiro = ciclo), note (frase curta no fim, opcional).
- L_list  : title (linhas), items [texto, ...] (numerados em vinho), bg, photo (opcional: faixa no topo; photo_h 300).
- L_quote : lines (frase serifada grande; "[trecho]" = vinho), text (apoio), bg (padrão "dark").
- L_close : title (linhas), text, cta (ex.: "Salve e envie para um sócio."), photo (opcional, retrato redondo do autor),
            focus/focus_x/zoom, bg (padrão "dark"), banner (opcional: imagem de banco de imagens ocupando a parte de baixo).
Saída: 01.png, 02.png… e o PDF (documento para o LinkedIn) na pasta do post.json.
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
MONT = "/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat[wght].ttf"

PAPER, INK, WINE, GREY, LINE = (245, 243, 239), (27, 31, 36), (166, 25, 46), (107, 114, 128), (214, 210, 203)
DARK_GREY = (156, 163, 175)
M = 96
W, H = 1080, 1350


def serif(size, italic=False, weight=600):
    f = ImageFont.truetype(str(FD / ("PlayfairDisplay-Italic.ttf" if italic else "PlayfairDisplay.ttf")), size)
    try:
        f.set_variation_by_axes([weight])
    except Exception:
        pass
    return f


def sans(size, weight=500):
    f = ImageFont.truetype(MONT, size)
    try:
        f.set_variation_by_axes([weight])
    except Exception:
        pass
    return f


def tw(d, s, f):
    return d.textlength(s, font=f)


def wrap(d, text, f, maxw):
    out, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if tw(d, t, f) <= maxw:
            cur = t
        else:
            if cur:
                out.append(cur)
            cur = w
    if cur:
        out.append(cur)
    return out


def colors(bg):
    if bg == "dark":
        return INK, (255, 255, 255), DARK_GREY, (60, 66, 74)
    return PAPER, INK, GREY, LINE


def chrome(img, d, idx, total, bg):
    _, fg, sub, ln = colors(bg)
    f = sans(22, 600)
    x = M
    for part, col in (("ADRIANO MUNIZ", fg), ("  ·  GESTÃO & VENDAS", sub)):
        for ch in part:
            d.text((x, 70), ch, font=f, fill=col)
            x += tw(d, ch, f) + 2.5
    c = f"{idx:02d}/{total:02d}"
    d.text((W - M - tw(d, c, f), 70), c, font=f, fill=sub)
    d.line([(M, H - 120), (W - M, H - 120)], fill=ln, width=2)
    f2 = sans(24, 500)
    d.text((M, H - 92), "Adriano Muniz", font=f2, fill=fg)
    if idx < total:
        a = "Arraste  →"
        d.text((W - M - tw(d, a, f2), H - 92), a, font=f2, fill=WINE if bg != "dark" else (255, 255, 255))


def rich_lines(d, lines, x, y, size, fg, maxw, lead=1.12):
    """Linhas serifadas; [trecho] em vinho itálico. Reduz a fonte até caber em maxw."""
    while size > 40:
        f, fi = serif(size), serif(size, True, 600)
        ok = True
        for ln in lines:
            plain = ln.replace("[", "").replace("]", "")
            if tw(d, plain, fi) > maxw:
                ok = False
        if ok:
            break
        size -= 4
    f, fi = serif(size), serif(size, True, 600)
    for ln in lines:
        cx = x
        for part in re.split(r"(\[[^\]]+\])", ln):
            if not part:
                continue
            if part.startswith("["):
                t = part[1:-1]
                d.text((cx, y), t, font=fi, fill=WINE if fg != (255, 255, 255) else (229, 72, 94))
                cx += tw(d, t, fi)
            else:
                d.text((cx, y), part, font=f, fill=fg)
                cx += tw(d, part, f)
        y += int(size * lead)
    return y


def para(d, text, x, y, size, col, maxw, lead=1.45, weight=500):
    f = sans(size, weight)
    for ln in wrap(d, text, f, maxw):
        d.text((x, y), ln, font=f, fill=col)
        y += int(size * lead)
    return y


def fit_photo(path, base, bw, bh, focus=0.35, focus_x=0.5, zoom=1.0):
    im = ImageOps.exif_transpose(Image.open(base / path)).convert("RGB")
    sc = max(bw / im.width, bh / im.height) * zoom
    im = im.resize((int(im.width * sc) + 1, int(im.height * sc) + 1), Image.LANCZOS)
    l, t = int((im.width - bw) * focus_x), int((im.height - bh) * focus)
    return im.crop((l, t, l + bw, t + bh))


def rounded(im, r):
    mask = Image.new("L", im.size, 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, im.width, im.height], r, fill=255)
    return im, mask


def kicker(d, text, x, y, fg=WINE):
    f = sans(24, 700)
    cx = x
    for ch in text.upper():
        d.text((cx, y), ch, font=f, fill=fg)
        cx += tw(d, ch, f) + 3
    d.line([(x, y + 44), (x + 70, y + 44)], fill=fg, width=4)
    return y + 80


def render(s, base, idx, total):
    bg = s.get("bg", "dark" if s["t"] in ("L_quote", "L_close") else "light")
    back, fg, sub, ln = colors(bg)
    img = Image.new("RGB", (W, H), back)
    d = ImageDraw.Draw(img)
    maxw = W - 2 * M
    t = s["t"]
    if t == "L_cover":
        ph_h = int(H * s.get("photo_h", 0.42)) if s.get("photo") else 0
        y = s.get("top", 190)
        if s.get("kicker"):
            y = kicker(d, s["kicker"], M, y)
        y = rich_lines(d, s["title"], M, y, s.get("size", 92), fg, maxw, 1.1)
        if s.get("subtitle"):
            y = para(d, s["subtitle"], M, y + 44, 32, sub, maxw - 40, 1.4)
        if ph_h:
            top = y + 50
            ph_h = H - 150 - top
            ph = fit_photo(s["photo"], base, maxw, ph_h, s.get("focus", 0.3), s.get("focus_x", 0.5), s.get("zoom", 1.0))
            if s.get("dark"):
                ph = Image.blend(ph, Image.new("RGB", ph.size, (0, 0, 0)), s["dark"])
            ph, mask = rounded(ph, 18)
            img.paste(ph, (M, top), mask)
    elif t == "L_point":
        y = s.get("top", 400)
        if s.get("photo"):
            phh = s.get("photo_h", 380)
            ph = fit_photo(s["photo"], base, maxw, phh, s.get("focus", 0.4), s.get("focus_x", 0.5), s.get("zoom", 1.0))
            ph, mask = rounded(ph, 18)
            img.paste(ph, (M, 160), mask)
            y = s.get("top", 160 + phh + 90)
        if s.get("num"):
            fN = serif(150, True, 600)
            d.text((M - 6, y - 40), s["num"], font=fN, fill=WINE if bg != "dark" else (229, 72, 94))
            y += 170
        d.line([(M, y), (M + 70, y)], fill=WINE, width=4)
        y = rich_lines(d, s["title"], M, y + 44, s.get("size", 84), fg, maxw, 1.12)
        if s.get("text"):
            para(d, s["text"], M, y + 44, 38, sub if bg != "dark" else (220, 222, 226), maxw - 20)
    elif t == "L_flow":
        y = rich_lines(d, s["title"], M, s.get("top", 180), s.get("size", 64), fg, maxw, 1.12) + 40
        steps = s["steps"]
        n = len(steps)
        loop = s.get("loop", False)
        bx0, bx1 = M + (70 if loop else 0), W - M
        bottom = H - 160 - (90 if s.get("note") else 0)
        gap = 40
        bh = min(190, int((bottom - y - gap * (n - 1)) / n))
        card = (255, 255, 255) if bg != "dark" else (38, 43, 50)
        acc = WINE if bg != "dark" else (229, 72, 94)
        tops = []
        for i, st in enumerate(steps, 1):
            top = y
            tops.append(top)
            d.rounded_rectangle([bx0, top, bx1, top + bh], 18, fill=card, outline=ln, width=2)
            d.rounded_rectangle([bx0, top, bx0 + 12, top + bh], 6, fill=acc)
            r = 34
            cx, cy = bx0 + 44 + r, top + bh // 2
            d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=acc)
            fn = sans(30, 700)
            num = str(i)
            d.text((cx - tw(d, num, fn) / 2, cy - 20), num, font=fn, fill=(255, 255, 255))
            tx = cx + r + 34
            ft = serif(40, False, 700)
            has_txt = bool(st.get("text"))
            ty = cy - (58 if has_txt else 26)
            d.text((tx, ty), st["title"], font=ft, fill=fg)
            if has_txt:
                fs = sans(25, 500)
                for k, l2 in enumerate(wrap(d, st["text"], fs, bx1 - tx - 30)[:2]):
                    d.text((tx, ty + 56 + k * 33), l2, font=fs, fill=sub if bg != "dark" else (200, 204, 210))
            if i < n:
                ax, a0, a1 = (bx0 + bx1) // 2, top + bh + 8, top + bh + gap - 8
                d.line([(ax, a0), (ax, a1 - 10)], fill=acc, width=5)
                d.polygon([(ax - 14, a1 - 16), (ax + 14, a1 - 16), (ax, a1)], fill=acc)
            y = top + bh + gap
        if loop and n > 1:
            lx = M + 20
            yA, yB = tops[-1] + bh // 2, tops[0] + bh // 2
            d.line([(bx0 - 4, yA), (lx, yA)], fill=acc, width=5)
            d.line([(lx, yA), (lx, yB)], fill=acc, width=5)
            d.line([(lx, yB), (bx0 - 18, yB)], fill=acc, width=5)
            d.polygon([(bx0 - 20, yB - 14), (bx0 - 20, yB + 14), (bx0 - 2, yB)], fill=acc)
        if s.get("note"):
            para(d, s["note"], M, y - gap + 34, 30, sub if bg != "dark" else (220, 222, 226), maxw, 1.35, 600)
    elif t == "L_list":
        top0 = s.get("top", 300)
        if s.get("photo"):
            phh = s.get("photo_h", 300)
            ph = fit_photo(s["photo"], base, maxw, phh, s.get("focus", 0.4), s.get("focus_x", 0.5), s.get("zoom", 1.0))
            ph, mask = rounded(ph, 18)
            img.paste(ph, (M, 160), mask)
            top0 = s.get("top", 160 + phh + 70)
        y = rich_lines(d, s["title"], M, top0, s.get("size", 84), fg, maxw, 1.12) + 70
        fN = serif(56, True, 600)
        for i, it in enumerate(s["items"], 1):
            d.text((M, y - 10), f"{i}", font=fN, fill=WINE)
            yy = para(d, it, M + 80, y, 38, fg, maxw - 80, 1.4, 500)
            y = max(yy, y + 70) + 44
            if i < len(s["items"]):
                d.line([(M + 80, y - 20), (W - M, y - 20)], fill=ln, width=1)
    elif t == "L_quote":
        fq = serif(220, True, 600)
        d.text((M - 10, 150), "“", font=fq, fill=(229, 72, 94) if bg == "dark" else WINE)
        y = rich_lines(d, s["lines"], M, 400, s.get("size", 80), fg, maxw, 1.14)
        if s.get("text"):
            para(d, s["text"], M, y + 40, 34, sub if bg != "dark" else (220, 222, 226), maxw - 20)
    elif t == "L_close":
        y = s.get("top", 260)
        y = rich_lines(d, s["title"], M, y, s.get("size", 80), fg, maxw, 1.12)
        if s.get("text"):
            y = para(d, s["text"], M, y + 36, 34, sub if bg != "dark" else (220, 222, 226), maxw - 20)
        if s.get("cta"):
            fc = sans(32, 700)
            cw = tw(d, s["cta"], fc)
            y += 50
            d.rounded_rectangle([M, y, M + cw + 64, y + 84], 42, fill=WINE)
            d.text((M + 32, y + 22), s["cta"], font=fc, fill=(255, 255, 255))
            y += 84
        if s.get("banner"):
            btop = y + 70
            bh2 = H - 160 - btop
            ph = fit_photo(s["banner"], base, maxw, bh2, s.get("focus", 0.4), s.get("focus_x", 0.5), s.get("zoom", 1.0))
            ph, mask = rounded(ph, 18)
            img.paste(ph, (M, btop), mask)
        if s.get("photo"):
            r = 120
            ph = fit_photo(s["photo"], base, r * 2, r * 2, s.get("focus", 0.2), s.get("focus_x", 0.5), s.get("zoom", 1.0))
            mask = Image.new("L", (r * 2, r * 2), 0)
            ImageDraw.Draw(mask).ellipse([0, 0, r * 2, r * 2], fill=255)
            py = H - 170 - r * 2
            img.paste(ph, (M, py), mask)
            d.text((M + r * 2 + 36, py + 62), "Adriano Muniz", font=sans(38, 700), fill=fg)
            d.text((M + r * 2 + 36, py + 116), s.get("role", "Gestão, vendas e liderança"), font=sans(28, 500),
                   fill=sub if bg != "dark" else (220, 222, 226))
    chrome(img, d, idx, total, bg)
    return img


def main(p):
    p = Path(p)
    cfg = json.loads(p.read_text())
    base = p.parent
    slides = cfg["slides"]
    imgs = []
    for i, s in enumerate(slides, 1):
        im = render(s, base, i, len(slides))
        im.save(base / f"{i:02d}.png")
        imgs.append(im)
        print(base / f"{i:02d}.png")
    pdf = base / cfg.get("pdf", "carrossel.pdf")
    imgs[0].save(pdf, save_all=True, append_images=imgs[1:], resolution=150)
    print(pdf)


if __name__ == "__main__":
    main(sys.argv[1])
