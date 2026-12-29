#!/usr/bin/env python3
"""Reel 01 'Farmácia em toda esquina' (29/12/2026, roteiro REEL 01 enviado pelo Adriano): takes dele (16:42–16:47) + falas
na tela + manchetes com fonte no lugar do "print da notícia".
Uso: python3 montar_reel.py <pasta_dos_videos> <saida.mp4>
Dados conferidos em 29/12: 93.850 farmácias em fev/2026 e 6.555 independentes fechadas x 5.459 abertas em 2025 (IQVIA via
Febrafar, Medicina S/A 01/06/2026); R$ 269,6 bi em 12 meses até set/2026, +10,7% (Abafarma com IQVIA, Times Brasil 04/12 e
Medicina S/A 08/12/2026). Fora do Reel: o take "as grandes redes já têm mais da metade do mercado" (o roteiro dizia quase
metade, 49,2%, e esse número não foi confirmado) e o número de aberturas falado no take (5.699; o certo é 5.459).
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
 "O mercado cresce. E mesmo assim, a loja de bairro fecha.",                                         # 0
 "Você já reparou no tanto de farmácia que existe por aí? São quase 94 mil no Brasil.",             # 1
 "O setor faturou R$ 269,6 bilhões em 12 meses...",                                                  # 2
 "...crescendo mais de 10%.",                                                                        # 3
 "Só que, em 2025, fecharam 6.555 farmácias independentes e abriram 5.459. Saldo negativo.",        # 4
 "Não falta cliente comprando remédio. Falta método...",                                             # 5
 "...método para fazer esse cliente voltar e comprar de novo.",                                      # 6
 "A grande rede ganha nos detalhes: no cadastro, na resposta rápida no WhatsApp, na oferta certa.", # 7
 "Quando ela lembra do cliente, o cliente lembra dela.",                                             # 8
 "O pequeno ganha no balcão. E perde no processo.",                                                  # 9
 "Traz para a sua empresa: quantos clientes compraram uma vez e nunca mais ouviram falar de você?", # 10
 "Mercado crescendo não salva ninguém. O mercado cresce, e mesmo assim a loja de bairro fecha.",    # 11
]
HEADS = {
 "abre": ("MANCHETE", ["O MERCADO CRESCE.", "A FARMÁCIA DE BAIRRO FECHA."], None),
 "fat": ("VAREJO FARMACÊUTICO · 12 MESES ATÉ SET/2026", ["R$ 269,6 BILHÕES", "+10,7%"], "Fonte: Abafarma, com dados da IQVIA (dez/2026)"),
 "ind": ("FARMÁCIAS INDEPENDENTES · 2025", ["6.555 FECHARAM", "5.459 ABRIRAM"], "Fonte: IQVIA, divulgado pela Febrafar"),
}
# (prefixo do arquivo, início, fim, legenda, manchete)
SEGS = [
 ("4913316d", 0.00, 4.60, 0, "abre"),
 ("9db585a5", 0.00, 8.40, 1, None),
 ("3595a688", 0.00, 5.20, 2, "fat"),
 ("47299365", 0.00, 1.95, 3, "fat"),
 ("4b9f738e", 0.00, 6.90, 4, "ind"),
 ("778818f7", 0.50, 2.15, 4, "ind"),   # "independentes" (o número de aberturas falado estava errado)
 ("778818f7", 6.60, 8.45, 4, "ind"),   # "a conta não fecha, ficou no negativo"
 ("8b50c004", 0.00, 4.45, 5, None),
 ("7f0cff90", 0.00, 4.85, 6, None),
 ("3d1aa80f", 0.00, 10.30, 7, None),
 ("3d1aa80f", 10.30, 13.10, 8, None),
 ("04b61222", 0.00, 4.90, 9, None),
 ("bf29711e", 0.00, 8.70, 10, None),
 ("6103106c", 0.00, 9.25, 11, None),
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


def overlay_png(i, text, head):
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
    if head:
        tag_t, hl, src_t = HEADS[head]
        fy = 210
        tag = osw(30, "Medium"); small = osw(32, "Regular")
        size = 96
        while True:
            big = osw(size, "Bold")
            if max(d.textlength(l, font=big) for l in hl) <= W - 180 - 60 or size <= 50: break
            size -= 4
        d.rectangle([90, fy, 90 + d.textlength(tag_t, font=tag) + 36, fy + 52], fill=RED + (255,))
        d.text((108, fy + 6), tag_t, font=tag, fill=(255, 255, 255, 255))
        step = int(size * 1.17)
        bw = max(d.textlength(l, font=big) for l in hl) + 60
        by = fy + 72; bh = len(hl) * step + 40
        d.rectangle([90, by, 90 + bw, by + bh], fill=BLACK + (235,))
        for k, l in enumerate(hl):
            d.text((120, by + 14 + k * step), l, font=big, fill=(255, 255, 255, 255))
        d.rectangle([90, by + bh, 90 + bw, by + bh + 8], fill=WINE + (255,))
        if src_t:
            sy = by + bh + 18
            d.rectangle([90, sy, 90 + d.textlength(src_t, font=small) + 36, sy + 54], fill=BLACK + (235,))
            d.text((108, sy + 6), src_t, font=small, fill=(255, 255, 255, 255))
    p = WORK / f"ov{i}_{head or 'x'}.png"; img.save(p); return p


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
