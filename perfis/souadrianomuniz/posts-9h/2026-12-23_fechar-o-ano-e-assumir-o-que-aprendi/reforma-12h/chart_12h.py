"""Slide 06 do post das 12h (23/12/2026): gráfico de barras ICMS/ISS em % das alíquotas atuais.
Fonte: Cartilha CBS da Receita (atualização 16/12/2026) e Secom 26/11/2026. Roda depois do render_v2.py e sobrescreve 06.png."""
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2]))
import render_v2 as R
from PIL import Image, ImageDraw

img = Image.new("RGB", (R.W, R.H), R.BLACK)
d = ImageDraw.Draw(img)
fc = R.mont(28, "Regular"); c = "06/07"
d.text((R.W - R.M - d.textlength(c, font=fc), 70), c, font=fc, fill=R.GREY)
fl = R.mont(30, "Bold"); x = R.M
for ch in "05 · FICA, POR ENQUANTO":
    d.text((x, 170), ch, font=fl, fill=R.RED); x += d.textlength(ch, font=fl) + 3
ft = R.anton(92); y = 230
for ln in ["ICMS E ISS SAEM", "AOS POUCOS ATÉ 2033."]:
    d.text((R.M, y), ln, font=ft, fill=R.WHITE); y += int(92 * 1.18)
fx = R.mont(40, "Light")
d.text((R.M, y + 10), "Quanto deles fica, em % das alíquotas atuais:", font=fx, fill=R.WHITE)
data = [("2028", 100), ("2029", 90), ("2030", 80), ("2031", 70), ("2032", 60), ("2033", 0)]
base, top = 1190, 600
bw, gap = 118, 36
x0 = R.M + 10
fv, fy = R.anton(54), R.mont(34, "Regular")
d.line([(R.M, base), (R.W - R.M, base)], fill=(70, 70, 70), width=3)
for i, (yr, v) in enumerate(data):
    bx = x0 + i * (bw + gap)
    h = (base - top) * v / 100
    col = R.RED if yr != "2033" else R.WINE
    if v:
        d.rectangle([bx, base - h, bx + bw, base], fill=col)
    lbl = f"{v}%" if v else "0"
    lw = d.textlength(lbl, font=fv)
    d.text((bx + (bw - lw) / 2, base - h - 72), lbl, font=fv, fill=R.WHITE)
    yw = d.textlength(yr, font=fy)
    d.text((bx + (bw - yw) / 2, base + 18), yr, font=fy, fill=R.GREY)
fs = R.mont(24, "Regular")
d.text((R.M, 1272), "Fonte: Receita Federal, Cartilha da CBS (dez/2026). Em 2033, só IBS e CBS.", font=fs, fill=R.GREY)
img.save(HERE / "06.png", "PNG")
print(HERE / "06.png")
