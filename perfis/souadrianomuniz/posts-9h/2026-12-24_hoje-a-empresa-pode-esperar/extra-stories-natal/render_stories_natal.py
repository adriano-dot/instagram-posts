"""Stories de Natal sem foto, mais clima natalino (pedido do Adriano em 24/12/2026): bolas penduradas, neve, luzes
desfocadas e árvore de linhas, só nas cores dele (preto, vinho, branco). 03 = bolas penduradas; 04 = árvore."""
import sys, math, random
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2]))
import render_v2 as R
from PIL import Image, ImageDraw, ImageFilter
W, H = 1080, 1920
WINE, WHITE, SOFT = R.WINE, R.WHITE, (215, 215, 215)
WINE_L = (196, 46, 70)

def base(seed):
    random.seed(seed)
    img = Image.new("RGB", (W, H), R.BLACK)
    glow = Image.new("RGB", (W, H), (0, 0, 0)); g = ImageDraw.Draw(glow)
    for _ in range(26):  # luzes desfocadas
        x, y, r = random.randint(0, W), random.randint(int(H * 0.55), H), random.randint(25, 80)
        c = random.choice([(120, 18, 34), (90, 14, 26), (70, 60, 60)])
        g.ellipse([x - r, y - r, x + r, y + r], fill=c)
    glow = glow.filter(ImageFilter.GaussianBlur(28))
    img = Image.blend(img, glow, 0.85)
    snow = Image.new("RGBA", (W, H), (0, 0, 0, 0)); s = ImageDraw.Draw(snow)
    for _ in range(170):  # neve
        x, y, r = random.randint(0, W), random.randint(0, H), random.choice([2, 2, 3, 3, 4, 5])
        a = random.randint(60, 200)
        s.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255, a))
    snow = snow.filter(ImageFilter.GaussianBlur(0.8))
    img = img.convert("RGBA"); img.alpha_composite(snow)
    return img.convert("RGB")

def flake(d, cx, cy, r, col, w=3):
    for k in range(6):
        a = math.radians(k * 60)
        x2, y2 = cx + r * math.cos(a), cy + r * math.sin(a)
        d.line([(cx, cy), (x2, y2)], fill=col, width=w)
        for t in (0.55,):
            bx, by = cx + r * t * math.cos(a), cy + r * t * math.sin(a)
            for s_ in (-1, 1):
                b = a + s_ * math.radians(40)
                d.line([(bx, by), (bx + r * 0.3 * math.cos(b), by + r * 0.3 * math.sin(b))], fill=col, width=w)

def handle(d, end=W):
    fh = R.var(R.MONT, 26, "Medium"); hdl = "@souadrianomuniz"
    d.text((100, 250), hdl, font=fh, fill=SOFT)
    d.line([(100 + d.textlength(hdl, font=fh) + 18, 266), (end, 266)], fill=(190, 190, 190), width=2)

def message(d, x, y0, center=False):
    f1 = R.serif(160, "Regular"); fb = R.serif_i(196, "Bold Italic"); fi = R.serif_i(74, "Italic"); fs = R.serif(42, "Regular")
    def X(t, f):
        return (W - d.textlength(t, font=f)) / 2 if center else x
    d.text((X("Feliz", f1), y0), "Feliz", font=f1, fill=WHITE)
    y = y0 + 190
    R.rich_line(d, X("Natal.", fb) + 6, y, "[Natal.]", f1, fb, fib=fb)
    y += 285
    lx = (W - 110) / 2 if center else x
    d.rectangle([lx, y, lx + 110, y + 5], fill=WINE); y += 48
    d.text((X("e boas festas.", fi), y), "e boas festas.", font=fi, fill=WHITE); y += 135
    for l in ["Que a sua mesa esteja cheia", "de gente que importa."]:
        d.text((X(l, fs), y), l, font=fs, fill=SOFT); y += 60
    return y

def sign(d, center=False):
    fn = R.mont(30, "Regular"); a, b = "ADRIANO MUNIZ", "  |  GESTÃO & VENDAS"
    tw = d.textlength(a + b, font=fn); x = (W - tw) / 2 if center else 100
    yy = H - 270 if center else H - 300
    d.text((x, yy), a, font=fn, fill=WHITE)
    d.text((x + d.textlength(a, font=fn), yy), b, font=fn, fill=(160, 160, 160))

def bauble(img, cx, top, length, r, col, ring=WHITE):
    d = ImageDraw.Draw(img)
    cy = top + length + r
    d.line([(cx, top), (cx, cy - r - 14)], fill=(170, 170, 170), width=2)
    d.rectangle([cx - 14, cy - r - 18, cx + 14, cy - r + 2], fill=(150, 150, 150))
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=col)
    d.arc([cx - r * 0.62, cy - r * 0.62, cx + r * 0.62, cy + r * 0.62], 200, 260, fill=(255, 255, 255), width=6)  # brilho
    d.line([(cx - r * 0.97, cy + 4), (cx + r * 0.97, cy + 4)], fill=ring, width=3)

# 03 — bolas penduradas
img = base(3)
bauble(img, 660, 0, 300, 70, WINE)
bauble(img, 800, 0, 180, 52, (235, 235, 235), ring=WINE)
bauble(img, 930, 0, 400, 86, WINE_L)
bauble(img, 545, 0, 140, 40, (235, 235, 235), ring=WINE)
d = ImageDraw.Draw(img); handle(d, end=470)
flake(d, 150, 520, 34, WINE_L, 4)
message(d, 100, 720)
sign(d)
img.save(HERE / "03.png")

# 04 — árvore de linhas
img = base(4)
d = ImageDraw.Draw(img); handle(d)
y_end = message(d, 0, 360, center=True)
cx, top, bot = W // 2, 1215, 1545
star_r = 30
for k in range(5):  # estrela
    a = math.radians(-90 + k * 72); b = math.radians(-90 + k * 72 + 144)
    d.line([(cx + star_r * math.cos(a), top - 40 + star_r * math.sin(a)), (cx + star_r * math.cos(b), top - 40 + star_r * math.sin(b))], fill=WHITE, width=4)
rows = 7
for i in range(rows):  # galhos em zigue-zague
    y = top + (bot - top) * i / rows; y2 = top + (bot - top) * (i + 1) / rows
    w = 30 + 230 * (i + 1) / rows
    d.line([(cx, y), (cx - w, y2)], fill=WINE_L, width=5)
    d.line([(cx, y), (cx + w, y2)], fill=WINE_L, width=5)
    for s_ in (-1, 1):
        bx = cx + s_ * w * 0.8; by = y + (y2 - y) * 0.8
        d.ellipse([bx - 9, by - 9, bx + 9, by + 9], fill=WHITE if (i + (s_ > 0)) % 2 else WINE)
d.rectangle([cx - 16, bot, cx + 16, bot + 34], fill=(120, 18, 34))
sign(d, center=True)
img.save(HERE / "04.png")
