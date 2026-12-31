"""Arte de réveillon para o grupo dos colaboradores (pedido do Adriano em 31/12/2026: "nada corporativo, mais pessoal,
estilo réveillon, desejando feliz ano novo"). Fogos, brilhos e dourado desenhados em código (sem imagem de IA, sem foto).
Gera reveillon-1080x1350.png (grupo) e reveillon-1080x1920.png (status)."""
import math, random
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageChops
HERE = Path(__file__).resolve().parent
FD = HERE.parents[2] / "fonts"
GOLD = [(255, 236, 180), (240, 200, 110), (205, 155, 60)]

def pf(size, name, italic=False):
    f = ImageFont.truetype(str(FD / ("PlayfairDisplay-Italic.ttf" if italic else "PlayfairDisplay.ttf")), size)
    f.set_variation_by_name(name); return f
def osans(size, name="Regular"):
    f = ImageFont.truetype(str(FD / "OpenSans-Variable.ttf"), size); f.set_variation_by_name(name); return f

def background(W, H):
    bg = Image.new("RGB", (W, H))
    d = ImageDraw.Draw(bg)
    for y in range(H):  # noite: azul muito escuro no alto -> quase preto -> vinho bem fundo embaixo
        t = y / H
        c = (int(8 + 30 * t ** 2), int(10 + 4 * t), int(28 - 12 * t))
        d.line([(0, y), (W, y)], fill=c)
    return bg

def firework(layer, cx, cy, r, color, rays=64, seed=0):
    rnd = random.Random(seed); d = ImageDraw.Draw(layer)
    for i in range(rays):
        a = 2 * math.pi * i / rays + rnd.uniform(-.04, .04)
        rr = r * rnd.uniform(.75, 1.0)
        steps = 40
        for s in range(steps):
            k = s / steps
            x = cx + math.cos(a) * rr * k; y = cy + math.sin(a) * rr * k + (k ** 2) * rr * 0.18
            rad = 0.8 + 2.2 * k
            al = k ** 1.5
            col = tuple(int(c * (0.35 + 0.65 * al)) for c in color)
            if True:
                d.ellipse([x - rad, y - rad, x + rad, y + rad], fill=col)
        x = cx + math.cos(a) * rr; y = cy + math.sin(a) * rr + rr * 0.18
        d.ellipse([x - 4, y - 4, x + 4, y + 4], fill=(255, 250, 235))

def sparkles(layer, W, H, n, seed, ytop=0, ybot=None):
    rnd = random.Random(seed); d = ImageDraw.Draw(layer); ybot = ybot or H
    for _ in range(n):
        x, y = rnd.uniform(0, W), rnd.uniform(ytop, ybot); r = rnd.choice([1, 1, 1.5, 2, 3])
        c = rnd.choice(GOLD + [(255, 255, 255)])
        d.ellipse([x - r, y - r, x + r, y + r], fill=c)
        if r >= 3:
            d.line([(x - 12, y), (x + 12, y)], fill=c, width=1); d.line([(x, y - 12), (x, y + 12)], fill=c, width=1)

def bokeh(layer, W, H, n, seed, ytop, ybot):
    rnd = random.Random(seed); d = ImageDraw.Draw(layer)
    for _ in range(n):
        x, y, r = rnd.uniform(0, W), rnd.uniform(ytop, ybot), rnd.uniform(14, 46)
        c = rnd.choice(GOLD); f = rnd.uniform(.25, .55)
        d.ellipse([x - r, y - r, x + r, y + r], fill=tuple(int(v * f) for v in c))

def gold_text(img, xy, text, font, anchor="mm"):
    W, H = img.size
    m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).text(xy, text, font=font, fill=255, anchor=anchor)
    bb = m.getbbox()
    g = Image.new("RGB", (W, H)); gd = ImageDraw.Draw(g)
    for y in range(bb[1], bb[3] + 1):
        t = (y - bb[1]) / max(1, bb[3] - bb[1])
        a, b = (GOLD[0], GOLD[1]) if t < .5 else (GOLD[1], GOLD[2])
        tt = t * 2 if t < .5 else (t - .5) * 2
        gd.line([(0, y), (W, y)], fill=tuple(int(a[i] + (b[i] - a[i]) * tt) for i in range(3)))
    glow = Image.new("RGB", (W, H), (0, 0, 0)); glow.paste((150, 105, 30), mask=m.filter(ImageFilter.GaussianBlur(18)))
    img.paste(ImageChops.add(img, glow), (0, 0)); img.paste(g, (0, 0), m)

def make(W, H, out):
    img = background(W, H)
    s = H / 1350
    fw = Image.new("RGB", (W, H))
    top = (H - 1350) * .35  # no vertical, desce o conjunto
    bursts = [(W * .22, top + 200, 175, (240, 200, 110), 1), (W * .78, top + 150, 215, (255, 245, 225), 2),
              (W * .52, top + 330, 120, (225, 70, 85), 3), (W * .93, top + 420, 95, (240, 200, 110), 4),
              (W * .06, top + 430, 100, (255, 245, 225), 5)]
    for cx, cy, r, c, sd in bursts: firework(fw, cx, cy, r * (W / 1080), c, seed=sd)
    glow = fw.filter(ImageFilter.GaussianBlur(10))
    img = ImageChops.add(img, glow); img = ImageChops.add(img, fw)
    bk = Image.new("RGB", (W, H)); bokeh(bk, W, H, 28, 9, H * .78, H); img = ImageChops.add(img, bk.filter(ImageFilter.GaussianBlur(9)))
    sp = Image.new("RGB", (W, H)); sparkles(sp, W, H, 260, 7); img = ImageChops.add(img, sp)
    d = ImageDraw.Draw(img); cx = W // 2
    y = int(top + (640 if H == 1350 else 700))
    vg = Image.new('L', (W, H), 0); ImageDraw.Draw(vg).ellipse([cx - 560, y - 300, cx + 560, y + 560], fill=150)
    img = Image.composite(Image.new('RGB', (W, H), (8, 8, 18)), img, vg.filter(ImageFilter.GaussianBlur(90))); d = ImageDraw.Draw(img)
    d.text((cx, y - 150), "Feliz", font=pf(110, "Medium Italic", True), fill=(250, 246, 238), anchor="mm")
    gold_text(img, (cx, y), "Ano Novo", pf(150, "Bold"))
    d = ImageDraw.Draw(img)
    gold_text(img, (cx, y + 185), "2027", pf(230, "Black Italic", True))
    d = ImageDraw.Draw(img)
    msg = ["Obrigado por cada dia de 2026 ao meu lado.", "Que 2027 venha leve, com saúde, alegria",
           "e muitos momentos bons com quem a gente ama."]
    ty = y + 370
    for l in msg:
        d.text((cx, ty), l, font=osans(31, "Regular"), fill=(236, 230, 220), anchor="mm"); ty += 47
    d.line([(cx - 40, ty + 22), (cx + 40, ty + 22)], fill=GOLD[1], width=2)
    d.text((cx, ty + 80), "Um abraço,", font=pf(40, "Italic", True), fill=(236, 230, 220), anchor="mm")
    d.text((cx, ty + 132), "Adriano", font=pf(58, "SemiBold Italic", True), fill=GOLD[0], anchor="mm")
    img.save(HERE / out); print(out)

make(1080, 1350, "reveillon-1080x1350.png")
make(1080, 1920, "reveillon-1080x1920.png")
