"""Post extra (pedido do Adriano em 24/12/2026): diagrama "Se você perguntar / fizer tudo sozinho" na mesma identidade do "Se você tentar" (23/12), sem foto.
Ideia a partir de um post de referência de outro perfil; arte redesenhada do zero (preto, Playfair, vinho), sem o @ de terceiros."""
import sys, math
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[3]))
import render_v2 as R
from PIL import Image, ImageDraw

W, H = 1080, 1350
img = Image.new("RGB", (W, H), R.BLACK)
d = ImageDraw.Draw(img)
fh = R.var(R.MONT, 22, "Medium"); hdl = "@souadrianomuniz"
d.text((73, 68), hdl, font=fh, fill=(200, 200, 200))
d.line([(73 + d.textlength(hdl, font=fh) + 16, 81), (W, 81)], fill=(190, 190, 190), width=2)
DY = 40
WINE, WHITE, SOFT = R.WINE, R.WHITE, (225, 225, 225)

def brace(x, y0, y1, w=34, col=WINE, width=5):
    """chave { com ponta à esquerda em x, indo de y0 a y1 (abre para a direita)."""
    ym = (y0 + y1) / 2; r = w / 2
    pts = []
    # metade de cima: do topo (x+w) curva para (x+r), desce, curva para a ponta (x, ym)
    for t in range(0, 91, 6):
        a = math.radians(t); pts.append((x + r + r * math.cos(a), y0 + r - r * math.sin(a)))  # topo
    pts = pts[::-1]
    pts += [(x + r, ym - r)]
    for t in range(0, 91, 6):
        a = math.radians(t); pts.append((x + r - r * math.sin(a), ym - r + r * math.cos(a) * 0 + r * (1 - math.cos(a))))
    up = pts
    low = [(px, 2 * ym - py) for (px, py) in up[::-1]]
    d.line(up + low, fill=col, width=width, joint="curve")

def text(x, y, s, f, col=WHITE):
    d.text((x, y), s, font=f, fill=col)

f_lead = R.serif(72, "SemiBold")
f_box = R.serif(50, "SemiBold")
f_out = R.serif(48, "Regular")
f_outi = R.serif_i(54, "Medium Italic")
f_blk = R.serif_i(56, "Bold Italic")

# "Se você"
text(70, 650, "Se você", f_lead)
xb1 = 70 + d.textlength("Se você", font=f_lead) + 14
brace(xb1, 395, 1015)

# caixas
bx0 = xb1 + 46
def box(cy, lines):
    lw = max(d.textlength(l, font=f_box) for l in lines)
    h = 62 * len(lines) + 44
    x1 = bx0 + lw + 48
    d.rectangle([bx0, cy - h / 2, x1, cy + h / 2], outline=WHITE, width=3)
    y = cy - h / 2 + 14
    for l in lines:
        text(bx0 + (x1 - bx0 - d.textlength(l, font=f_box)) / 2, y, l, f_box); y += 62
    return x1
x1a = box(395, ["perguntar"])
x1b = box(1015, ["fizer tudo", "sozinho"])
xr = max(x1a, x1b) + 20

# resultados de cima
brace(xr, 225, 565)
xo = xr + 46
text(xo, 170, "você encurta", f_out); text(xo, 230, "o caminho", f_out)
text(xo, 500, "ou evita o", f_out)
yb = 562
bb = d.textbbox((xo, yb), "erro.", font=f_blk)
d.rectangle([xo - 10, bb[1] - 10, bb[2] + 16, bb[3] + 10], fill=WINE)
text(xo, yb, "erro.", f_blk)

# resultado de baixo
d.line([(x1b + 10, 1015), (xo - 14, 1015)], fill=WINE, width=5)
y = 860
for l in ["você aprende", "do jeito"]:
    text(xo, y, l, f_out); y += 64
y += 14
bb = d.textbbox((xo, y), "mais caro.", font=f_blk)
d.rectangle([xo - 10, bb[1] - 10, bb[2] + 16, bb[3] + 10], fill=WINE)
text(xo, y, "mais caro.", f_blk); y += 92
print("largura máx:", max(d.textlength(s, font=f_out) for s in ["você encurta", "você aprende", "ou evita o"]) + xo)
part = img.crop((0, 120, W, H - 50))
d.rectangle([0, 120, W, H], fill=R.BLACK)
img.paste(part, (0, 170))
img.save(HERE / "01.png", "PNG")
