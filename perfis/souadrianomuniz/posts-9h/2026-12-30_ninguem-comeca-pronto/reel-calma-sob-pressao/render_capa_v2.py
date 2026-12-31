"""Capa v2 do Reel 'Calma sob pressão' (pedido do Adriano em 31/12/2026: "algo que combine mais", frase do próprio vídeo,
identidade visual dele). 1080x1920; texto e foto dentro da área do feed (y 285..1635).
Linha do Template A do feed: @ + linha fina, Playfair SemiBold, traço vinho, palavra-chave em Bold Italic sobre bloco vinho.
Foto: frame do vídeo (cozinheiro caminhando até o fogo enquanto a equipe olha), saindo do preto, sem a tarja e a marca d'água."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageEnhance, ImageFont
HERE = Path(__file__).resolve().parent
FD = HERE.parents[2] / "fonts"
W, H = 1080, 1920
BLACK, WHITE, WINE = (10, 10, 10), (255, 255, 255), (166, 25, 46)

def pf(size, name, italic=False):
    f = ImageFont.truetype(str(FD / ("PlayfairDisplay-Italic.ttf" if italic else "PlayfairDisplay.ttf")), size)
    f.set_variation_by_name(name); return f

img = Image.new("RGB", (W, H), BLACK)
src = Image.open(HERE / "frame-capa-v2.png").convert("RGB").crop((0, 330, 1080, 1250))
src = ImageEnhance.Brightness(src).enhance(0.78)
src = ImageEnhance.Contrast(src).enhance(1.08)
py = 905
m = Image.new("L", src.size, 255); md = ImageDraw.Draw(m)
for yy in range(260): md.line([(0, yy), (W, yy)], fill=int(255 * (yy / 260) ** 1.4))
for yy in range(src.height - 160, src.height): md.line([(0, yy), (W, yy)], fill=int(255 * (src.height - yy) / 160))
img.paste(src, (0, py), m)
d = ImageDraw.Draw(img)
# @ + linha fina (topo da área do feed)
fh = ImageFont.truetype(str(FD / "OpenSans-Variable.ttf"), 24); fh.set_variation_by_name("SemiBold")
y0 = 340
d.text((73, y0), "@souadrianomuniz", font=fh, fill=(175, 175, 175))
tw = d.textlength("@souadrianomuniz", font=fh)
d.line([(73 + tw + 16, y0 + 16), (W, y0 + 16)], fill=(120, 120, 120), width=2)
# frase
M = 91; S = 96
f = pf(S, "SemiBold"); fb = pf(int(S * 1.45), "Bold Italic", italic=True)
y = 430
for l in ["O que acontece", "quando você", "mantém a"]:
    d.text((M, y), l, font=f, fill=WHITE); y += int(S * 0.98)
y += 18
kw = "calma"
bb = d.textbbox((0, 0), kw, font=fb)
bw, bh = bb[2] - bb[0], bb[3] - bb[1]
d.rectangle([M - 14, y + bb[1] - 14, M + bw + 22, y + bb[3] + 18], fill=WINE)
d.text((M, y), kw, font=fb, fill=WHITE)
y += int(S * 1.45 * 1.0) + 6
d.text((M, y), "sob pressão?", font=f, fill=WHITE)
y += int(S * 0.98) + 36
d.rectangle([M, y, M + 104, y + 4], fill=WINE)
img.save(HERE / "capa-v2.png"); print("ok", y)
