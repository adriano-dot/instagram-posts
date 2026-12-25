"""Variações pessoais de Stories de Natal (pedido do Adriano em 24/12/2026: layout e copy diferentes, nada corporativo).
07 = cartão de papel com fita e laço; 08 = vermelho com frase grande "o melhor presente"; 09 = verde-noite com árvore de luzinhas."""
import sys, math, random
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from render_stories_natal2 import *   # reaproveita fontes, neve, luzes e texto (gera 05/06 de novo, sem mudar)
from PIL import Image, ImageDraw, ImageFilter, ImageChops

RED, RED_D, GREEN_D = (178, 28, 44), (120, 14, 28), (14, 44, 32)

# 07 — cartão de papel
random.seed(7)
img = Image.new("RGB", (W, H), (246, 238, 224))
noise = Image.effect_noise((W, H), 18).convert("RGB")
img = Image.blend(img, ImageChops.multiply(img, noise.point(lambda v: 200 + v // 5)), 0.35)
d = ImageDraw.Draw(img)
d.rectangle([0, 0, W, 300], fill=RED)  # fita no topo
d.rectangle([0, 300, W, 312], fill=RED_D)
bx, by = W // 2, 300  # laço
for s in (-1, 1):
    d.ellipse([bx + s * 10 - (130 if s < 0 else 0), by - 70, bx + s * 10 + (0 if s < 0 else 130), by + 50], outline=RED_D, width=10, fill=RED)
    d.polygon([(bx, by), (bx + s * 70, by + 190), (bx + s * 20, by + 175)], fill=RED)
d.ellipse([bx - 34, by - 34, bx + 34, by + 34], fill=RED_D)
ink = (120, 18, 30)
y = 640
centered(d, y, "Feliz Natal!", gv(190), ink); y += 280
for l in ["Que hoje sobre comida,", "sobre risada", "e não falte ninguém", "que você ama."]:
    centered(d, y, l, ds(74, 500), (60, 40, 35)); y += 100
y += 70
centered(d, y, "Com carinho,", ds(58, 400), (90, 70, 60)); y += 80
centered(d, y, "Adriano", gv(120), ink)
for i in range(14):  # flocos discretos
    x, yy = random.randint(60, W - 60), random.randint(420, H - 120)
    if 560 < yy < 1700 and 180 < x < 900: continue
    for k in range(3):
        a = math.radians(k * 60); r = random.randint(10, 18)
        d.line([(x - r * math.cos(a), yy - r * math.sin(a)), (x + r * math.cos(a), yy + r * math.sin(a))], fill=(200, 160, 150), width=3)
img.save(HERE / "07.png")

# 08 — vermelho, frase grande
img = radial((190, 30, 48), (96, 10, 24), cy=0.5)
img = snow(img, 120, 8)
d = ImageDraw.Draw(img)
centered(d, 330, "Feliz Natal", gv(160), CREAM)
f = R.serif(118, "Regular"); fi = R.serif_i(132, "Bold Italic")
y = 640
for l, ff in [("o melhor", f), ("presente", fi), ("é estar", f), ("junto.", fi)]:
    centered(d, y, l, ff, CREAM if ff is f else GOLD); y += 150
y += 70
for l in ["Desliga o celular, puxa uma cadeira", "e aproveita quem está do seu lado."]:
    centered(d, y, l, R.serif(42, "Regular"), CREAM); y += 60
y += 60
centered(d, y, "Boas festas! Adriano", ds(60, 600), GOLD)
img.save(HERE / "08.png")

# 09 — verde-noite com árvore de luzinhas
random.seed(9)
img = radial((26, 70, 50), (4, 14, 10), cy=0.38)
pts = []
cx, top, bot = W // 2, 300, 980
rows = 13
for i in range(rows):
    yy = top + (bot - top) * i / (rows - 1); half = 20 + 300 * i / (rows - 1)
    n = 1 + i
    for j in range(n):
        x = cx - half + (2 * half) * (j / (n - 1) if n > 1 else 0.5) + random.uniform(-10, 10)
        pts.append((x, yy + random.uniform(-8, 8)))
img = ImageChops.add(img, glow_layer(pts, (140, 95, 25), 7, 22))
d = ImageDraw.Draw(img)
s_pts = []
for k in range(10):
    a = math.radians(-90 + k * 36); rr = 42 if k % 2 == 0 else 18
    s_pts.append((cx + rr * math.cos(a), top - 70 + rr * math.sin(a)))
g = Image.new("RGB", (W, H)); ImageDraw.Draw(g).polygon(s_pts, fill=(210, 150, 50))
img = ImageChops.add(img, g.filter(ImageFilter.GaussianBlur(20)))
d = ImageDraw.Draw(img); d.polygon(s_pts, fill=GOLD)
d.rectangle([cx - 22, bot + 20, cx + 22, bot + 80], fill=(90, 50, 30))
img = snow(img, 90, 10)
d = ImageDraw.Draw(img)
y = 1150
centered(d, y, "Feliz Natal", gv(200), CREAM); y += 250
for l in ["Obrigado por estar por aqui.", "Que a sua casa esteja cheia", "de luz, de paz e de abraço."]:
    centered(d, y, l, R.serif(46, "Regular"), CREAM); y += 66
y += 50
centered(d, y, "Adriano", ds(66, 600), GOLD)
img.save(HERE / "09.png")
