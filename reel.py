#!/usr/bin/env python3
"""Gera um Reel vertical (1080x1920, MP4) a partir do slides.json de um post.

Uso: python3 reel.py posts/AAAA-MM-DD_tema/slides.json
Saída: reel.mp4 na mesma pasta (sem música: o áudio é escolhido no app na hora de postar).

- Reaproveita o render.py (mesma identidade: logo, laranja #F96500, Montserrat), sem alterar nada nele.
- Rodapé "ARRASTA PARA O LADO" não aparece no Reel (todos os quadros usam o rodapé do site).
- Cada slide 4:5 fica centralizado sobre fundo liso da cor do slide (ou a própria foto desfocada), com zoom lento,
  entrada suave e transição em fade. Tempo de cada slide proporcional à quantidade de texto.
"""
import json
import re
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageEnhance, ImageFilter

import render as R

FPS = 30
VW, VH = 1080, 1920
FADE = 0.4  # segundos de transição entre slides


def words(s):
    txt = " ".join([s.get("kicker", ""), " ".join(s.get("title", [])), s.get("body", ""), " ".join(s.get("items", []))])
    return len(re.findall(r"\w+", txt))


def duration(s, idx, total):
    d = 1.8 + 0.15 * words(s)
    if idx == 1:
        d = min(d, 3.0)
    if idx == total:
        d += 0.8
    return max(2.8, min(d, 6.0))


def backdrop(slide, spec):
    if not spec.get("photo") and spec.get("bg") in ("light", "dark"):
        return Image.new("RGB", (VW, VH), R.LIGHT if spec["bg"] == "light" else R.BLACK)
    scale = VH / slide.height
    bg = slide.resize((int(slide.width * scale), VH), Image.LANCZOS)
    left = (bg.width - VW) // 2
    bg = bg.crop((left, 0, left + VW, VH)).filter(ImageFilter.GaussianBlur(40))
    return ImageEnhance.Brightness(bg).enhance(0.55)


def frame(slide, bg, t, dur):
    """Slide com zoom lento (1.00 -> 1.04) e entrada subindo 30px nos primeiros 0,5 s."""
    p = t / dur
    z = 1.0 + 0.04 * p
    w, h = int(slide.width * z), int(slide.height * z)
    fg = slide.resize((w, h), Image.BILINEAR)
    rise = max(0.0, 1 - t / 0.5)
    y = (VH - h) // 2 + int(30 * rise * rise)
    out = bg.copy()
    out.paste(fg, ((VW - w) // 2, y))
    return out


def main(spec_path):
    spec_path = Path(spec_path)
    R.BASE_DIR = str(spec_path.parent)
    slides = json.loads(spec_path.read_text(encoding="utf-8"))["slides"]
    total = len(slides)
    imgs = [R.render_slide(s, total, total).convert("RGB") for s in slides]  # idx=total: rodapé sem "arrasta"
    bgs = [backdrop(im, s) for im, s in zip(imgs, slides)]
    durs = [duration(s, i, total) for i, s in enumerate(slides, 1)]

    out = spec_path.parent / "reel.mp4"
    cmd = ["ffmpeg", "-y", "-loglevel", "error",
           "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{VW}x{VH}", "-r", str(FPS), "-i", "-",
           "-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo",
           "-shortest", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p",
           "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", str(out)]
    ff = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    nf = int(FADE * FPS)
    for i, (im, bg, d) in enumerate(zip(imgs, bgs, durs)):
        n = int(d * FPS)
        for f in range(n):
            fr = frame(im, bg, f / FPS, d)
            if i + 1 < total and f >= n - nf:  # fade para o próximo slide
                a = (f - (n - nf) + 1) / (nf + 1)
                nxt = frame(imgs[i + 1], bgs[i + 1], 0, durs[i + 1])
                fr = Image.blend(fr, nxt, a)
            ff.stdin.write(fr.tobytes())
    ff.stdin.close()
    ff.wait()
    print(out, f"{sum(durs):.1f}s")


if __name__ == "__main__":
    main(sys.argv[1])
