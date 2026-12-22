#!/usr/bin/env python3
"""Carrossel de fórmulas (referência para salvar) nas duas identidades do Adriano, sem foto dele.

Uso (na raiz do repositório):
    python3 perfis/souadrianomuniz/render_formulas.py <post.json>

post.json: {"theme": "ig" | "li", "pdf": "nome.pdf" (só li), "slides": [...]}
Tipos de slide:
- "formulas": section (ex.: "Resultado: margens"), title/subtitle (só li), rows: [{n, name, desc, num, den, mult} ou {n, name, desc, expr}]
- "ig_cover": usa o template B do render_v2 (lines, secondary) + @ no topo + "arrasta"
- "ig_close": lines (marcação do render_v2: "[palavra]" bloco vinho, "---" traço), note (rodapé pequeno)
- "card": qualquer slide do render_linkedin_cards (kicker, title, subtitle, photo, text, cta...)
ig: fundo preto, Playfair + Oswald, vinho #A6192E. li: layout de cartões (Open Sans, azul, cinza-claro).
"""
import importlib.util
import json
import sys
from pathlib import Path

from PIL import Image, ImageDraw

HERE = Path(__file__).resolve().parent


def _load(name):
    spec = importlib.util.spec_from_file_location(name, HERE / f"{name}.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


v2 = _load("render_v2")
lc = _load("render_linkedin_cards")
W, H = 1080, 1350


def fraction(d, x, cy, f, r, col, bar, eq_col):
    """Desenha '= num/den × mult' (ou '= expr') com o centro vertical em cy. Devolve a largura."""
    eq = "=  "
    d.text((x, cy), eq, font=f, fill=eq_col, anchor="lm")
    x += d.textlength(eq, font=f)
    x0 = x
    if "expr" in r:
        d.text((x, cy), r["expr"], font=f, fill=col, anchor="lm")
        return x + d.textlength(r["expr"], font=f) - x0
    wn, wd = d.textlength(r["num"], font=f), d.textlength(r["den"], font=f)
    bw = max(wn, wd) + 16
    gap = int(f.size * 0.18)
    d.text((x + bw / 2, cy - gap), r["num"], font=f, fill=col, anchor="md")
    d.text((x + bw / 2, cy + gap + 2), r["den"], font=f, fill=col, anchor="mt")
    d.line([(x, cy), (x + bw, cy)], fill=bar, width=2)
    x += bw
    if r.get("mult"):
        m = "  " + r["mult"]
        d.text((x, cy), m, font=f, fill=col, anchor="lm")
        x += d.textlength(m, font=f)
    return x - x0


def formula_width(d, f, r):
    w = d.textlength("=  ", font=f)
    if "expr" in r:
        return w + d.textlength(r["expr"], font=f)
    w += max(d.textlength(r["num"], font=f), d.textlength(r["den"], font=f)) + 16
    if r.get("mult"):
        w += d.textlength("  " + r["mult"], font=f)
    return w


def fit(d, rows, maker, start, maxw, minimum=18):
    s = start
    while s > minimum and any(formula_width(d, maker(s), r) > maxw for r in rows):
        s -= 1
    return s


# ---------------- Instagram ----------------
IG = dict(bg=(10, 10, 10), row=(26, 26, 26), name=(255, 255, 255), desc=(185, 185, 185), bar=(150, 150, 150))


def ig_formulas(s, idx, total):
    img = Image.new("RGB", (W, H), IG["bg"])
    d = ImageDraw.Draw(img)
    v2.handle_bar(d)
    M = 60
    # seção: traço vinho + rótulo espaçado
    y = 150
    d.rectangle([M, y + 16, M + 44, y + 20], fill=v2.WINE)
    x = M + 62
    fs = v2.mont(30, "SemiBold")
    for ch in s["section"].upper():
        d.text((x, y), ch, font=fs, fill=(235, 235, 235))
        x += d.textlength(ch, font=fs) + 3
    rows = s["rows"]
    fn, fd = v2.serif(40, "SemiBold"), v2.serif_i(27, "Italic")
    x0 = M + 92
    fsz = fit(d, rows, lambda z: v2.mont(z, "Light"), 34, W - M - 28 - x0)
    ff = v2.mont(fsz, "Light")
    rh, gap = 232, 18
    top, bottom = 232, H - 120
    y = top + (bottom - top - (rh * len(rows) + gap * (len(rows) - 1))) // 2
    for r in rows:
        d.rounded_rectangle([M, y, W - M, y + rh], 16, fill=IG["row"])
        cx, cyb = M + 44, y + 52
        d.ellipse([cx - 26, cyb - 26, cx + 26, cyb + 26], fill=v2.WINE)
        fb = v2.mont(28, "SemiBold")
        d.text((cx, cyb), str(r["n"]), font=fb, fill=(255, 255, 255), anchor="mm")
        d.text((x0, y + 26), r["name"], font=fn, fill=IG["name"])
        d.text((x0, y + 80), r["desc"], font=fd, fill=IG["desc"])
        fraction(d, x0, y + 168, ff, r, (255, 255, 255), IG["bar"], v2.GREY)
        y += rh + gap
    if idx < total:
        v2.arrow(d)
    return img


def ig_cover(s, idx, total):
    img = v2.template_b(s, HERE)
    d = ImageDraw.Draw(img)
    v2.handle_bar(d)
    v2.arrow(d)
    return img


def ig_close(s, idx, total):
    img = Image.new("RGB", (W, H), IG["bg"])
    d = ImageDraw.Draw(img)
    v2.handle_bar(d)
    size = s.get("size", 84)
    f, fi, fib = v2.serif(size, "SemiBold"), v2.serif_i(size, "Medium Italic"), v2.serif_i(size, "Bold Italic")
    rows = s["lines"]
    lh = int(size * 1.12)
    total_h = sum(int(size * 1.0) if r == "---" else lh for r in rows)
    y = (H - total_h) // 2 - 40
    for r in rows:
        if r == "---":
            d.rectangle([91, y + int(size * 0.35), 195, y + int(size * 0.35) + 4], fill=v2.WINE)
            y += int(size * 1.0)
            continue
        if r.startswith("_"):
            y += int(size * 0.35)
            fs = v2.serif_i(int(size * 0.48), "Italic")
            d.text((91, y), r[1:], font=fs, fill=(225, 225, 225))
            y += int(size * 0.7)
            continue
        if "[" in r:
            y += int(size * 0.12)
        v2.rich_line(d, 91, y, r, f, fi, fib=fib)
        y += lh
    if s.get("note"):
        fnote = v2.mont(22, "Light")
        for i, ln in enumerate(v2.wrap(d, s["note"], fnote, W - 2 * 91)):
            d.text((91, H - 130 + i * 30), ln, font=fnote, fill=(150, 150, 150))
    return img


# ---------------- LinkedIn ----------------
def li_formulas(s, idx, total):
    img = Image.new("RGB", (W, H), lc.BG)
    d = ImageDraw.Draw(img)
    M = lc.M
    maxw = W - 2 * M
    d.rectangle([M, 64, M + 60, 69], fill=lc.BLUE)
    lc.spaced(d, M, 92, s["section"].upper(), lc.font(26, 700), lc.BLUE, 1.2)
    c = f"{idx:02d}/{total:02d}"
    fc = lc.font(24, 600)
    d.text((W - M - lc.tw(d, c, fc), 94), c, font=fc, fill=lc.GREY)
    y = 158
    ft = lc.font(60, 800)
    d.text((M, y), s["title"], font=ft, fill=lc.INK)
    y += 72
    if s.get("subtitle"):
        y = lc.text_block(d, s["subtitle"], M, y, lc.font(32, 400), lc.BODY, maxw, 44)
    y += 26
    rows = s["rows"]
    x0 = M + 100
    fsz = fit(d, rows, lambda z: lc.font(z, 400), 30, W - M - 28 - x0)
    ff = lc.font(fsz, 400)
    fn, fd = lc.font(31, 800), lc.font(24, 400)
    rh, gap = 196, 16
    for r in rows:
        d.rounded_rectangle([M, y, M + maxw, y + rh], 14, fill=lc.CARD, outline=lc.BORDER, width=2)
        cx, cyb = M + 50, y + 46
        d.ellipse([cx - 24, cyb - 24, cx + 24, cyb + 24], fill=lc.BLUE)
        d.text((cx, cyb), str(r["n"]), font=lc.font(24, 700), fill=(255, 255, 255), anchor="mm")
        d.text((x0, y + 22), r["name"], font=fn, fill=lc.INK)
        d.text((x0, y + 66), r["desc"], font=fd, fill=lc.GREY)
        fraction(d, x0, y + 142, ff, r, lc.INK, lc.INK, lc.GREY)
        y += rh + gap
    if y > H - 170:
        print(f"AVISO: página {idx:02d} encosta no rodapé (y={y})", file=sys.stderr)
    if idx < total:
        fa = lc.font(26, 700)
        ax = W - M - 34
        d.text((ax - 12 - lc.tw(d, "Arraste", fa), H - 152), "Arraste", font=fa, fill=lc.BLUE)
        ay = H - 134
        d.line([(ax, ay), (ax + 28, ay)], fill=lc.BLUE, width=4)
        d.polygon([(ax + 34, ay), (ax + 22, ay - 9), (ax + 22, ay + 9)], fill=lc.BLUE)
    d.line([(M, H - 104), (W - M, H - 104)], fill=lc.BORDER, width=2)
    lc.spaced(d, M, H - 76, "ADRIANO MUNIZ", lc.font(24, 700), lc.INK, 1.0)
    fr = lc.font(24, 600)
    d.text((W - M - lc.tw(d, "Gestão · Vendas · IA", fr), H - 76), "Gestão · Vendas · IA", font=fr, fill=lc.GREY)
    return img


def main(p):
    p = Path(p)
    cfg = json.loads(p.read_text(encoding="utf-8"))
    base = p.parent
    slides = cfg["slides"]
    n = len(slides)
    rows_all = {r["n"]: r for f in cfg.get("formulas_file", []) for r in f}
    imgs = []
    for i, s in enumerate(slides, 1):
        t = s.get("t")
        if t == "formulas":
            im = (ig_formulas if cfg["theme"] == "ig" else li_formulas)(s, i, n)
        elif t == "ig_cover":
            im = ig_cover(s, i, n)
        elif t == "ig_close":
            im = ig_close(s, i, n)
        else:
            im = lc.render(s, i, n, base)
        im.save(base / f"{i:02d}.png")
        imgs.append(im)
        print(base / f"{i:02d}.png")
    if cfg.get("pdf"):
        imgs[0].save(base / cfg["pdf"], save_all=True, append_images=imgs[1:], resolution=150)
        print(base / cfg["pdf"])


if __name__ == "__main__":
    main(sys.argv[1])
