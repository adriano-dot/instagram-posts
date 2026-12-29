#!/usr/bin/env python3
"""Reel 'A loja que mais cresce no Brasil não tem porta' (29/12/2026): 13 takes do Adriano (16:30–16:33) + falas na tela
+ manchete com os números do TikTok Shop (balanço divulgado pela própria plataforma em jun/2026).
Uso: python3 montar_reel.py <pasta_dos_videos> <saida.mp4>
Cortes pela transcrição (faster-whisper small, transcricao.json). Cortes: "agora" em "completou agora um ano" (o 1 ano foi em maio/2026) e "Importa," no começo do take dos 57%.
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
 "A loja que mais cresce no Brasil não tem porta.",                                       # 0
 "O TikTok Shop completou 1 ano no Brasil.",                                              # 1
 "O volume de vendas (GMV) cresceu 102 vezes em um ano.",                                 # 2
 "As vendas feitas em live cresceram 161 vezes.",                                         # 3
 "57,8% dos compradores fecham a compra depois de descobrir o produto no app.",          # 4
 "Eles não estavam procurando o produto. Foram encontrados por quem estava mostrando.",  # 5
 "Isso muda a regra do jogo. Antes, o cliente te procurava.",                             # 6
 "Agora a empresa encontra o cliente antes de ele saber que precisa do produto.",        # 7
 "Vale para varejo, serviço e até indústria. Seu próximo cliente pode estar vendo um vídeo agora.",  # 8
 "O seu vídeo... ou o do seu concorrente?",                                               # 9
 "Hoje, de onde vem a maioria dos seus clientes? Indicação, busca, conteúdo ou mídia paga?",  # 10
 "Me responde aqui nos comentários.",                                                     # 11
]
# (prefixo do arquivo, início, fim, legenda, manchete?)
SEGS = [
 ("f10db75e", 0.45, 3.50, 0, False),
 ("403ea20d", 0.00, 2.62, 1, True),   # corta o "agora" (fez 1 ano em maio/2026)
 ("403ea20d", 2.84, 4.45, 1, True),
 ("0f798d7f", 0.00, 5.60, 2, True),
 ("3ad8554d", 0.00, 3.70, 3, True),
 ("b72bea3a", 1.32, 9.45, 4, False),  # começa depois do "Importa,"
 ("45dbc95a", 0.00, 8.10, 5, False),
 ("ef764c9a", 0.00, 4.45, 6, False),
 ("69eb20ca", 0.00, 7.90, 7, False),
 ("bca9e600", 0.00, 9.40, 8, False),
 ("b61c3353", 0.00, 6.10, 9, False),
 ("9bc5156b", 0.00, 4.70, 10, False),
 ("0c4735f4", 0.00, 4.60, 10, False),
 ("cfd52eac", 0.00, 2.20, 11, False),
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
        d.rectangle([90, fy, 90 + d.textlength("TIKTOK SHOP · 1 ANO NO BRASIL", font=tag) + 36, fy + 52], fill=RED + (255,))
        d.text((108, fy + 6), "TIKTOK SHOP · 1 ANO NO BRASIL", font=tag, fill=(255, 255, 255, 255))
        hl = ["GMV 102X", "VENDA EM LIVE 161X"]
        bw = max(d.textlength(l, font=big) for l in hl) + 60
        by = fy + 72
        d.rectangle([90, by, 90 + bw, by + 2 * 112 + 40], fill=BLACK + (235,))
        for k, l in enumerate(hl):
            d.text((120, by + 14 + k * 112), l, font=big, fill=(255, 255, 255, 255) if k == 0 else (255, 255, 255, 255))
        d.rectangle([90, by + 2 * 112 + 40, 90 + bw, by + 2 * 112 + 48], fill=WINE + (255,))
        src_t = "Fonte: balanço do TikTok Shop (jun/2026), maio/25 a maio/26"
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
