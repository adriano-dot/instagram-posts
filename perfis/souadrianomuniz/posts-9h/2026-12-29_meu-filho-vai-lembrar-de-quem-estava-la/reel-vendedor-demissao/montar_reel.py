#!/usr/bin/env python3
"""Reel 'O vendedor que pediu demissão' (29/12/2026, roteiro REEL 03 enviado pelo Adriano): 15 takes dele + falas na tela
+ manchete com a fonte (FIEMG / Novo Caged) no lugar do "print da notícia" durante a fala 2.
Uso: python3 montar_reel.py <pasta_dos_videos> <saida.mp4>
Cortes pela transcrição (faster-whisper small, transcricao.json). Na fala 2 o take dizia "na parte do time comercial"
depois de "9 milhões": cortado, porque os 9,2 milhões são o total do Brasil, não só do comercial.
"""
import subprocess, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

SRC, OUT = Path(sys.argv[1]), Path(sys.argv[2])
WORK = OUT.parent / "_work"; WORK.mkdir(exist_ok=True)
FD = Path(__file__).resolve().parents[3] / "fonts"
OSWALD = str(FD / "Oswald.ttf")
W, H = 1080, 1920
WINE, BLACK, RED = (166, 25, 46), (10, 10, 10), (227, 6, 19)

CAPS = [
 "Seu vendedor não pediu demissão pelo salário. Ele pediu porque podia.",            # 0
 "Em 2025, foram 9,2 milhões de pedidos de demissão no Brasil.",                       # 1
 "Recorde, segundo o Novo Caged.",                                                      # 2
 "Isso é 36% de todos os desligamentos do ano.",                                        # 3
 "No comércio, é pior: 41% de quem saiu, saiu a pedido.",                               # 4
 "E a ocupação que mais pediu demissão foi vendedor de comércio varejista.",            # 5
 "Traduzindo: o seu melhor vendedor tem opção.",                                        # 6
 "Remuneração confusa, variável que muda toda hora, sem regra clara...",                # 7
 "Sem caminho de crescimento, ele não reclama. Ele sai.",                               # 8
 "E quando ele sai, leva junto a carteira que estava na cabeça dele.",                  # 9
 "Porque a sua empresa não tinha processo. Tinha uma pessoa.",                          # 10
 "Quantos vendedores você perdeu este ano? Responde aqui com o número.",                # 11
 "Ele não pediu demissão pelo salário. Ele pediu porque podia.",                        # 12
]
# (prefixo do arquivo, início, fim, legenda, manchete?)
SEGS = [
 ("68bcfdcf", 0.00, 3.30, 0, False),
 ("8d4d4456", 0.00, 1.94, 0, False),
 ("4ad28270", 0.00, 6.20, 1, True),
 ("8b8e68b0", 0.00, 2.70, 2, True),
 ("25f75752", 0.00, 5.00, 3, False),
 ("ca5a120f", 0.00, 4.45, 4, False),
 ("955521e1", 0.00, 1.25, 4, False),
 ("52f5e466", 0.00, 9.60, 5, False),
 ("d2e8a956", 0.00, 3.55, 6, False),
 ("8d460ec0", 0.00, 6.60, 7, False),
 ("57ecd6a2", 0.00, 6.60, 8, False),
 ("f38149f7", 0.00, 4.30, 9, False),
 ("4abf8c13", 0.62, 4.60, 10, False),
 ("1a88db63", 0.00, 4.45, 11, False),
 ("cc224596", 0.00, 10.60, 12, False),
]


def osw(size, wt="SemiBold"):
    f = ImageFont.truetype(OSWALD, size)
    try:
        f.set_variation_by_name(wt)
    except Exception:
        pass
    return f


def wrap(d, text, f, maxw):
    lines, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) <= maxw: cur = t
        else: lines.append(cur); cur = w
    lines.append(cur)
    return lines


def overlay_png(i, text, headline):
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    f = osw(62)
    lines = wrap(d, text, f, W - 2 * 90 - 60)
    lh, padx, pady = 76, 34, 26
    boxw = max(d.textlength(l, font=f) for l in lines) + 2 * padx
    boxh = lh * len(lines) + 2 * pady - 10
    x0 = 90; y0 = int(H * 0.74) - boxh // 2
    d.rectangle([x0, y0, x0 + boxw, y0 + boxh], fill=BLACK + (235,))
    d.rectangle([x0, y0, x0 + 12, y0 + boxh], fill=WINE + (255,))
    for k, l in enumerate(lines):
        d.text((x0 + padx, y0 + pady + k * lh - 8), l, font=f, fill=(255, 255, 255, 255))
    if headline:  # manchete com fonte (no lugar do print da notícia)
        fy = 210
        tag = osw(30, "Medium"); big = osw(96, "Bold"); small = osw(32, "Regular")
        d.rectangle([90, fy, 90 + d.textlength("DADO OFICIAL · 2025", font=tag) + 36, fy + 52], fill=RED + (255,))
        d.text((108, fy + 6), "DADO OFICIAL · 2025", font=tag, fill=(255, 255, 255, 255))
        hl = ["9,2 MILHÕES", "PEDIRAM DEMISSÃO"]
        bw = max(d.textlength(l, font=big) for l in hl) + 60
        by = fy + 72
        d.rectangle([90, by, 90 + bw, by + 2 * 112 + 40], fill=BLACK + (235,))
        for k, l in enumerate(hl):
            d.text((120, by + 14 + k * 112), l, font=big, fill=(255, 255, 255, 255) if k == 0 else (255, 255, 255, 255))
        d.rectangle([90, by + 2 * 112 + 40, 90 + bw, by + 2 * 112 + 48], fill=WINE + (255,))
        src_t = "Fonte: FIEMG, com dados do Novo Caged (abr/2026)"
        sy = by + 2 * 112 + 58
        d.rectangle([90, sy, 90 + d.textlength(src_t, font=small) + 36, sy + 54], fill=BLACK + (235,))
        d.text((108, sy + 6), src_t, font=small, fill=(255, 255, 255, 255))
    p = WORK / f"ov{i}{'h' if headline else ''}.png"; img.save(p); return p


def src(tag):
    return next(SRC.glob(f"{tag}-*.mp4"))


parts = []
for k, (tag, a, b, c, hl) in enumerate(SEGS):
    ov = overlay_png(c, CAPS[c], hl)
    out = WORK / f"seg{k:02d}.mp4"
    vf = f"scale={W}:-2,crop={W}:{H}:0:(ih-{H})/2,setsar=1,fps=30[v0];[v0][1:v]overlay=0:0"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(a), "-to", str(b), "-i", str(src(tag)), "-i", str(ov),
                    "-filter_complex", vf, "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p",
                    "-af", "afade=t=in:d=0.04,aresample=48000", "-c:a", "aac", "-b:a", "160k", "-ac", "2", str(out)], check=True)
    parts.append(out)
lst = WORK / "lista.txt"; lst.write_text("".join(f"file '{p.name}'\n" for p in parts))
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(lst), "-c:v", "copy",
                "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", str(OUT)], check=True)
print(OUT)
