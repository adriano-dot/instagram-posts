"""Feliz 2027 da Sales Elevator (01/01/2027), adaptado do render_reveillon_v2.py do perfil do Adriano:
mesma linha festiva (fogos, cidade, 2027 em letreiro, Feliz Ano Novo cursivo), na identidade laranja/preto da marca.
Base original: Réveillon v2 para o grupo dos colaboradores (Adriano, 31/12/2026: "nessa linha" das referências festivas que ele mandou:
fogos, cidade iluminada, 2027 grande com lâmpadas, "Feliz Ano Novo" em letra cursiva). Tudo desenhado em código
(sem imagem de IA, sem foto), com o vermelho/vinho da identidade dele + dourado.
Saída: reveillon-v2-1080x1350.png e reveillon-v2-1080x1920.png"""
import math, random
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageChops
HERE = Path(__file__).resolve().parent
FD = HERE.parents[1] / "perfis" / "souadrianomuniz" / "fonts"
GF = "/usr/share/fonts/truetype/google-fonts/ofl/"
MONT = GF + "montserrat/"
RED, WINE = (249, 101, 0), (194, 82, 0)  # laranja Sales Elevator no lugar do vermelho
GOLD = [(255, 238, 190), (246, 200, 100), (200, 140, 45)]


def font(path, size, var=None):
    f = ImageFont.truetype(str(path), size)
    if var:
        f.set_variation_by_name(var)
    return f


def add(img, layer, blur=0):
    if blur:
        layer = layer.filter(ImageFilter.GaussianBlur(blur))
    return ImageChops.add(img, layer)


def background(W, H):
    img = Image.new("RGB", (W, H))
    d = ImageDraw.Draw(img)
    for y in range(H):
        t = y / H
        d.line([(0, y), (W, y)], fill=(int(10 + 30 * max(0, 1 - abs(t - .6) * 2.2)), int(6 + 10 * max(0, 1 - abs(t - .6) * 2.2)), int(6 + 2 * t)))
    glow = Image.new("RGB", (W, H))
    gd = ImageDraw.Draw(glow)
    for cx in (0, W):
        gd.ellipse([cx - 300, -300, cx + 300, 260], fill=(150, 60, 0))
    return add(img, glow, 140)


def firework(W, H, cx, cy, r, col, seed):
    rnd = random.Random(seed)
    L = Image.new("RGB", (W, H))
    d = ImageDraw.Draw(L)
    rays = 90
    for i in range(rays):
        a = 2 * math.pi * i / rays + rnd.uniform(-.03, .03)
        rr = r * rnd.uniform(.55, 1.0)
        x0, y0 = cx + math.cos(a) * rr * .15, cy + math.sin(a) * rr * .15
        for s in range(14):  # rastro afinando para fora
            k0, k1 = .15 + s / 14 * .85, .15 + (s + 1) / 14 * .85
            p0 = (cx + math.cos(a) * rr * k0, cy + math.sin(a) * rr * k0 + (k0 ** 2) * rr * .12)
            p1 = (cx + math.cos(a) * rr * k1, cy + math.sin(a) * rr * k1 + (k1 ** 2) * rr * .12)
            f = .25 + .75 * k1
            d.line([p0, p1], fill=tuple(int(c * f) for c in col), width=2 if k1 < .7 else 3)
        ex = cx + math.cos(a) * rr
        ey = cy + math.sin(a) * rr + rr * .12
        d.ellipse([ex - 3, ey - 3, ex + 3, ey + 3], fill=(255, 245, 220))
        for _ in range(2):  # faíscas caindo
            sx, sy = ex + rnd.uniform(-6, 6), ey + rnd.uniform(6, 40)
            d.ellipse([sx - 1.5, sy - 1.5, sx + 1.5, sy + 1.5], fill=tuple(int(c * .6) for c in col))
    d.ellipse([cx - 10, cy - 10, cx + 10, cy + 10], fill=(255, 250, 235))
    return L


def skyline(W, H, ybase, seed):
    rnd = random.Random(seed)
    sil = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    lights = Image.new("RGB", (W, H))
    d, ld = ImageDraw.Draw(sil), ImageDraw.Draw(lights)
    x = -20
    while x < W:
        bw = rnd.randint(40, 110)
        bh = rnd.choice([rnd.randint(25, 80), rnd.randint(60, 150)])
        d.rectangle([x, ybase - bh, x + bw, ybase], fill=(12, 9, 8, 255))
        for wy in range(int(ybase - bh + 8), int(ybase - 4), 11):
            for wx in range(x + 5, x + bw - 5, 9):
                if rnd.random() < .22:
                    c = rnd.choice([(255, 196, 110), (255, 170, 80), (255, 140, 40), (255, 230, 170)])
                    ld.rectangle([wx, wy, wx + 2, wy + 4], fill=c)
        if rnd.random() < .3:
            ld.ellipse([x + bw / 2 - 4, ybase - bh - 8, x + bw / 2 + 4, ybase - bh], fill=(255, 110, 0))
        x += bw + rnd.randint(-8, 10)
    return sil, lights


