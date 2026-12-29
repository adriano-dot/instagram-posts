"""Capas dos 3 Reels de 29/12/2026 (pedido do Adriano: capa ilustrativa por vídeo). 1080x1920; texto dentro da área
central 1080x1350 (o que o feed mostra). Foto de banco Unsplash escurecida + Anton caixa alta, etiqueta vermelha e
última linha em bloco vermelho vivo (linha do carrossel condensado C do feed)."""
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2]))
import render_v2 as R
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance
W, H = 1080, 1920
SAFE_TOP, SAFE_BOT = (H - 1350) // 2, (H + 1350) // 2   # 285 .. 1635
FOT = HERE.parents[2] / "assets" / "fotos"
CAPAS = [
 dict(out="capa-vendedor-demissao.png", photo="unsplash-HsMVmGngmWM.jpg", fx=0.42, dark=0.55, pos="top",
      label="TIME COMERCIAL", title=["SEU VENDEDOR", "NÃO PEDIU", "DEMISSÃO", "!PELO SALÁRIO."],
      sub="9,2 milhões de pedidos de demissão em 2025."),
 dict(out="capa-loja-sem-porta.png", photo="unsplash-VIQKDL6-TpU.jpg", fx=0.5, dark=0.25, pos="top", split=True,
      label="VENDAS", title=["A LOJA QUE", "MAIS CRESCE", "NÃO TEM", "!PORTA."],
      sub="O que o TikTok Shop ensina para qualquer empresa."),
 dict(out="capa-farmacia-recorrencia.png", photo="unsplash-8OhsDA_dMUY.jpg", fx=0.75, dark=0.3, pos="top", box=(0.55, 0.26, 1.0, 0.793),
      label="RECORRÊNCIA", title=["O MERCADO CRESCE.", "A FARMÁCIA", "!DE BAIRRO FECHA."],
      sub="Não falta cliente. Falta método para ele voltar."),
]

def cover(im, fx):
    im = im.convert("RGB"); w, h = im.size
    if w / h > W / H:
        nw = int(h * W / H); x = int((w - nw) * fx); im = im.crop((x, 0, x + nw, h))
    else:
        nh = int(w * H / W); im = im.crop((0, (h - nh) // 2, w, (h - nh) // 2 + nh))
    return im.resize((W, H), Image.LANCZOS)

for c in CAPAS:
    src = Image.open(FOT / c["photo"]).convert("RGB")
    if c.get("box"):
        w, h = src.size; b = c["box"]; src = src.crop((int(b[0]*w), int(b[1]*h), int(b[2]*w), int(b[3]*h)))
    if c.get("split"):  # foto inteira na metade de baixo, saindo do preto (como o C_cover com photo)
        ph = src.resize((W, int(W * src.size[1] / src.size[0])), Image.LANCZOS)
        ph = ImageEnhance.Brightness(ph).enhance(1 - c["dark"])
        img = Image.new("RGB", (W, H), R.BLACK); py = SAFE_BOT - ph.size[1] + 40
        m = Image.new("L", ph.size, 255); md = ImageDraw.Draw(m)
        for yy in range(160): md.line([(0, yy), (W, yy)], fill=int(255 * yy / 160))
        img.paste(ph, (0, py), m)
    else:
        img = cover(src, c["fx"])
        img = ImageEnhance.Brightness(img).enhance(1 - c["dark"])
    # gradiente preto do lado do texto
    g = Image.new("L", (1, H))
    for y in range(H):
        t = y / H
        a = (1 - t) if c["pos"] == "top" else t
        if c.get("split"): a = 0
        g.putpixel((0, y), int(255 * max(0, min(1, (a - 0.25) / 0.5)) * 0.92))
    img = Image.composite(Image.new("RGB", (W, H), R.BLACK), img, g.resize((W, H)))
    d = ImageDraw.Draw(img)
    size = 150
    while True:
        f = R.anton(size)
        if max(d.textlength(l.lstrip("!"), font=f) for l in c["title"]) <= W - 180 - 40 or size < 80: break
        size -= 6
    lh = int(size * 1.08)
    fs = R.var(R.MONT, 34, "Medium"); fl = R.var(R.MONT, 28, "Bold")
    th = 60 + 30 + lh * len(c["title"]) + 30 + 50
    y = SAFE_TOP + 40 if c["pos"] == "top" else SAFE_BOT - th - 60
    # etiqueta
    lw = d.textlength(c["label"], font=fl) + 40
    d.rectangle([90, y, 90 + lw, y + 52], fill=R.RED); d.text((110, y + 9), c["label"], font=fl, fill=R.WHITE)
    y += 52 + 30
    for l in c["title"]:
        red = l.startswith("!"); t = l.lstrip("!")
        if red:
            tw = d.textlength(t, font=f)
            d.rectangle([80, y + int(size * 0.12), 90 + tw + 22, y + int(size * 1.12)], fill=R.RED)
            d.text((100, y), t, font=f, fill=R.WHITE)
        else:
            d.text((90, y), t, font=f, fill=R.WHITE)
        y += lh
    y += 34
    d.text((92, y), c["sub"], font=fs, fill=(225, 225, 225))
    # @ e "assista"
    fh = R.var(R.MONT, 26, "Medium")
    d.text((90, SAFE_TOP - 0 + 0 if False else 120), "@souadrianomuniz", font=fh, fill=(210, 210, 210))
    img.save(HERE / c["out"], "PNG"); print(c["out"], size)
