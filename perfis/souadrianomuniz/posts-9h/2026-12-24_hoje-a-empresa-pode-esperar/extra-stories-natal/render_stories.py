"""Stories de Feliz Natal e boas festas (pedido do Adriano em 24/12/2026), na identidade dele: preto, Playfair, vinho.
01 = só texto; 02 = com foto dele (V4, IMG-20260208-WA0029, 1f3X7q8IFzdVAXNlx7OQlF8K2R7PdpSpA) escurecida."""
import sys, math
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2]))
import render_v2 as R
from PIL import Image, ImageDraw, ImageOps, ImageFilter
W, H = 1080, 1920
SOFT = (215, 215, 215)

def star(d, cx, cy, r, col, width=3):
    for a in (0, 90, 45, 135):
        rr = r if a % 90 == 0 else r * 0.55
        dx, dy = rr * math.cos(math.radians(a)), rr * math.sin(math.radians(a))
        d.line([(cx - dx, cy - dy), (cx + dx, cy + dy)], fill=col, width=width)

def text_block(img, y0):
    d = ImageDraw.Draw(img)
    f1 = R.serif(170, "Regular"); fb = R.serif_i(200, "Bold Italic"); fi = R.serif_i(76, "Italic")
    fs = R.serif(44, "Regular"); fn = R.mont(30, "Regular")
    x = 100
    star(d, x + 8, y0 - 90, 26, R.WINE, 4)
    d.text((x, y0), "Feliz", font=f1, fill=R.WHITE)
    y = y0 + 200
    R.rich_line(d, x + 6, y, "[Natal.]", f1, fb, fib=fb)
    y += 290
    d.rectangle([x, y, x + 110, y + 5], fill=R.WINE)
    y += 50
    d.text((x, y), "e boas festas.", font=fi, fill=R.WHITE)
    return y + 140, d, fs, fn, x

def handle(d):
    fh = R.var(R.MONT, 26, "Medium"); hdl = "@souadrianomuniz"
    d.text((100, 250), hdl, font=fh, fill=SOFT)
    d.line([(100 + d.textlength(hdl, font=fh) + 18, 266), (W, 266)], fill=(190, 190, 190), width=2)

# 01 só texto
img = Image.new("RGB", (W, H), R.BLACK)
d = ImageDraw.Draw(img); handle(d)
y, d, fs, fn, x = text_block(img, 620)
for l in ["Que a sua mesa esteja cheia", "de gente que importa."]:
    d.text((x, y), l, font=fs, fill=SOFT); y += 62
d.text((x, H - 330), "ADRIANO MUNIZ", font=R.mont(30, "Regular"), fill=R.WHITE)
d.text((x + d.textlength("ADRIANO MUNIZ  ", font=R.mont(30, "Regular")), H - 330), "|  GESTÃO & VENDAS", font=R.mont(30, "Regular"), fill=(160, 160, 160))
img.save(HERE / "01.png")

# 02 com foto
ph = Image.open(HERE.parents[2] / "assets/fotos/1f3X7q8IFzdVAXNlx7OQlF8K2R7PdpSpA.jpg").convert("RGB")
ph = ImageOps.fit(ph, (W, int(W * ph.height / ph.width)), method=Image.LANCZOS)
img = Image.new("RGB", (W, H), R.BLACK)
pw = int(W * 1.0); ph = ph.resize((pw, int(pw * ph.height / ph.width)))
top = 1120 - int(ph.height * 0.17)
img.paste(ph, (0, top))
img = Image.blend(img, Image.new("RGB", (W, H), R.BLACK), 0.35)
g = Image.linear_gradient("L").resize((W, H))  # 0 topo -> 255 base
mask = g.point(lambda v: 255 if v < 112 else max(0, int(255 - (v - 112) * 8.5)))
img = Image.composite(Image.new("RGB", (W, H), R.BLACK), img, mask)
d = ImageDraw.Draw(img); handle(d)
y, d, fs, fn, x = text_block(img, 420)
img.save(HERE / "02.png")
