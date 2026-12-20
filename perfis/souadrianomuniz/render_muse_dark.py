#!/usr/bin/env python3
"""Carrossel "5 usos do Muse" na linguagem e nas cores do Adriano (versão sem nenhuma referência à V4).

Uso (na raiz do repositório):
    python3 perfis/souadrianomuniz/render_muse_dark.py perfis/souadrianomuniz/posts/2026-12-19_muse-5-funcionalidades

Identidade do perfil: fundo preto, branco, vinho #A6192E (slide 04 em vinho), Playfair + Oswald, monograma "AM".
Personagens do Muse recortados dos prints que o Adriano enviou (fundo removido com rembg; logos da V4 apagadas do
notebook, moletom, caneca e caderno). Ilustrações com logo de terceiros ou fantasias de personagens conhecidos ficaram de fora.
Arquivos de apoio em assets/muse-v4/ (fora do Git). Saída: 01.png … 09.png (1080x1350).
"""
import math
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter

from render_motion import (W, H, M, WINE, WINE_D, WHITE, GREY, GREY2, CARD, osw, serif, tw, rich, monogram, chrome,
                           cta, number, title, check, blurbar, perm_card, base_bg, layer)

A = Path(__file__).resolve().parent / "assets" / "muse-v4"
PINK = (229, 72, 94)


def draw(img, fn):
    L = layer()
    fn(ImageDraw.Draw(L))
    img.alpha_composite(L)


def cut(name, h=None, w=None):
    im = Image.open(A / "cut" / name).convert("RGBA")
    if h:
        im = im.resize((int(im.width * h / im.height), h), Image.LANCZOS)
    elif w:
        im = im.resize((w, int(im.height * w / im.width)), Image.LANCZOS)
    return im


def glow(img, cx, cy, r, col=WINE, a=110):
    g = Image.new("L", (W, H), 0)
    ImageDraw.Draw(g).ellipse([cx - r, cy - r * 0.55, cx + r, cy + r * 0.55], fill=a)
    g = g.filter(ImageFilter.GaussianBlur(r / 3))
    img.paste(Image.new("RGBA", (W, H), col + (255,)), (0, 0), g)


def card_img(img, src_n, box, x, y, w, r=26):
    im = Image.open(A / f"orig-{src_n:02d}.jpg").convert("RGB").crop(box)
    im = im.resize((w, int(im.height * w / im.width)), Image.LANCZOS)
    m = Image.new("L", im.size, 0)
    ImageDraw.Draw(m).rounded_rectangle([0, 0, im.width, im.height], r, fill=255)
    img.paste(im, (x, y), m)
    return y + im.height


def B(d, text, y, size=34, **kw):
    return rich(d, text, M, y, size, W - 2 * M, **kw)


