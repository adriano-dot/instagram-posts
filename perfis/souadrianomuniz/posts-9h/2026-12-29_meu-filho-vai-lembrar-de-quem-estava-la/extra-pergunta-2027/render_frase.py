"""Extra de 29/12/2026 a pedido do Adriano: carrossel de 2 slides a partir de um post de referência do Bruno Nardon
(frase refeita na identidade dele, sem @ de terceiros na arte; crédito na legenda). Padrão do render_frase.py de 24 e 27/12:
fundo preto, @ no topo, Playfair, traço e bloco vinho."""
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2]))
import render_v2 as R
from PIL import Image, ImageDraw
W, H = 1080, 1350
SLIDES = [
    (104, ["Antes de", "planejar 2027,", "---", "faça esta", "[pergunta.]"], True),
    (92, ["Eu tenho as", "*competências*", "para liderar", "a empresa que", "quero construir", "em [2027?]"], False),
]
for n, (size, lines, arrow) in enumerate(SLIDES, 1):
    img = Image.new("RGB", (W, H), R.BLACK); d = ImageDraw.Draw(img)
    fh = R.var(R.MONT, 22, "Medium"); hdl = "@souadrianomuniz"
    d.text((73, 68), hdl, font=fh, fill=(200, 200, 200))
    d.line([(73 + d.textlength(hdl, font=fh) + 16, 81), (W, 81)], fill=(190, 190, 190), width=2)
    f, fi, fib = R.serif(size, "Regular"), R.serif_i(size, "Medium Italic"), R.serif_i(size, "Bold Italic")
    lh = int(size * 1.14)
    total = sum(70 if l == "---" else lh for l in lines)
    y = (H - total) // 2 + 30
    for l in lines:
        if l == "---":
            d.rectangle([91, y + 30, 91 + 104, y + 34], fill=R.WINE); y += 70; continue
        R.rich_line(d, 91, y, l, f, fi, fib=fib); y += lh
    if arrow:
        fa = R.var(R.MONT, 26, "Medium"); t = "arrasta →"
        d.text((W - 73 - d.textlength(t, font=fa), H - 110), t, font=fa, fill=(200, 200, 200))
    print(n, "maior linha:", max(R.line_w(d, l, f, fi, fib) for l in lines if l != "---") + 91)
    img.save(HERE / f"0{n}.png", "PNG")
