#!/usr/bin/env python3
"""Carrossel "Muse: 5 funcionalidades" com os personagens do post original da V4 (pedido do Adriano em 19/12/2026).

Uso (na raiz do repositório):
    python3 perfis/souadrianomuniz/render_muse.py perfis/souadrianomuniz/posts/2026-12-19_muse-5-funcionalidades

Mesma copy do original; layout e cores na identidade do perfil (fundo claro neutro, grafite, vinho #A6192E,
Playfair + Oswald) e monograma "AM" no lugar da logo. As ilustrações do Muse são recortes dos prints do post original
(assets/muse-v4/orig-NN.jpg, fora do Git). Nenhuma foto do Adriano e nenhuma imagem nova gerada.
Saída: 01.png … 09.png (1080x1350).
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter

import render_motion as R
from render_motion import W, H, M, WINE, osw, serif, tw, rich, monogram, check, blurbar

SRC = Path(__file__).resolve().parent / "assets" / "muse-v4"
INK, BODY, MUTED, LINE = (20, 20, 22), (58, 60, 66), (120, 124, 132), (222, 222, 222)
WINE_TXT = (166, 25, 46)


def bg_light():
    g = Image.linear_gradient("L").resize((W, H)).point(lambda v: 253 - v * 9 // 255)
    return Image.merge("RGB", (g, g, g))


def orig(n):
    return Image.open(SRC / f"orig-{n:02d}.jpg").convert("RGB")


def feather(im, r=36):
    m = Image.new("L", im.size, 0)
    ImageDraw.Draw(m).rectangle([r, r, im.width - r, im.height - r], fill=255)
    return m.filter(ImageFilter.GaussianBlur(r / 2))


def place(img, src, box, x, y, w=None, h=None, mode="feather", r=26):
    crop = src.crop(box)
    if w and not h:
        h = int(crop.height * w / crop.width)
    elif h and not w:
        w = int(crop.width * h / crop.height)
    crop = crop.resize((w, h), Image.LANCZOS)
    if mode == "feather":
        img.paste(crop, (x, y), feather(crop))
    else:
        m = Image.new("L", crop.size, 0)
        ImageDraw.Draw(m).rounded_rectangle([0, 0, w, h], r, fill=255)
        img.paste(crop, (x, y), m)
    return y + h


def chrome(d, idx, total, inverse=False):
    monogram(d, M, 64, inverse=inverse)
    lc = (255, 255, 255) if inverse else (200, 200, 200)
    d.line([(M + 100, 103), (W - M, 103)], fill=lc, width=2)
    f = osw(24, 500)
    c = f"{idx:02d} / {total:02d}"
    col = (255, 240, 242) if inverse else MUTED
    d.text((W - M - tw(d, c, f), 64), c, font=f, fill=col)
    d.text((M + 100, 66), "@SOUADRIANOMUNIZ", font=osw(22, 400), fill=col)


def cta(img, d, text, inverse=False, panel=False):
    y = 1218
    if panel:
        d.rectangle([0, y - 10, W, H], fill=(255, 255, 255))
    lcol = (255, 255, 255) if inverse else (205, 205, 205)
    d.line([(M, y), (W - M, y)], fill=lcol, width=2)
    d.line([(M, y), (M + 120, y)], fill=(255, 255, 255) if inverse else WINE, width=5)
    f = osw(34, 500)
    lines = text.upper().split("\n")
    ty = y + 30 if len(lines) > 1 else y + 48
    for ln in lines:
        d.text((M, ty), ln, font=f, fill=(255, 255, 255) if inverse else INK)
        ty += 46
    r = 38
    cx, cy = W - M - r, y + 70
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 255, 255) if inverse else WINE)
    ac = WINE if inverse else (255, 255, 255)
    d.line([(cx - 16, cy), (cx + 14, cy)], fill=ac, width=5)
    d.polygon([(cx + 18, cy), (cx + 4, cy - 13), (cx + 4, cy + 13)], fill=ac)


def number(d, n, y, inverse=False):
    f = serif(120, 600, italic=True)
    d.text((M - 6, y - 30), n, font=f, fill=(255, 255, 255) if inverse else WINE)
    d.line([(M, y + 118), (M + 70, y + 118)], fill=(255, 255, 255) if inverse else WINE, width=4)
    return y + 150


def title(d, text, y, size=72, col=INK, align="left"):
    f = serif(size, 650)
    for ln in text.split("\n"):
        x = (W - tw(d, ln, f)) / 2 if align == "center" else M
        d.text((x, y), ln, font=f, fill=col)
        y += int(size * 1.12)
    return y


def T(d, text, y, size=34, align="left", col=BODY, maxw=None, w_n=430, **kw):
    return rich(d, text, M, y, size, maxw or (W - 2 * M), col=col, bold=INK, align=align, w_n=w_n, w_b=700,
                kcol=(255, 255, 255), rcol=WINE_TXT, **kw)


def card(d, x0, y0, x1, y1, r=18):
    d.rounded_rectangle([x0 + 3, y0 + 6, x1 + 3, y1 + 6], r, fill=(228, 228, 228))
    d.rounded_rectangle([x0, y0, x1, y1], r, fill=(255, 255, 255), outline=(232, 232, 232), width=1)


# ---------------- slides ----------------
def s1(i, n):
    img = bg_light(); d = ImageDraw.Draw(img)
    chrome(d, i, n)
    title(d, "A gente escolheu o nosso!", 180, 70)
    y = T(d, "O Muse é o agente de IA da Meta que executa tarefas por você, conecta com seus apps e segue trabalhando mesmo com o app fechado.", 290)
    y = T(d, "Nesses primeiros dias de teste, a gente separou {{5 funcionalidades que já automatizamos}} {{aqui dentro da V4 pra te mostrar hoje.}}", y + 22)
    y = T(d, "**(Salva o post, porque a 05 é a nossa favorita.)**", y + 14, 32)
    hh = 1200 - (y + 10)
    ww = int(850 * hh / 582)
    place(img, orig(1), (110, 730, 960, 1312), (W - ww) // 2, y + 10, h=hh)
    cta(img, d, "E a primeira começa\nantes das 7h da manhã")
    return img


def s2(i, n):
    img = bg_light(); d = ImageDraw.Draw(img)
    chrome(d, i, n)
    place(img, orig(2), (400, 0, 1080, 410), 500, 112, w=580)
    d = ImageDraw.Draw(img)
    y = number(d, "01", 170)
    title(d, "V4 news", y + 20, 74)
    y = T(d, "Toda manhã, ele roda o Instagram e o TikTok do nicho dos nossos clientes **atrás do que mais bombou nas últimas 24h.**", 480)
    y = T(d, "E manda a lista no WhatsApp do time de **conteúdo antes da gente abrir o notebook.**", y + 20)
    T(d, "**Pauta quente chegando antes da concorrência perceber.**", y + 20)
    # conversa
    av = orig(2).crop((90, 955, 200, 1068)).resize((96, 96), Image.LANCZOS)
    m = Image.new("L", av.size, 0); ImageDraw.Draw(m).ellipse([0, 0, 95, 95], fill=255)
    img.paste(av, (M, 985), m)
    d.ellipse([M, 985, M + 96, 1081], outline=WINE, width=3)
    card(d, M + 112, 965, M + 680, 1088, 24)
    d.text((M + 140, 980), "Nova notícia pra pauta!", font=serif(29, 700), fill=INK)
    d.text((M + 140, 1018), "Saiu agora:", font=serif(23, 400), fill=BODY)
    blurbar(d, M + 140, 1056, 300, 12, (205, 205, 208)); blurbar(d, M + 455, 1056, 110, 12, (215, 215, 218))
    d.text((M + 600, 1054), "09:14", font=osw(20, 400), fill=MUTED)
    d.rounded_rectangle([330, 1104, 870, 1190], 24, fill=WINE)
    d.text((356, 1115), "Muito obrigado, Muse!", font=serif(28, 700), fill=(255, 255, 255))
    d.text((356, 1152), "Vou usar agora na pauta do dia.", font=serif(22, 400), fill=(250, 226, 230))
    monogram(d, 890, 1110, 76)
    cta(img, d, "E a próxima a gente usa pra\nespiar essa concorrência")
    return img


def s3(i, n):
    img = bg_light(); d = ImageDraw.Draw(img)
    chrome(d, i, n)
    y = number(d, "02", 170)
    title(d, "Resumo do perfil", y + 20, 74)
    T(d, "Toda segunda, ele olha os números do nosso Instagram e manda:", 480)
    for k, it in enumerate(["Os posts que mais performaram", "O horário com mais alcance", "O que caiu em relação à semana passada"]):
        y0 = 590 + k * 92
        card(d, M, y0, W - M - 80 if k < 2 else W - M, y0 + 72, 16)
        check(d, M + 42, y0 + 36, 20)
        d.text((M + 80, y0 + 15), it, font=serif(30, 450), fill=INK)
    T(d, "E daí surge o {{plano de ação da semana.}}", 878, 36)
    # painel escuro (sem números reais)
    px, py, pw, ph = M, 955, W - 2 * M, 235
    d.rounded_rectangle([px, py, px + pw, py + ph], 26, fill=(16, 17, 20))
    monogram(d, px + 24, py + 20, 46)
    d.text((px + 84, py + 30), "@souadrianomuniz  ·  Instagram  ·  últimos 30 dias", font=osw(20, 400), fill=(156, 163, 175))
    cw = (pw - 48) // 4
    for k in range(4):
        tx = px + 24 + k * cw
        d.rounded_rectangle([tx, py + 84, tx + cw - 14, py + 136], 10, fill=(30, 31, 36))
        blurbar(d, tx + 12, py + 96, 70, 9, (90, 94, 102)); blurbar(d, tx + 12, py + 114, 110, 10, (120, 124, 132))
    import math
    pts = [(px + 24 + u / 40 * (pw - 48), py + 210 - (u / 40 * 0.75 + 0.12 * math.sin(u / 40 * 9)) * 50) for u in range(41)]
    d.line(pts, fill=(229, 72, 94), width=4)
    d.ellipse([pts[-1][0] - 6, pts[-1][1] - 6, pts[-1][0] + 6, pts[-1][1] + 6], fill=(255, 255, 255))
    cta(img, d, "E tem uma que acabou com\na caixa de entrada lotada")
    return img


def s4(i, n):
    img = Image.new("RGB", (W, H), WINE)
    g = Image.linear_gradient("L").resize((W, H)).point(lambda v: int(v * 0.6))
    img.paste(Image.new("RGB", (W, H), (58, 4, 14)), (0, 0), g)
    # cena do Gmail na parte de baixo (sem a placa com logo)
    sc = orig(4).crop((280, 812, 1080, 1225)).resize((W, int(413 * W / 800)), Image.LANCZOS)
    top = 790
    m = Image.linear_gradient("L").resize((W, sc.height)).point(lambda v: min(255, v * 5))
    img.paste(sc, (0, top), m)
    shade = Image.linear_gradient("L").resize((W, 260)).point(lambda v: int(v * 0.85))
    img.paste(Image.new("RGB", (W, 260), (20, 2, 6)), (0, H - 260), shade)
    d = ImageDraw.Draw(img)
    chrome(d, i, n, inverse=True)
    y = number(d, "03", 170, inverse=True)
    title(d, "Caixa de entrada em dia", y + 20, 70, col=(255, 255, 255))
    w_ = (255, 255, 255)
    y = rich(d, "Ele lê os e-mails que chegam, separa o que é urgente e resume o resto em poucas linhas.", M, 470, 34, W - 2 * M, col=(250, 228, 232), bold=w_)
    y = rich(d, "Quando precisa responder, **já deixa o rascunho pronto.**", M, y + 16, 34, W - 2 * M, col=(250, 228, 232), bold=w_)
    rich(d, "**Mas nada sai sem aprovação prévia.**", M, y + 16, 36, W - 2 * M, col=w_, bold=w_)
    cta(img, d, "E a próxima cuida\nda agenda inteira", inverse=True)
    return img


def s5(i, n):
    img = bg_light(); d = ImageDraw.Draw(img)
    chrome(d, i, n)
    y = number(d, "04", 170)
    title(d, "Agenda no automático", y + 20, 72)
    y = T(d, "Alguém pediu uma reunião? **O Muse acha um horário livre na agenda** de todo mundo, manda o convite e ainda lembra a gente antes de começar.", 470)
    y = T(d, "{{Chega de 12 mensagens só pra marcar uma call.}}", y + 16, 33, w_n=650)
    place(img, orig(5), (55, 752, 1025, 1252), M, y + 14, w=W - 2 * M, mode="round")
    d = ImageDraw.Draw(img)
    cta(img, d, "E a nossa favorita foi o\npróprio Muse que construiu")
    return img


def s6(i, n):
    img = bg_light(); d = ImageDraw.Draw(img)
    chrome(d, i, n)
    y = number(d, "05", 170)
    title(d, "Spaces", y + 20, 74)
    y = T(d, "Essa veio junto com o lançamento no Brasil e se chama **Spaces.**", 470)
    y = T(d, "**Você descreve uma ferramenta** que tá faltando na sua rotina e o {{Muse constrói ela dentro do app.}}", y + 16)
    y = T(d, "A gente pediu um painel pra organizar as pautas da semana. **Ele montou.**", y + 16)
    hh = 1205 - (y + 10)
    ww = int(780 * hh / 565)
    place(img, orig(6), (140, 765, 920, 1330), (W - ww) // 2, y + 10, h=hh)
    d = ImageDraw.Draw(img)
    cta(img, d, "Agora, a pergunta que todo\nmundo faz nos comentários")
    return img


def perm(d, x, y, w, h, label, status, kind):
    card(d, x, y, x + w, y + h, 20)
    cx, cy = x + w // 2, y + 62
    col = WINE
    if kind == "mail":
        d.rounded_rectangle([cx - 36, cy - 25, cx + 36, cy + 25], 6, outline=col, width=4)
        d.line([(cx - 34, cy - 21), (cx, cy + 6), (cx + 34, cy - 21)], fill=col, width=4)
    elif kind == "cal":
        d.rounded_rectangle([cx - 34, cy - 28, cx + 34, cy + 28], 8, outline=col, width=4)
        d.line([(cx - 34, cy - 10), (cx + 34, cy - 10)], fill=col, width=4)
        for k in range(3):
            d.rectangle([cx - 21 + k * 17, cy + 3, cx - 12 + k * 17, cy + 12], fill=col)
    else:
        d.rounded_rectangle([cx - 32, cy - 32, cx + 32, cy + 32], 17, outline=col, width=4)
        d.ellipse([cx - 13, cy - 13, cx + 13, cy + 13], outline=col, width=4)
        d.ellipse([cx + 17, cy - 23, cx + 23, cy - 17], fill=col)
    f = serif(28, 650)
    d.text((cx - tw(d, label, f) / 2, y + 108), label, font=f, fill=INK)
    fs = osw(19, 500)
    sw = tw(d, status, fs) + 54
    sx, sy = cx - sw / 2, y + 152
    if status == "PERMITIDO":
        d.rounded_rectangle([sx, sy, sx + sw, sy + 38], 19, fill=WINE)
        check(d, sx + 21, sy + 19, 10, (255, 255, 255), WINE)
        d.text((sx + 38, sy + 7), status, font=fs, fill=(255, 255, 255))
    elif status == "PEDIR APROVAÇÃO":
        d.rounded_rectangle([sx, sy, sx + sw, sy + 38], 19, outline=WINE, width=2)
        d.polygon([(sx + 21, sy + 8), (sx + 30, sy + 12), (sx + 29, sy + 25), (sx + 21, sy + 31), (sx + 13, sy + 25), (sx + 12, sy + 12)], outline=WINE)
        d.text((sx + 38, sy + 7), status, font=fs, fill=WINE)
    else:
        d.rounded_rectangle([sx, sy, sx + sw, sy + 38], 19, fill=(236, 236, 238))
        d.rounded_rectangle([sx + 9, sy + 11, sx + 33, sy + 27], 8, fill=(200, 200, 204))
        d.ellipse([sx + 9, sy + 11, sx + 25, sy + 27], fill=(255, 255, 255))
        d.text((sx + 40, sy + 7), status, font=fs, fill=MUTED)


def s7(i, n):
    img = bg_light(); d = ImageDraw.Draw(img)
    chrome(d, i, n)
    title(d, "E os dados?", 170, 78)
    y = T(d, "{{A preocupação é real,}} e a gente leva a sério. Por isso, aqui a regra é simples: **o Muse só acessa o que a tarefa precisa.**", 290, 32)
    y = place(img, orig(7), (108, 492, 968, 778), M, y + 14, w=W - 2 * M, mode="round", r=30)
    d = ImageDraw.Draw(img)
    y = T(d, "A própria Meta deixa você escolher **quais apps conectar, quanto acesso dar, desconectar quando quiser** e até tirar suas conversas do treino da IA dela.", y + 18, 31)
    cw = (W - 2 * M - 40) // 3
    for k, (lab, st, kd) in enumerate([("Gmail", "PERMITIDO", "mail"), ("Agenda", "PEDIR APROVAÇÃO", "cal"), ("Instagram", "SEM ACESSO", "cam")]):
        perm(d, M + k * (cw + 20), y + 14, cw, 200, lab, st, kd)
    cta(img, d, "Mas tem um detalhe que quase\nninguém fala sobre IA no marketing")
    return img


def s8(i, n):
    img = bg_light(); d = ImageDraw.Draw(img)
    chrome(d, i, n)
    y = title(d, "No fim, a IA só acelera o", 180, 62, align="center")
    f = serif(64, 650, italic=True)
    t = "processo que você já tem!"
    d.text(((W - tw(d, t, f)) / 2, y - 6), t, font=f, fill=WINE)
    y = T(d, "Se ele funciona, você ganha tempo pra pensar no que importa.", y + 100, 32, align="center")
    y = T(d, "Se ele é ruim, você só erra mais rápido.", y + 12, 32, align="center")
    y = T(d, "[[Marketing só é marketing quando vende.]]", y + 14, 34, align="center", w_n=650)
    hh = 1200 - (y + 10)
    ww = int(560 * hh / 600)
    place(img, orig(8), (260, 705, 820, 1305), (W - ww) // 2, y + 10, h=hh)
    d = ImageDraw.Draw(img)
    cta(img, d, "Então, o seu processo\ntá pronto pra isso?")
    return img


def s9(i, n):
    img = bg_light(); d = ImageDraw.Draw(img)
    chrome(d, i, n)
    y = T(d, "**Presente** pra quem chegou até aqui", 180, 30)
    y = rich(d, "[[Comente “MUSE” aqui embaixo]] que a gente te manda no direct o código de uso da V4.", M, y + 14, 46,
             W - 2 * M, col=INK, bold=INK, lead=1.32, w_n=480, kcol=(255, 255, 255))
    hh = 1060 - (y + 20)
    ww = int(850 * hh / 582)
    place(img, orig(1), (110, 730, 960, 1312), (W - ww) // 2, y + 20, h=hh)
    d = ImageDraw.Draw(img)
    card(d, M, 1080, W - M, 1250, 22)
    rich(d, "Com ele, você ganha **1 bilhão de** [[tokens grátis]] pra colocar o Muse pra trabalhar no seu negócio.", M + 30, 1102, 34,
         W - 2 * M - 60, col=BODY, bold=INK, kcol=(255, 255, 255))
    return img


SLIDES = [s1, s2, s3, s4, s5, s6, s7, s8, s9]


def main(out):
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    for k, fn in enumerate(SLIDES, 1):
        fn(k, len(SLIDES)).save(out / f"{k:02d}.png")
        print(out / f"{k:02d}.png")


if __name__ == "__main__":
    main(sys.argv[1])