# ---------------- slides ----------------
def s1(i, n):
    img = base_bg()
    glow(img, W // 2, 1060, 520, WINE, 120)
    st = {}

    def t(d):
        chrome(d, i, n)
        y = title(d, "A IA que trabalha\nenquanto você cuida\nda empresa.", 170, 70)
        y = B(d, "O **Muse** é o agente de IA da Meta. Ele executa tarefas, conecta com os apps que você já usa e continua trabalhando mesmo com o app fechado.", y + 26, 31)
        y = B(d, "Nos primeiros dias de teste, separei [[5 usos que já fazem diferença]] na rotina de quem gere empresa.", y + 16, 31)
        st["y"] = B(d, "**(Salva. O 05 é o meu favorito.)**", y + 10, 30)
    draw(img, t)
    desk = cut("desk_clean.png", h=1200 - st["y"] - 10)
    img.alpha_composite(desk, ((W - desk.width) // 2, st["y"] + 10))
    draw(img, lambda d: cta(d, "O primeiro começa\nantes das 7h da manhã"))
    return img


def s2(i, n):
    img = base_bg()

    def t(d):
        chrome(d, i, n)
        y = number(d, "01", 170)
        title(d, "Radar da manhã", y + 20, 74)
        y = B(d, "Todo dia cedo, ele varre o que mais repercutiu no seu mercado nas últimas 24h.", 480)
        y = B(d, "E manda a lista no WhatsApp **antes de você abrir o notebook.**", y + 18)
        B(d, "[[Assunto quente na mão]] [[antes da concorrência perceber.]]", y + 22, 34, w_n=600)
        # conversa
        d.rounded_rectangle([M + 112, 940, M + 690, 1068], 26, fill=(32, 34, 38))
        d.text((M + 140, 958), "Radar do dia pronto!", font=serif(30, 700), fill=WHITE)
        d.text((M + 140, 998), "O que mais repercutiu nas últimas 24h:", font=serif(23, 400), fill=GREY2)
        blurbar(d, M + 140, 1038, 300, 12); blurbar(d, M + 460, 1038, 110, 12)
        d.text((M + 610, 1034), "06:52", font=osw(20, 400), fill=GREY)
        d.rounded_rectangle([300, 1090, 870, 1180], 26, fill=WINE_D)
        d.text((328, 1102), "Valeu, Muse!", font=serif(28, 700), fill=WHITE)
        d.text((328, 1140), "Já entra na pauta de hoje.", font=serif(23, 400), fill=(240, 220, 224))
        monogram(d, 890, 1097, 76)
    draw(img, t)
    av = Image.open(A / "orig-02.jpg").convert("RGB").crop((90, 955, 200, 1068)).resize((96, 96), Image.LANCZOS)
    m = Image.new("L", av.size, 0); ImageDraw.Draw(m).ellipse([0, 0, 95, 95], fill=255)
    img.paste(av, (M, 960), m)
    draw(img, lambda d: d.ellipse([M, 960, M + 96, 1056], outline=WINE, width=3))
    draw(img, lambda d: cta(d, "O próximo mostra o que\nos seus números estão dizendo"))
    return img


def s3(i, n):
    img = base_bg()

    def t(d):
        chrome(d, i, n)
        y = number(d, "02", 170)
        title(d, "Resumo da semana", y + 20, 74)
        B(d, "Toda segunda, ele olha os números do Instagram e entrega:", 480)
        for k, it in enumerate(["Os posts que mais performaram", "O horário com mais alcance", "O que caiu em relação à semana passada"]):
            y0 = 600 + k * 92
            d.rounded_rectangle([M, y0, W - M, y0 + 74], 16, fill=CARD, outline=(44, 46, 52), width=2)
            check(d, M + 44, y0 + 37, 20)
            d.text((M + 84, y0 + 16), it, font=serif(30, 450), fill=WHITE)
        B(d, "Daí sai o [[plano de ação da semana.]]", 890, 36)
        px, py, pw, ph = M, 975, W - 2 * M, 215
        d.rounded_rectangle([px, py, px + pw, py + ph], 22, fill=(18, 19, 22), outline=(48, 50, 56), width=2)
        monogram(d, px + 22, py + 18, 44)
        d.text((px + 80, py + 26), "@souadrianomuniz  ·  Instagram  ·  últimos 7 dias", font=osw(20, 400), fill=GREY)
        cw = (pw - 44) // 4
        for k in range(4):
            tx = px + 22 + k * cw
            d.rounded_rectangle([tx, py + 78, tx + cw - 14, py + 128], 10, fill=(30, 31, 36))
            blurbar(d, tx + 12, py + 90, 70, 9, (90, 94, 102)); blurbar(d, tx + 12, py + 108, 110, 10, (120, 124, 132))
        pts = [(px + 22 + u / 40 * (pw - 44), py + 195 - (u / 40 * 0.75 + 0.12 * math.sin(u / 40 * 9)) * 45) for u in range(41)]
        d.line(pts, fill=PINK, width=4)
        d.ellipse([pts[-1][0] - 6, pts[-1][1] - 6, pts[-1][0] + 6, pts[-1][1] + 6], fill=WHITE)
        cta(d, "E tem um que acaba com\na caixa de entrada lotada")
    draw(img, t)
    return img


def s4(i, n):
    img = base_bg(WINE)
    g = Image.linear_gradient("L").resize((W, H)).point(lambda v: int(v * 0.6))
    img.paste(Image.new("RGBA", (W, H), (58, 4, 14, 255)), (0, 0), g)
    st = {}

    def t(d):
        chrome(d, i, n, inverse=True)
        y = number(d, "03", 170, inverse=True)
        title(d, "Caixa de entrada em dia", y + 20, 70)
        c = (250, 228, 232)
        y = B(d, "Ele lê os e-mails, separa o que é urgente e resume o resto em poucas linhas.", 470, col=c)
        y = B(d, "Quando precisa responder, **deixa o rascunho pronto.**", y + 16, col=c)
        st["y"] = B(d, "**Mas nada sai sem aprovação.**", y + 16, 36, col=WHITE)
    draw(img, t)
    card_img(img, 4, (280, 830, 1080, 1215), M, st["y"] + 24, W - 2 * M)
    draw(img, lambda d: cta(d, "O próximo cuida\nda agenda inteira", inverse=True))
    return img


def s5(i, n):
    img = base_bg()

    def t(d):
        chrome(d, i, n)
        y = number(d, "04", 170)
        title(d, "Agenda no automático", y + 20, 72)
        y = B(d, "Alguém pediu reunião? **Ele encontra um horário livre** na agenda de todos, manda o convite e lembra antes de começar.", 470)
        B(d, "[[Chega de 12 mensagens pra marcar uma call.]]", y + 20, 32, w_n=600)
        cx0, cy0, cx1, cy1 = M, 840, W - M, 1185
        d.rounded_rectangle([cx0, cy0, cx1, cy1], 22, fill=CARD, outline=(44, 46, 52), width=2)
        colw = (cx1 - cx0 - 110) / 5
        for k, dd in enumerate(["SEG", "TER", "QUA", "QUI", "SEX"]):
            d.text((cx0 + 100 + k * colw + colw / 2 - 18, cy0 + 22), dd, font=osw(22, 500), fill=GREY)
        for j, hh in enumerate(["09:00", "10:00", "11:00", "14:00", "15:00"]):
            yy = cy0 + 68 + j * 54
            d.text((cx0 + 22, yy + 6), hh, font=osw(20, 400), fill=GREY)
            d.line([(cx0 + 100, yy), (cx1 - 10, yy)], fill=(40, 42, 48), width=1)
        for (a, b) in [(0, 0), (1, 1), (2, 0), (2, 3), (3, 2), (4, 1), (0, 3), (4, 4), (1, 4)]:
            x = cx0 + 100 + a * colw + 6; yy = cy0 + 72 + b * 54
            d.rounded_rectangle([x, yy, x + colw - 12, yy + 44], 8, fill=(46, 48, 54))
        x = cx0 + 100 + 3 * colw + 6; yy = cy0 + 72 + 3 * 54
        d.rounded_rectangle([x - 4, yy - 4, x + colw - 8, yy + 48], 10, fill=WINE)
        check(d, x + 22, yy + 22, 13, WHITE, WINE)
        d.text((x + 42, yy + 8), "Reunião", font=osw(22, 600), fill=WHITE)
        bx, by = W - M - 340, 770
        d.rounded_rectangle([bx, by, bx + 340, by + 54], 27, fill=WHITE)
        d.text((bx + 24, by + 11), "Lembrete: começa em 10 min", font=serif(22, 600), fill=(27, 31, 36))
        cta(d, "E o meu favorito:\nele constrói a ferramenta")
    draw(img, t)
    return img


def s6(i, n):
    img = base_bg()

    def t(d):
        chrome(d, i, n)
        y = number(d, "05", 170)
        title(d, "Spaces", y + 20, 76)
        y = B(d, "Veio junto com o lançamento no Brasil.", 470)
        y = B(d, "**Você descreve a ferramenta que está faltando** na sua rotina e [[ele constrói dentro do app.]]", y + 16)
        B(d, "Um painel de prioridades, um roteiro, um relatório. **Você pede, ele monta.**", y + 16)
        for k, (lab, ic) in enumerate([("Painel de prioridades", "doc"), ("Roteiro de vídeo", "play"), ("Relatório da semana", "bars")]):
            y0 = 860 + k * 108
            d.rounded_rectangle([M, y0, W - M, y0 + 90], 18, fill=CARD, outline=(44, 46, 52), width=2)
            ix, iy = M + 26, y0 + 21
            d.rounded_rectangle([ix, iy, ix + 48, iy + 48], 10, outline=PINK, width=3)
            if ic == "doc":
                for q in range(3):
                    d.line([(ix + 12, iy + 14 + q * 10), (ix + 36, iy + 14 + q * 10)], fill=PINK, width=3)
            elif ic == "play":
                d.polygon([(ix + 18, iy + 12), (ix + 18, iy + 36), (ix + 36, iy + 24)], fill=PINK)
            else:
                for q, hg in enumerate([12, 20, 28]):
                    d.rectangle([ix + 11 + q * 10, iy + 38 - hg, ix + 17 + q * 10, iy + 38], fill=PINK)
            d.text((M + 100, y0 + 14), lab, font=serif(28, 600), fill=WHITE)
            d.text((M + 100, y0 + 52), "Pronto" if k == 0 else "Criando…", font=osw(20, 400), fill=GREY)
            full = (W - M - 30) - (M + 420)
            d.rounded_rectangle([M + 420, y0 + 40, W - M - 30, y0 + 52], 6, fill=(44, 46, 52))
            d.rounded_rectangle([M + 420, y0 + 40, M + 420 + full * (1, 0.7, 0.45)[k], y0 + 52], 6, fill=PINK if k == 0 else WINE)
        cta(d, "Agora, a pergunta que\ntodo mundo faz")
    draw(img, t)
    return img


def s7(i, n):
    img = base_bg()
    st = {}

    def t(d):
        chrome(d, i, n)
        title(d, "E os dados?", 170, 80)
        st["y"] = B(d, "[[A preocupação é real.]] A regra é simples: **o agente só acessa o que a tarefa precisa.**", 290, 32)
    draw(img, t)
    y = card_img(img, 7, (108, 492, 968, 778), M, st["y"] + 16, W - 2 * M, 30)

    def t2(d):
        yy = B(d, "A própria Meta deixa você escolher **quais apps conectar, quanto acesso dar, desconectar quando quiser** e até tirar suas conversas do treino da IA.", y + 20, 30)
        cw = (W - 2 * M - 40) // 3
        for k, (lab, s_, kd) in enumerate([("E-mail", "PERMITIDO", "mail"), ("Agenda", "PEDIR APROVAÇÃO", "cal"), ("Instagram", "SEM ACESSO", "cam")]):
            perm_card(d, M + k * (cw + 20), yy + 12, cw, 214, lab, s_, kd)
        cta(d, "Mas tem um detalhe que\nquase ninguém fala")
    draw(img, t2)
    return img


def s8(i, n):
    img = base_bg()
    glow(img, W // 2, 1040, 380, WINE, 110)
    st = {}

    def t(d):
        chrome(d, i, n)
        f = serif(66, 640)
        d.text((M, 175), "No fim, a IA só acelera", font=f, fill=WHITE)
        fi = serif(70, 650, True)
        d.text((M, 255), "o processo que", font=fi, fill=PINK)
        d.text((M, 335), "você já tem.", font=fi, fill=PINK)
        y = B(d, "**Processo bom:** você ganha tempo pra pensar no que importa.", 455, 32)
        y = B(d, "**Processo ruim:** você só erra mais rápido.", y + 10, 32)
        st["y"] = B(d, "[[Ferramenta não substitui gestão.]]", y + 18, 38, w_n=650)
    draw(img, t)
    sh = cut("shrug.png", h=1200 - st["y"] - 20)
    img.alpha_composite(sh, ((W - sh.width) // 2, st["y"] + 20))
    draw(img, lambda d: cta(d, "Então: o seu processo\nestá pronto pra isso?"))
    return img


def s9(i, n):
    img = base_bg()
    glow(img, W // 2, 820, 460, WINE, 100)

    def t(d):
        chrome(d, i, n)
        title(d, "Qual desses você\ncolocaria pra rodar\nprimeiro?", 175, 72)
        B(d, "[[Comenta o número aqui embaixo.]]", 450, 38, w_n=650)
    draw(img, t)
    desk = cut("desk_clean.png", w=820)
    img.alpha_composite(desk, ((W - desk.width) // 2, 560))

    def t2(d):
        d.line([(M, 1150), (W - M, 1150)], fill=(255, 255, 255, 50), width=2)
        d.line([(M, 1150), (M + 120, 1150)], fill=WINE, width=5)
        B(d, "Salva este post e manda pro sócio **que ainda faz tudo na mão.**", 1172, 32)
    draw(img, t2)
    return img


SLIDES = [s1, s2, s3, s4, s5, s6, s7, s8, s9]


def main(out):
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    for k, fn in enumerate(SLIDES, 1):
        fn(k, len(SLIDES)).convert("RGB").save(out / f"{k:02d}.png")
        print(out / f"{k:02d}.png")


if __name__ == "__main__":
    main(sys.argv[1])
