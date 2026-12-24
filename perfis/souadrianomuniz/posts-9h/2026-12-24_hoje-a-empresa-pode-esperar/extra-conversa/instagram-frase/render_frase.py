"""Post extra (pedido do Adriano em 24/12/2026): a frase do post de referência refeita na identidade dele
(fundo preto, @ no topo, Playfair, bloco vinho), sem foto e sem nome/@ do autor original na arte."""
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[3]))
import render_v2 as R
from PIL import Image, ImageDraw
W, H = 1080, 1350
img = Image.new("RGB", (W, H), R.BLACK); d = ImageDraw.Draw(img)
fh = R.var(R.MONT, 22, "Medium"); hdl = "@souadrianomuniz"
d.text((73, 68), hdl, font=fh, fill=(200, 200, 200))
d.line([(73 + d.textlength(hdl, font=fh) + 16, 81), (W, 81)], fill=(190, 190, 190), width=2)
size = 100
f, fi, fib = R.serif(size, "Regular"), R.serif_i(size, "Medium Italic"), R.serif_i(size, "Bold Italic")
lines = ["Uma [boa conversa]", "pode economizar", "anos tentando", "descobrir tudo", "*sozinho.*~"]
lh = int(size * 1.14)
total = sum(70 if l == "---" else lh for l in lines)
y = (H - total) // 2 + 30
for l in lines:
    if l == "---":
        d.rectangle([91, y + 30, 91 + 104, y + 34], fill=R.WINE); y += 70; continue
    R.rich_line(d, 91, y, l, f, fi, fib=fib); y += lh
print("maior linha:", max(R.line_w(d, l, f, fi, fib) for l in lines if l != "---") + 91)
img.save(HERE / "01.png", "PNG")
