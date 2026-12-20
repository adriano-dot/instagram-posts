#!/usr/bin/env python3
"""Reels vertical (1080x1920) a partir dos PNGs de um carrossel 1080x1350.

Uso (na raiz do repositório):
    python3 perfis/souadrianomuniz/render_reel_slides.py <pasta-com-01.png...> <saida.mp4> [segundos_por_slide]

Cada slide fica centralizado; o fundo acima e abaixo continua a cor da borda do próprio slide (preto ou vinho),
com leve aproximação (Ken Burns) e transição curta de empurrar para cima entre os slides. Sem áudio
(a música entra no próprio Instagram). H.264, 30 fps.
"""
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageStat

W, H, FPS = 1080, 1920, 30
TR = 0.45  # transição


_cache = {}


def frame_base(sl):
    """Estica a primeira e a última linha do slide para cima e para baixo (sem emenda visível)."""
    key = id(sl)
    if key not in _cache:
        pad = (H - sl.height) // 2
        fr = Image.new("RGB", (W, H))
        fr.paste(sl.crop((0, 0, sl.width, 2)).resize((W, pad + 2)), (0, 0))
        fr.paste(sl.crop((0, sl.height - 2, sl.width, sl.height)).resize((W, H - pad - sl.height + 2)), (0, pad + sl.height - 2))
        _cache[key] = fr
    return _cache[key].copy()


def render(sl, t, dur):
    z = 1.0 + 0.035 * (t / dur)
    w, h = int(sl.width * z), int(sl.height * z)
    im = sl.resize((w, h), Image.BICUBIC).crop(((w - sl.width) // 2, (h - sl.height) // 2,
                                                 (w - sl.width) // 2 + sl.width, (h - sl.height) // 2 + sl.height))
    fr = frame_base(sl)
    fr.paste(im, (0, (H - sl.height) // 2))
    return fr


def ease(p):
    return 1 - (1 - p) ** 3


def main(src, out, per=5.0):
    slides = [Image.open(p).convert("RGB") for p in sorted(Path(src).glob("[0-9][0-9].png"))]
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                          "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18",
                          "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(out)], stdin=subprocess.PIPE)
    n = len(slides)
    for i, sl in enumerate(slides):
        dur = per + (1.5 if i == 0 else 0) + (1.0 if i == n - 1 else 0)
        frames = int(dur * FPS)
        for k in range(frames):
            t = k / FPS
            fr = render(sl, t, dur)
            if i < n - 1 and t > dur - TR:
                q = ease((t - (dur - TR)) / TR)
                nxt = render(slides[i + 1], 0, per)
                off = int(H * q)
                comp = Image.new("RGB", (W, H))
                comp.paste(fr, (0, -off))
                comp.paste(nxt, (0, H - off))
                fr = comp
            p.stdin.write(fr.tobytes())
    p.stdin.close()
    p.wait()
    print(out)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], float(sys.argv[3]) if len(sys.argv) > 3 else 5.0)