def marquee(W, H, text, fnt, cx, cy):
    """Números grandes dourados com lâmpadas acesas por dentro (letreiro)."""
    m = Image.new("L", (W, H), 0)
    ImageDraw.Draw(m).text((cx, cy), text, font=fnt, fill=255, anchor="mm")
    bb = m.getbbox()
    grad = Image.new("RGB", (W, H))
    gd = ImageDraw.Draw(grad)
    for y in range(bb[1], bb[3] + 1):
        t = (y - bb[1]) / (bb[3] - bb[1])
        a, b = (GOLD[0], GOLD[1]) if t < .45 else (GOLD[1], GOLD[2])
        tt = t / .45 if t < .45 else (t - .45) / .55
        gd.line([(0, y), (W, y)], fill=tuple(int(a[i] + (b[i] - a[i]) * tt) for i in range(3)))
    edge = m.filter(ImageFilter.MaxFilter(11))
    inner = m.filter(ImageFilter.MinFilter(25))
    face = Image.new("RGB", (W, H), (120, 70, 20))
    face.paste(grad, (0, 0), m)
    darker = Image.eval(grad, lambda v: int(v * .55))
    face.paste(darker, (0, 0), inner)  # miolo mais escuro, borda dourada (letreiro)
    # lâmpadas no miolo
    bulbs = Image.new("RGB", (W, H))
    bd = ImageDraw.Draw(bulbs)
    step = 34
    px = inner.load()
    for y in range(bb[1], bb[3], step):
        for x in range(bb[0], bb[2], step):
            if px[x, y] > 128:
                bd.ellipse([x - 8, y - 8, x + 8, y + 8], fill=(255, 236, 170))
                bd.ellipse([x - 4, y - 4, x + 4, y + 4], fill=(255, 255, 240))
    return m, edge, face, bulbs, bb


def logo(d, y0):
    """Logo Sales Elevator no topo (mesmo desenho do draw_logo do render.py)."""
    sc, W = 2.0, 1080
    f1 = font(MONT + "Montserrat[wght].ttf", 34, "Black")
    f2 = font(MONT + "Montserrat[wght].ttf", 11, "SemiBold")
    tw = max(d.textlength("ELEVATOR", font=f1), d.textlength("ACELERADORA COMERCIAL", font=f2))
    x0 = (W - (38 * sc + 14 + tw)) / 2
    for pts, col in (([(5, 28), (19, 14), (33, 28), (29, 28), (19, 18), (9, 28)], (194, 82, 0)),
                     ([(5, 20), (19, 6), (33, 20), (29, 20), (19, 10), (9, 20)], (249, 101, 0))):
        d.polygon([(x0 + px * sc, y0 + py * sc) for px, py in pts], fill=col)
    tx = x0 + 38 * sc + 14
    d.text((tx, y0 + 4), "SALES", font=f1, fill=(255, 255, 255))
    d.text((tx, y0 + 36), "ELEVATOR", font=f1, fill=(249, 101, 0))
    d.text((tx + 1, y0 + 76), "ACELERADORA COMERCIAL", font=f2, fill=(190, 190, 190))


