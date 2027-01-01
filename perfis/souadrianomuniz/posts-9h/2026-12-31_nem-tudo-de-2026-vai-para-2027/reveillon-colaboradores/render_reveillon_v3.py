"""Réveillon v3 (Adriano, 31/12/2026: "use desse"): usa a arte de referência que ele mandou (astronauta V4) como base,
apaga "Almeida & Co" e a frase original (inpaint) e escreve: "Adriano Muniz" ao lado do logo V4, frase nova e
"Um abraço, Adriano Muniz"."""
from pathlib import Path
import cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont
HERE = Path(__file__).resolve().parent
FD = HERE.parents[2] / "fonts"
MONT = "/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat[wght].ttf"
src = cv2.imread(str(HERE / "base-referencia-astronauta.jpg"))
hsv = cv2.cvtColor(src, cv2.COLOR_BGR2HSV)
mask = np.zeros(src.shape[:2], np.uint8)
# frase branca
x0, y0, x1, y1 = 225, 408, 870, 492
reg = hsv[y0:y1, x0:x1]
mask[y0:y1, x0:x1] = ((reg[..., 2] > 120) & (reg[..., 1] < 90)).astype(np.uint8) * 255
# "Almeida & Co" (vermelho)
a0, b0, a1, b1 = 508, 45, 675, 84
mask[b0:b1, a0:a1] = (hsv[b0:b1, a0:a1, 2] > 60).astype(np.uint8) * 255
mask = cv2.dilate(mask, np.ones((5, 5), np.uint8), iterations=2)
out = cv2.inpaint(src, mask, 9, cv2.INPAINT_TELEA)
img = Image.fromarray(cv2.cvtColor(out, cv2.COLOR_BGR2RGB))
d = ImageDraw.Draw(img)
def mont(size, w):
    f = ImageFont.truetype(MONT, size); f.set_variation_by_name(w); return f
# nome ao lado do logo, no lugar de "Almeida & Co"
d.text((516, 64), "Adriano Muniz", font=mont(24, "Medium"), fill=(235, 30, 35), anchor="lm")
W = img.width
f = mont(31, "Medium")
d.text((W // 2, 432), "Que 2027 traga saúde, paz e muitas conquistas", font=f, fill=(255, 255, 255), anchor="mm")
d.text((W // 2, 473), "para vocês e suas famílias.", font=f, fill=(255, 255, 255), anchor="mm")
fs = ImageFont.truetype(str(FD / "DancingScript[wght].ttf"), 36); fs.set_variation_by_name("Bold")
d.text((W // 2, 518), "Um abraço, Adriano Muniz", font=fs, fill=(255, 255, 255), anchor="mm")
img.save(HERE / "reveillon-v3.png"); print(img.size)
