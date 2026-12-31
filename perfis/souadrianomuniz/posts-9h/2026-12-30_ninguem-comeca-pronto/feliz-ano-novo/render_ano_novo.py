"""Arte de Feliz Ano Novo 2027 (pedido do Adriano em 30/12/2026). Linha do feed: preto, Playfair, bloco vinho;
foto real dele (pasta 9h > Família, viagem-maceio-061) saindo do preto na metade de baixo. Feed 1080x1350 e story 1080x1920."""
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2]))
import render_v2 as R
from PIL import Image, ImageDraw, ImageEnhance
FOTO = HERE.parents[2] / "assets" / "fotos" / "1hqCgs-_RZozaIMqeG-px1fy8ztxwCRMW.jpg"

def arte(W, H, out, top, photo_top):
    img = Image.new("RGB", (W, H), R.BLACK)
    src = Image.open(FOTO).convert("RGB").crop((140, 520, 1200, 1400))  # casal no banco, palmeiras
    ph = src.resize((W, int(W * src.size[1] / src.size[0])), Image.LANCZOS)
    ph = ImageEnhance.Brightness(ph).enhance(0.8)
    ph = ImageEnhance.Color(ph).enhance(0.9)
    m = Image.new("L", ph.size, 255); md = ImageDraw.Draw(m)
    for yy in range(220): md.line([(0, yy), (W, yy)], fill=int(255 * yy / 220))
    img.paste(ph, (0, photo_top), m)
    d = ImageDraw.Draw(img)
    # @ no topo + linha fina (como o feed)
    fh = R.mont(26, "Medium"); hy = top - 150
    d.text((73, hy), "@souadrianomuniz", font=fh, fill=(200, 200, 200))
    tw = d.textlength("@souadrianomuniz", font=fh)
    d.line([(73 + tw + 18, hy + 17), (W, hy + 17)], fill=(150, 150, 150), width=1)
    x = 91; y = top
    f1 = R.serif(104, "SemiBold")
    d.text((x, y), "Feliz", font=f1, fill=R.WHITE); y += 104
    d.text((x, y), "Ano Novo.", font=f1, fill=R.WHITE); y += 150
    d.rectangle([x, y, x + 104, y + 4], fill=R.WINE); y += 34
    f2 = R.serif_i(150, "SemiBold Italic")
    t = "2027."; tw = d.textlength(t, font=f2)
    bb = d.textbbox((x + 18, y), t, font=f2)
    d.rectangle([x - 6, bb[1] - 14, bb[2] + 18, bb[3] + 16], fill=R.WINE)
    d.text((x + 18, y), t, font=f2, fill=R.WHITE); y = bb[3] + 60
    f3 = R.serif_i(40)
    for l in ["Obrigado por cada passo em 2026.", "Que o novo ano venha com saúde,", "família e propósito."]:
        d.text((x, y), l, font=f3, fill=(230, 230, 230)); y += 54
    img.save(HERE / out, "PNG"); print(out, y)

arte(1080, 1350, "01.png", 175, 890)
arte(1080, 1920, "story.png", 470, 1160)
