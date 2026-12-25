"""Stories de Natal mais calorosos e menos corporativos (pedido do Adriano em 24/12/2026: "veio muito corporativa").
Sem foto, sem @ e sem assinatura de cargo: vermelho quente, luzinhas douradas, neve e letra cursiva (Great Vibes / Dancing Script).
05 = fundo vermelho com varal de luzes; 06 = noite com luzes douradas desfocadas."""
import sys, math, random
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2]))
import render_v2 as R
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageChops
FD = HERE.parents[2] / "fonts"
W, H = 1080, 1920
CREAM, GOLD = (255, 246, 230), (240, 190, 95)

def gv(s): return ImageFont.truetype(str(FD / "GreatVibes-Regular.ttf"), s)
def ds(s, w=500):
    f = ImageFont.truetype(str(FD / "DancingScript[wght].ttf"), s)
    try: f.set_variation_by_axes([w])
    except Exception: pass
    return f

def radial(c_in, c_out, cx=0.5, cy=0.45):
    img = Image.new("RGB", (W, H)); px = img.load()
    small = Image.new("RGB", (108, 192)); sp = small.load()
    for y in range(192):
        for x in range(108):
            d = min(1, math.hypot((x / 108 - cx) * 1.0, (y / 192 - cy) * 0.75) / 0.75)
            sp[x, y] = tuple(int(c_in[i] * (1 - d) + c_out[i] * d) for i in range(3))
    return small.resize((W, H), Image.BICUBIC)

def snow(img, n, seed):
    random.seed(seed)
    s = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(s)
    for _ in range(n):
        x, y, r = random.randint(0, W), random.randint(0, H), random.choice([2, 3, 3, 4, 5, 6])
        d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255, random.randint(70, 210)))
    img = img.convert("RGBA"); img.alpha_composite(s.filter(ImageFilter.GaussianBlur(1))); return img.convert("RGB")

def glow_layer(points, col, r_core, r_glow):
    g = Image.new("RGB", (W, H)); d = ImageDraw.Draw(g)
    for x, y in points: d.ellipse([x - r_glow, y - r_glow, x + r_glow, y + r_glow], fill=col)
    g = g.filter(ImageFilter.GaussianBlur(r_glow * 0.8))
    c = Image.new("RGB", (W, H)); dc = ImageDraw.Draw(c)
    for x, y in points: dc.ellipse([x - r_core, y - r_core, x + r_core, y + r_core], fill=(255, 236, 190))
    return ImageChops.add(g, c)

def centered(d, y, text, f, col):
    w = d.textlength(text, font=f); d.text(((W - w) / 2, y), text, font=f, fill=col); return w

def shadow_text(img, y, text, f, col, blur=10):
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ds_ = ImageDraw.Draw(sh)
    w = ds_.textlength(text, font=f); ds_.text(((W - w) / 2 + 4, y + 6), text, font=f, fill=(0, 0, 0, 150))
    img = img.convert("RGBA"); img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(blur)))
    d = ImageDraw.Draw(img); d.text(((W - w) / 2, y), text, font=f, fill=col); return img.convert("RGB")

def message(img, y):
    img = shadow_text(img, y, "Feliz", gv(250), CREAM)
    img = shadow_text(img, y + 210, "Natal", gv(300), CREAM)
    d = ImageDraw.Draw(img)
    y2 = y + 560
    centered(d, y2, "e boas festas!", R.serif_i(70, "Italic"), GOLD)
    y2 += 140
    for l in ["Que a sua noite tenha mesa cheia,", "abraço apertado e gente", "que você ama por perto."]:
        centered(d, y2, l, R.serif(44, "Regular"), CREAM); y2 += 62
    y2 += 60
    centered(d, y2, "Com carinho, Adriano", ds(62, 600), GOLD)
    return img

# 05 — vermelho com varal de luzes
img = radial((168, 22, 40), (58, 4, 14))
pts, wire = [], []
for i in range(0, 181):
    t = i / 180; x = -40 + t * (W + 80); y = 150 + 120 * math.sin(math.pi * t) ** 1.0
    wire.append((x, y))
d = ImageDraw.Draw(img); d.line(wire, fill=(40, 20, 15), width=4)
for k in range(1, 12):
    x, y = wire[int(k * 180 / 12)]; pts.append((x, y + 26))
    d.line([(x, y), (x, y + 14)], fill=(40, 20, 15), width=4)
img = ImageChops.add(img, glow_layer(pts, (150, 95, 20), 13, 36))
wire2 = [(x, y + 0) for x, y in [( -40 + t / 180 * (W + 80), 60 + 90 * math.sin(math.pi * t / 180)) for t in range(181)]]
img = snow(img, 140, 5)
img = message(img, 560)
img.save(HERE / "05.png")

# 06 — noite com luzes douradas desfocadas
random.seed(6)
img = radial((40, 12, 18), (6, 4, 6), cy=0.5)
bok = Image.new("RGB", (W, H)); b = ImageDraw.Draw(bok)
for _ in range(60):
    x, y = random.randint(-50, W + 50), random.choice([random.randint(0, 420), random.randint(1500, H)])
    r = random.randint(20, 70); c = random.choice([(150, 100, 30), (120, 70, 20), (130, 30, 40), (160, 120, 60)])
    b.ellipse([x - r, y - r, x + r, y + r], fill=c)
img = ImageChops.add(img, bok.filter(ImageFilter.GaussianBlur(14)))
d = ImageDraw.Draw(img)
cx, cy, r = W // 2, 470, 40  # estrela dourada
pts = []
for k in range(10):
    a = math.radians(-90 + k * 36); rr = r if k % 2 == 0 else r * 0.42
    pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
glow = Image.new("RGB", (W, H)); ImageDraw.Draw(glow).polygon(pts, fill=(200, 140, 40))
img = ImageChops.add(img, glow.filter(ImageFilter.GaussianBlur(22)))
ImageDraw.Draw(img).polygon(pts, fill=GOLD)
img = snow(img, 110, 7)
img = message(img, 570)
img.save(HERE / "06.png")
