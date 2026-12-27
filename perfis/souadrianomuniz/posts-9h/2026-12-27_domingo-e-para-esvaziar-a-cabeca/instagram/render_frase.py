"""Post das 9h de 27/12/2026 refeito sem foto a pedido do Adriano (mesmo padrão do render_frase.py de 24/12:
fundo preto, @ no topo, Playfair, bloco vinho)."""
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2]))
import render_v2 as R
from PIL import Image, ImageDraw
W, H = 1080, 1350
img = Image.new("RGB", (W, H), R.BLACK); d = ImageDraw.Draw(img)
fh = R.var(R.MONT, 22, "Medium"); hdl = "@souadrianomuniz"
d.text((73, 68), hdl, font=fh, fill=(200, 200, 200))
d.line([(73 + d.textlength(hdl, font=fh) + 16, 81), (W, 81)], fill=(190, 190, 190), width=2)
size = 100
f, fi, fib = R.serif(size, "Regular"), R.serif_i(size, "Medium Italic"), R.serif_i(size, "Bold Italic")
lines = ["Domingo é", "para esvaziar", "a cabeça.", "---", "A segunda", "[agradece.]"]
lh = int(size * 1.14)
total = sum(70 if l == "---" else lh for l in lines)
y = (H - total) // 2 + 30
for l in lines:
    if l == "---":
        d.rectangle([91, y + 30, 91 + 104, y + 34], fill=R.WINE); y += 70; continue
    R.rich_line(d, 91, y, l, f, fi, fib=fib); y += lh
print("maior linha:", max(R.line_w(d, l, f, fi, fib) for l in lines if l != "---") + 91)
img.save(HERE / "01.png", "PNG")
