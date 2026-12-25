"""Post das 18h (25/12/2026), imagem única: linha do tempo da reforma atualizada com o adiamento para 01/03/2027,
com uma ação do dono em cada fase. Fontes: comunicado conjunto RFB/CGIBS 23/12/2026 (adiamento, teste jan–fev, alíquotas
10,4% e 0,1%) e Cartilha CBS da Receita (atualização 16/12/2026: IBS 0,1% em 2027–2028; ICMS/ISS a 90/80/70/60% em
2029–2032; extintos em 2033). Uso: python3 timeline_18h.py (gera 01.png nesta pasta)."""
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2]))
import render_v2 as R
from PIL import Image, ImageDraw

img = Image.new("RGB", (R.W, R.H), R.BLACK)
d = ImageDraw.Draw(img)
fl = R.mont(26, "Bold"); x = R.M
for ch in "REFORMA TRIBUTÁRIA · ATUALIZADA":
    d.text((x, 80), ch, font=fl, fill=R.RED); x += d.textlength(ch, font=fl) + 3
ft = R.anton(76); y = 130
for ln in ["A LINHA DO TEMPO", "E O QUE O DONO FAZ", "EM CADA FASE."]:
    d.text((R.M, y), ln, font=ft, fill=R.WHITE); y += int(76 * 1.16)

steps = [
    ("JAN–FEV 2027", "Regras atuais seguem. Nota com CBS 10,4% e IBS 0,1%, só como teste.",
     "Confira se o sistema emite a nota certa."),
    ("1º MAR 2027", "CBS, IBS (0,1%) e Imposto Seletivo começam a ser cobrados. Saem PIS e Cofins.",
     "Revise preço e margem com o contador."),
    ("2029–2032", "ICMS e ISS caem para 90%, 80%, 70% e 60% das alíquotas atuais. O IBS sobe.",
     "Contrato longo: preveja o ajuste ano a ano."),
    ("2033", "ICMS e ISS deixam de existir. Ficam CBS e IBS.",
     "Acompanhe a apuração todo mês."),
]
lx = R.M + 14
top = y + 34
fd = R.anton(48); fx = R.mont(31, "Regular"); fa = R.serif_i(32, "Italic")
gap = 22
ys = []
yy = top
for date, txt, act in steps:
    ys.append(yy)
    tx = R.wrap(d, txt, fx, R.W - lx - 60 - R.M)
    ax = R.wrap(d, act, fa, R.W - lx - 110 - R.M)
    yy += 60 + 40 * len(tx) + 8 + 40 * len(ax) + gap
d.line([(lx, ys[0] + 26), (lx, ys[-1] + 26)], fill=(80, 80, 80), width=4)
for (date, txt, act), sy in zip(steps, ys):
    col = R.RED if date != "1º MAR 2027" else R.WHITE
    d.ellipse([lx - 14, sy + 12, lx + 14, sy + 40], fill=R.WINE if date == "1º MAR 2027" else R.RED, outline=R.WHITE if date == "1º MAR 2027" else None, width=4)
    tx0 = lx + 50
    d.text((tx0, sy), date, font=fd, fill=col)
    cy = sy + 66
    for ln in R.wrap(d, txt, fx, R.W - tx0 - R.M):
        d.text((tx0, cy), ln, font=fx, fill=(230, 230, 230)); cy += 40
    cy += 8
    fm = R.mont(30, "Bold")
    ay = cy + 22
    d.line([(tx0, ay), (tx0 + 28, ay)], fill=R.RED, width=4)
    d.polygon([(tx0 + 26, ay - 9), (tx0 + 38, ay), (tx0 + 26, ay + 9)], fill=R.RED)
    for ln in R.wrap(d, act, fa, R.W - tx0 - 50 - R.M):
        d.text((tx0 + 46, cy), ln, font=fa, fill=R.GREY); cy += 40
print("fim do conteúdo em y =", yy)
fs = R.mont(22, "Regular")
d.text((R.M, 1290), "Fontes: comunicado conjunto Receita Federal/Comitê Gestor do IBS (23/12/2026) e Cartilha da CBS (dez/2026).", font=fs, fill=R.GREY)
img.save(HERE / "01.png", "PNG")
print(HERE / "01.png")