def make(W, H, out):
    img = background(W, H)
    s = H / 1350
    off = (H - 1350) * .5  # no vertical, centraliza o conjunto
    # fogos (meio da arte)
    fw = Image.new("RGB", (W, H))
    for cx, cy, r, c, sd in [(170, 790, 135, GOLD[1], 1), (905, 775, 150, (255, 120, 20), 2),
                             (470, 735, 85, (255, 120, 20), 3), (690, 845, 95, GOLD[1], 4),
                             (60, 930, 70, (255, 120, 20), 5), (1030, 950, 60, GOLD[0], 6)]:
        fw = ImageChops.add(fw, firework(W, H, cx, cy + off, r, c, sd))
    img = add(img, fw, 12)
    img = add(img, fw)
    # cidade + reflexo na água
    ybase = int(1015 + off)
    sil, lights = skyline(W, H, ybase, 11)
    img.paste(sil, (0, 0), sil)
    img = add(img, lights, 3)
    img = add(img, lights)
    water = Image.new("RGB", (W, H), (0, 0, 0))
    refl = ImageChops.add(lights, fw.crop((0, 0, W, H))).crop((0, ybase - 420, W, ybase)).transpose(Image.FLIP_TOP_BOTTOM)
    refl = refl.resize((W, 300)).filter(ImageFilter.BoxBlur(3)).resize((W, 300))
    refl = refl.filter(ImageFilter.GaussianBlur(radius=2))
    stretch = refl.resize((W // 6, 300)).resize((W, 300), Image.BILINEAR)
    water.paste(Image.eval(stretch, lambda v: int(v * .32)).filter(ImageFilter.GaussianBlur(8)), (0, ybase))
    dd = ImageDraw.Draw(img)
    dd.rectangle([0, ybase, W, H], fill=(9, 6, 5))
    img = add(img, water)
    # 2027 em letreiro, com reflexo no chão
    f27 = font(GF + "archivoblack/ArchivoBlack-Regular.ttf", 300)
    cy27 = int(1150 + off)
    m, edge, face, bulbs, bb = marquee(W, H, "2027", f27, W // 2, cy27)
    glow = Image.new("RGB", (W, H))
    glow.paste((210, 120, 30), mask=edge.filter(ImageFilter.GaussianBlur(30)))
    img = add(img, glow)
    sh = Image.new("RGB", (W, H), (60, 20, 0))
    img.paste(sh, (0, 0), edge)
    img.paste(face, (0, 0), m)
    img = add(img, bulbs, 6)
    img = add(img, bulbs)
    # reflexo do letreiro no chão
    rh = min(H - bb[3], 170)
    if rh > 20:
        part = img.crop((0, bb[3] - rh, W, bb[3])).transpose(Image.FLIP_TOP_BOTTOM)
        part = Image.eval(part.filter(ImageFilter.GaussianBlur(6)), lambda v: int(v * .3))
        fade = Image.new("L", (W, rh)); fdr = ImageDraw.Draw(fade)
        for yy in range(rh): fdr.line([(0, yy), (W, yy)], fill=int(255 * (1 - yy / rh) ** 1.5))
        base = img.crop((0, bb[3], W, bb[3] + rh))
        img.paste(Image.composite(ImageChops.lighter(base, part), base, fade), (0, bb[3]))
    # confete dourado
    rnd = random.Random(21)
    cf = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    cd = ImageDraw.Draw(cf)
    for _ in range(int(90 * s)):
        x, y = rnd.uniform(0, W), rnd.uniform(0, H * .9)
        ttop = (95 if H == 1350 else 60) + off
        if ttop + 110 < y < ttop + 600 and 70 < x < 1010:
            continue
        w, h, a = rnd.uniform(6, 14), rnd.uniform(3, 6), rnd.uniform(0, math.pi)
        pts = [(x + math.cos(a + q) * w * (1 if i % 2 == 0 else .4), y + math.sin(a + q) * h * 2) for i, q in enumerate([0, math.pi / 2, math.pi, 3 * math.pi / 2])]
        cd.polygon(pts, fill=rnd.choice(GOLD[:2] + [RED]) + (230,))
    img.paste(cf, (0, 0), cf)
    # título cursivo
    d = ImageDraw.Draw(img)
    top = (95 if H == 1350 else 60) + off
    fz = font(FD / "DancingScript[wght].ttf", 150, "Bold")
    d.text((W // 2 - 20, top + 150), "Feliz", font=fz, fill=(255, 255, 255), anchor="mm")
    tm = Image.new("L", (W, H), 0)
    fa = font(FD / "DancingScript[wght].ttf", 205, "Bold")
    ImageDraw.Draw(tm).text((W // 2 + 10, top + 305), "Ano Novo", font=fa, fill=255, anchor="mm")
    g = Image.new("RGB", (W, H))
    g.paste((140, 50, 0), mask=tm.filter(ImageFilter.GaussianBlur(20)))
    img = add(img, g)
    img.paste(Image.new("RGB", (W, H), (249, 101, 0)), (0, 0), tm)
    d = ImageDraw.Draw(img)
    # traço "pincel" sob o título
    pts = [(W // 2 - 300 + i * 12, top + 400 - math.sin(i / 50 * math.pi) * 18) for i in range(51)]
    for i in range(50):
        wdt = int(2 + 6 * math.sin(i / 50 * math.pi))
        d.line([pts[i], pts[i + 1]], fill=(249, 101, 0), width=wdt)
    for a in (-1, 1):  # risquinhos de brilho em volta do "Feliz"
        bx = W // 2 + a * 270
        for k, ang in enumerate((-40, -10, 20)):
            r0, r1 = 40, 80
            t = math.radians(ang) if a > 0 else math.radians(180 - ang)
            d.line([(bx + math.cos(t) * r0, top + 140 + math.sin(t) * r0 - 30), (bx + math.cos(t) * r1, top + 140 + math.sin(t) * r1 - 30)], fill=RED, width=5)
    msg = font(MONT + "Montserrat[wght].ttf", 36, "SemiBold")
    d.text((W // 2, top + 462), "Que 2027 traga paz, saúde e muitas conquistas", font=msg, fill=(255, 255, 255), anchor="mm")
    d.text((W // 2, top + 508), "para você, sua família e o seu time.", font=msg, fill=(255, 255, 255), anchor="mm")
    d.text((W // 2, top + 566), "EQUIPE SALES ELEVATOR", font=font(MONT + "Montserrat[wght].ttf", 26, "ExtraBold"), fill=RED, anchor="mm")
    logo(d, 40 if H == 1350 else 170 + 0)
    img.save(HERE / out)
    print(out)


make(1080, 1350, "feliz-2027-1080x1350.png")
make(1080, 1920, "feliz-2027-1080x1920.png")
