#!/usr/bin/env python3
"""Reel 'Líder que assume a parte dele' (28/12/2026): takes gravados pelo Adriano + falas na tela.
Uso: python3 montar_reel.py <pasta_dos_videos> <saida.mp4>
Cortes escolhidos pela transcrição (faster-whisper small) dos takes; usa a sequência final gravada às 13:55–13:56.
"""
import subprocess, sys, json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

SRC, OUT = Path(sys.argv[1]), Path(sys.argv[2])
WORK = OUT.parent / "_work"; WORK.mkdir(exist_ok=True)
FONT = str(Path(__file__).resolve().parents[3] / "fonts" / "Oswald.ttf")
W, H = 1080, 1920
WINE, BLACK = (166, 25, 46), (10, 10, 10)

CAPS = [
 "Você já cobrou seu time por um erro que, no fundo, era seu?",
 "Meta que ninguém entendeu. Processo que só existia na sua cabeça.",
 "Aí o resultado não vem e a culpa cai em quem executou: a sua operação, o seu time.",
 "Líder que não assume a parte dele ensina o time a esconder problema.",
 "E problema escondido vira prejuízo silencioso.",
 "Assumir não enfraquece sua autoridade. É o que constrói ela.",
 "Você conhece um líder que tem coragem de assumir a parte dele?",
 "Fala aí nos comentários.",
]
# (arquivo, início, fim, legenda)
SEGS = [
 ("874e0e1c", 0.00, 5.05, 0),
 ("21365298", 6.95, 8.95, 1),
 ("21365298", 10.60, 13.40, 1),
 ("89c691e2", 0.00, 6.45, 2),
 ("69d5bc65", 10.55, 14.25, 3),
 ("69d5bc65", 15.60, 18.25, 3),
 ("a2f84682", 0.00, 3.55, 4),
 ("a2f84682", 6.10, 9.10, 4),
 ("a2f84682", 11.70, 15.25, 5),
 ("a2f84682", 17.25, 18.85, 5),
 ("a2f84682", 24.25, 26.55, 6),
 ("a2f84682", 29.40, 32.05, 6),
 ("a2f84682", 32.35, 34.55, 7),
]

def src(tag):
    return next(SRC.glob(f"{tag}-*.mp4"))

def caption_png(i, text):
    f = ImageFont.truetype(FONT, 62); f.set_variation_by_name("SemiBold")
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    maxw = W - 2 * 90 - 60
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) <= maxw: cur = t
        else: lines.append(cur); cur = w
    lines.append(cur)
    lh = 76; padx, pady = 34, 26
    boxw = max(d.textlength(l, font=f) for l in lines) + 2 * padx
    boxh = lh * len(lines) + 2 * pady - 10
    x0 = 90; y0 = int(H * 0.74) - boxh // 2
    d.rectangle([x0, y0, x0 + boxw, y0 + boxh], fill=BLACK + (235,))
    d.rectangle([x0, y0, x0 + 12, y0 + boxh], fill=WINE + (255,))
    for k, l in enumerate(lines):
        d.text((x0 + padx, y0 + pady + k * lh - 8), l, font=f, fill=(255, 255, 255, 255))
    p = WORK / f"cap{i}.png"; img.save(p); return p

caps = [caption_png(i, t) for i, t in enumerate(CAPS)]
parts = []
for k, (tag, a, b, c) in enumerate(SEGS):
    out = WORK / f"seg{k:02d}.mp4"
    vf = (f"scale={W}:-2,crop={W}:{H}:0:(ih-{H})/2,setsar=1,fps=30[v0];[v0][1:v]overlay=0:0")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(a), "-to", str(b), "-i", str(src(tag)), "-i", str(caps[c]),
                    "-filter_complex", vf, "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p",
                    "-af", "afade=t=in:d=0.04,aresample=48000", "-c:a", "aac", "-b:a", "160k", "-ac", "2", str(out)], check=True)
    parts.append(out)
lst = WORK / "lista.txt"; lst.write_text("".join(f"file '{p.name}'\n" for p in parts))
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(lst), "-c:v", "copy",
                "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", str(OUT)], check=True)
print(OUT)
