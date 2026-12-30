"""Capa do Reel 'Calma sob pressão' (versão sem marca d'água enviada pelo Adriano) (pedido do Adriano em 30/12/2026). 1080x1920, texto na área do feed 1080x1350.
Frame do próprio vídeo (cozinha com fogo) saindo do preto na metade de baixo + Anton caixa alta, etiqueta e bloco vermelho."""
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2]))
import render_v2 as R
from PIL import Image, ImageDraw, ImageEnhance
W, H = 1080, 1920
SAFE_TOP, SAFE_BOT = 285, 1635
src = Image.open(HERE / "frame-capa.png").convert("RGB").crop((0, 327, 1080, 1340))
ph = src.resize((W, int(W * src.size[1] / src.size[0])), Image.LANCZOS)
ph = ImageEnhance.Brightness(ph).enhance(0.85)
img = Image.new("RGB", (W, H), R.BLACK); py = 900
m = Image.new("L", ph.size, 255); md = ImageDraw.Draw(m)
for yy in range(140): md.line([(0, yy), (W, yy)], fill=int(255 * yy / 140))
img.paste(ph, (0, py), m)
d = ImageDraw.Draw(img)
label = "MENTALIDADE"; title = ["QUANDO TUDO", "PEGA FOGO,", "!QUEM DECIDE?"]
sub = "Calma não é sorte. É treino."
size = 150
while True:
    f = R.anton(size)
    if max(d.textlength(l.lstrip("!"), font=f) for l in title) <= W - 220 or size < 80: break
    size -= 6
lh = int(size * 1.08); fs = R.var(R.MONT, 36, "Medium"); fl = R.var(R.MONT, 28, "Bold")
y = SAFE_TOP + 30
lw = d.textlength(label, font=fl) + 40
d.rectangle([90, y, 90 + lw, y + 52], fill=R.RED); d.text((110, y + 9), label, font=fl, fill=R.WHITE)
y += 82
for l in title:
    t = l.lstrip("!")
    if l.startswith("!"):
        tw = d.textlength(t, font=f)
        d.rectangle([80, y + int(size * 0.12), 90 + tw + 22, y + int(size * 1.12)], fill=R.RED)
        d.text((100, y), t, font=f, fill=R.WHITE)
    else:
        d.text((90, y), t, font=f, fill=R.WHITE)
    y += lh
d.text((92, y + 34), sub, font=fs, fill=(225, 225, 225))
d.text((90, 120), "@souadrianomuniz", font=R.var(R.MONT, 26, "Medium"), fill=(210, 210, 210))
img.save(HERE / "capa.png", "PNG"); print("capa.png", size)
