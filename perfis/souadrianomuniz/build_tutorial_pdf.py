#!/usr/bin/env python3
"""PDF do tutorial "Muse na prática: 5 usos" na identidade do Adriano (preto, vinho #A6192E, Playfair + Oswald, monograma AM).

Uso (na raiz do repositório):
    python3 perfis/souadrianomuniz/build_tutorial_pdf.py <saida.pdf>

Páginas 4:5 (540x675 pt) para ler no celular. Texto real (selecionável): os comandos podem ser copiados do PDF.
Ilustrações do Muse recortadas dos prints do post (assets/muse-v4/cut, fora do Git), sem logos da V4.
"""
import sys
from pathlib import Path

from reportlab.lib.colors import Color, HexColor
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.fonts import addMapping
from reportlab.pdfgen import canvas
from reportlab.platypus import Paragraph

HERE = Path(__file__).resolve().parent
FS = HERE / "fonts" / "static"
CUT = HERE / "assets" / "muse-v4" / "cut"
for n in ["PF-Regular", "PF-SemiBold", "PF-Bold", "PF-Italic", "PF-SemiBoldItalic", "OS-Regular", "OS-Medium", "OS-SemiBold"]:
    pdfmetrics.registerFont(TTFont(n, str(FS / f"{n}.ttf")))
addMapping("PF-Regular", 0, 0, "PF-Regular")
addMapping("PF-Regular", 1, 0, "PF-Bold")
addMapping("PF-Regular", 0, 1, "PF-Italic")
addMapping("PF-Regular", 1, 1, "PF-SemiBoldItalic")

PW, PH = 540, 675
M = 42
BLACK, WINE, WINE_D = HexColor("#0A0A0A"), HexColor("#A6192E"), HexColor("#5A0A17")
PINK, GREY, LIGHT, PAPER, INK = HexColor("#E5485E"), HexColor("#9CA3AF"), HexColor("#D1D5DB"), HexColor("#F5F3EF"), HexColor("#1B1F24")
WHITE = HexColor("#FFFFFF")

BODY = ParagraphStyle("b", fontName="PF-Regular", fontSize=13.5, leading=20, textColor=LIGHT)
BODY_S = ParagraphStyle("bs", parent=BODY, fontSize=12, leading=17.5)
LIST = ParagraphStyle("l", parent=BODY, leftIndent=22, firstLineIndent=0)
PROMPT = ParagraphStyle("p", fontName="PF-Regular", fontSize=13, leading=19, textColor=INK)

TOTAL = 11


def P(c, text, x, y_top, w, style=BODY):
    """Desenha um parágrafo com topo em y_top; devolve o y de baixo."""
    p = Paragraph(text, style)
    _, h = p.wrap(w, 10000)
    p.drawOn(c, x, y_top - h)
    return y_top - h


def b(t):
    return f"<font color='#FFFFFF'><b>{t}</b></font>"


def hl(t):
    return f"<font color='#E5485E'><b>{t}</b></font>"


def bg(c, color=BLACK, glow=None):
    c.setFillColor(color)
    c.rect(0, 0, PW, PH, stroke=0, fill=1)
    if glow:
        gx, gy, r = glow
        for k in range(22, 0, -1):
            a = 0.018
            c.setFillColor(Color(166 / 255, 25 / 255, 46 / 255, alpha=a))
            c.ellipse(gx - r * k / 22, gy - r * 0.55 * k / 22, gx + r * k / 22, gy + r * 0.55 * k / 22, stroke=0, fill=1)


def monogram(c, x, y, s=34, inverse=False):
    c.setFillColor(WHITE if inverse else WINE)
    c.roundRect(x, y, s, s, 6, stroke=0, fill=1)
    c.setFillColor(WINE if inverse else WHITE)
    c.setFont("PF-SemiBoldItalic", s * 0.5)
    c.drawCentredString(x + s / 2, y + s * 0.3, "AM")


def header(c, n, inverse=False):
    y = PH - 34 - 34
    monogram(c, M, y, inverse=inverse)
    col = WHITE if inverse else GREY
    c.setFillColor(col)
    c.setFont("OS-Regular", 9.5)
    c.drawString(M + 46, y + 22, "@SOUADRIANOMUNIZ")
    c.drawRightString(PW - M, y + 22, f"{n:02d} / {TOTAL:02d}")
    c.setStrokeColor(Color(1, 1, 1, alpha=0.35 if inverse else 0.22))
    c.setLineWidth(0.8)
    c.line(M + 46, y + 16, PW - M, y + 16)


def footer(c, text="TUTORIAL · MUSE NA PRÁTICA", inverse=False):
    c.setStrokeColor(Color(1, 1, 1, alpha=0.3 if inverse else 0.2))
    c.setLineWidth(0.8)
    c.line(M, 46, PW - M, 46)
    c.setStrokeColor(WHITE if inverse else WINE)
    c.setLineWidth(2.5)
    c.line(M, 46, M + 52, 46)
    c.setFillColor(WHITE if inverse else GREY)
    c.setFont("OS-Medium", 9)
    c.drawString(M, 28, text)
    c.drawRightString(PW - M, 28, "ADRIANO MUNIZ | GESTÃO & VENDAS")


def kicker(c, t, y, col=PINK):
    c.setFillColor(col)
    c.setFont("OS-SemiBold", 10.5)
    c.drawString(M, y, t.upper())
    return y - 10


def title(c, t, y, size=30, col=WHITE, font="PF-Bold"):
    c.setFillColor(col)
    c.setFont(font, size)
    for ln in t.split("\n"):
        c.drawString(M, y - size, ln)
        y -= size * 1.13
    return y


def number(c, n, y, col=PINK):
    c.setFillColor(col)
    c.setFont("PF-SemiBoldItalic", 58)
    c.drawString(M - 3, y - 52, n)
    c.setStrokeColor(WINE if col == PINK else WHITE)
    c.setLineWidth(2)
    c.line(M, y - 66, M + 34, y - 66)
    return y - 80


def prompt_box(c, text, y_top, w=PW - 2 * M):
    p = Paragraph(text, PROMPT)
    _, h = p.wrap(w - 36, 10000)
    box_h = h + 46
    c.setFillColor(PAPER)
    c.roundRect(M, y_top - box_h, w, box_h, 10, stroke=0, fill=1)
    c.setFillColor(WINE)
    c.roundRect(M, y_top - box_h, 5, box_h, 2.5, stroke=0, fill=1)
    c.setFont("OS-SemiBold", 9)
    c.drawString(M + 18, y_top - 20, "COMANDO PARA COPIAR")
    p.drawOn(c, M + 18, y_top - 30 - h)
    return y_top - box_h


def img(c, name, x, y, w=None, h=None, round_=None):
    from reportlab.lib.utils import ImageReader
    ir = ImageReader(str(CUT / name))
    iw, ih = ir.getSize()
    if w and not h:
        h = w * ih / iw
    elif h and not w:
        w = h * iw / ih
    if round_:
        c.saveState()
        pth = c.beginPath()
        pth.roundRect(x, y, w, h, round_)
        c.clipPath(pth, stroke=0, fill=0)
        c.drawImage(ir, x, y, w, h, mask="auto")
        c.restoreState()
    else:
        c.drawImage(ir, x, y, w, h, mask="auto")
    return w, h


def bracket(t):
    import re
    return re.sub(r"\[([^\]]+)\]", lambda m: f"<font color='#A6192E'><b>[{m.group(1)}]</b></font>", t)


# ---------------- páginas ----------------
def p_cover(c):
    bg(c, glow=(PW / 2, 170, 330))
    header(c, 1)
    y = kicker(c, "Tutorial gratuito", PH - 120)
    c.setFillColor(WHITE); c.setFont("PF-Bold", 44)
    c.drawString(M, PH - 182, "Muse na prática")
    c.setFillColor(PINK); c.setFont("PF-SemiBoldItalic", 30)
    c.drawString(M, PH - 222, "os 5 usos, passo a passo")
    P(c, "Como ativar o agente de IA da Meta e colocar ele pra trabalhar na rotina de quem gere empresa. "
         "Com os comandos prontos pra copiar e colar.", M, PH - 246, PW - 2 * M - 40, BODY)
    img(c, "desk_clean.png", (PW - 400) / 2, 70, w=400)
    footer(c)


def p_inicio(c):
    bg(c)
    header(c, 2)
    y = kicker(c, "Passo 1", PH - 112)
    y = title(c, "Antes de começar", y - 6)
    y = P(c, f"O Muse chegou ao Brasil em 3 de dezembro de 2026, em português e {b('gratuito para a maioria dos usos do dia a dia')}. "
             "Precisa ter 18 anos ou mais.", M, y - 14, PW - 2 * M)
    steps = [
        f"{b('Baixe o app Muse')} (iOS ou Android) ou abra {b('muse.ai')} no navegador. Também dá para criar o seu Muse pelo WhatsApp, Messenger ou Facebook, tocando no ícone do Muse.",
        f"{b('Entre com a sua conta da Meta')} e faça o cadastro.",
        f"{b('Teste com um pedido simples:')} “Me ajude a organizar as prioridades da minha semana”.",
        f"Tarefas mais longas {b('continuam rodando com o app fechado')}. Quando algo muda ou precisa de aprovação, ele te avisa.",
    ]
    y -= 18
    for i, s in enumerate(steps, 1):
        c.setFillColor(WINE); c.circle(M + 10, y - 9, 10, stroke=0, fill=1)
        c.setFillColor(WHITE); c.setFont("OS-SemiBold", 11); c.drawCentredString(M + 10, y - 13, str(i))
        y = P(c, s, M + 30, y, PW - 2 * M - 30) - 14
    img(c, "avatar.jpg", PW - M - 64, 70, w=64, round_=32)
    c.setStrokeColor(WINE); c.setLineWidth(2); c.circle(PW - M - 32, 70 + 32.9, 32, stroke=1, fill=0)
    footer(c)


def p_conectar(c):
    bg(c)
    header(c, 3)
    y = kicker(c, "Passo 2", PH - 112)
    y = title(c, "Conecte seus apps\ne defina os limites", y - 6)
    y = P(c, f"O Muse só trabalha com o que você conecta e {b('pede aprovação antes de ações sensíveis')}, como enviar um e-mail ou fazer uma compra.", M, y - 14, PW - 2 * M)
    y = P(c, "Nas configurações do app, abra a lista de serviços conectados (conectores) e veja quais estão disponíveis na sua conta. "
             "Conecte só o que os usos precisam: e-mail, agenda e Instagram.", M, y - 12, PW - 2 * M)
    y -= 20
    c.setFillColor(PINK); c.setFont("OS-SemiBold", 10.5); c.drawString(M, y, "ACESSO QUE EU SUGIRO PARA COMEÇAR"); y -= 12
    rows = [("E-mail", "Ler e rascunhar. Enviar só com aprovação."), ("Agenda", "Pedir aprovação antes de marcar."), ("Instagram", "Ler os números. Nada de publicar.")]
    for lab, txt in rows:
        c.setFillColor(HexColor("#18191C")); c.setStrokeColor(HexColor("#2C2E34"))
        c.roundRect(M, y - 46, PW - 2 * M, 40, 8, stroke=1, fill=1)
        c.setFillColor(WHITE); c.setFont("PF-Bold", 13); c.drawString(M + 16, y - 31, lab)
        c.setFillColor(LIGHT); c.setFont("PF-Regular", 12); c.drawString(M + 120, y - 31, txt)
        y -= 50
    P(c, "Se um app ainda não aparecer pra você, o uso que depende dele fica para depois. A lista de parceiros cresce aos poucos.", M, y - 10, PW - 2 * M, BODY_S)
    footer(c)


USES = [
    ("01", "Radar da manhã", "Todo dia cedo, a lista do que mais repercutiu no seu mercado, antes de você abrir o notebook.",
     "Todo dia às 7h, pesquise o que mais repercutiu nas últimas 24 horas sobre [seu mercado ou nicho] no Instagram e no TikTok. Me mande os 5 assuntos mais fortes, com uma linha sobre cada um e o link.",
     "Se a tarefa diária não ficar agendada na sua conta, mande o mesmo pedido de manhã, sem o “todo dia às 7h”.", None),
    ("02", "Resumo da semana", "Os números do Instagram virando plano de ação.",
     "Toda segunda de manhã, analise os números do meu Instagram na última semana: os posts com melhor desempenho, o horário com mais alcance e o que caiu em relação à semana anterior. Termine com 3 ações para esta semana.",
     "Use as 3 ações como pauta da sua primeira reunião da semana.", None),
    ("03", "Caixa de entrada em dia", "O urgente separado, o resto resumido e as respostas em rascunho.",
     "Leia os e-mails que chegaram hoje. Separe o que é urgente, resuma o resto em até 5 linhas e deixe um rascunho de resposta para cada e-mail urgente. Não envie nada sem a minha aprovação.",
     "Mantenha o “não envie nada sem a minha aprovação”. Quem responde é você.", "gmail.jpg"),
    ("04", "Agenda no automático", "Chega de 12 mensagens para marcar uma call.",
     "Encontre um horário livre de 30 minutos na próxima semana para uma reunião com [nome e e-mail]. Me mostre as opções, envie o convite depois que eu aprovar e me lembre 10 minutos antes de começar.",
     "Diga a duração e o período que funciona pra você. Quanto mais claro o pedido, menos idas e vindas.", None),
    ("05", "Spaces: a ferramenta sob medida", "Você descreve a ferramenta que está faltando e o Muse monta dentro do app. O espaço fica salvo e você abre quando quiser.",
     "Crie um espaço com o painel das minhas prioridades da semana: colunas A fazer, Fazendo e Feito, com responsável e prazo em cada item. Toda sexta, me mostre o que ficou parado.",
     "Depois de criado, ajuste pedindo no chat: “adicione uma coluna”, “destaque o que está atrasado”.", None),
]


CARDC, LINEC = HexColor("#18191C"), HexColor("#2C2E34")


def bar(c, x, y, w, h=6, col=HexColor("#464A52")):
    c.setFillColor(col); c.roundRect(x, y, w, h, h / 2, stroke=0, fill=1)


def mock(c, num, top, bottom):
    """Ilustração desenhada para cada uso, na área livre entre top e bottom."""
    H = top - bottom
    if H < 120:
        return
    cy = bottom + H / 2
    if num == "01":
        y0 = cy + 30
        img(c, "avatar.jpg", M, y0 - 4, w=48, round_=24)
        c.setStrokeColor(WINE); c.setLineWidth(1.5); c.circle(M + 24, y0 + 20.7, 24, stroke=1, fill=0)
        c.setFillColor(HexColor("#202226")); c.roundRect(M + 60, y0 - 18, 300, 66, 14, stroke=0, fill=1)
        c.setFillColor(WHITE); c.setFont("PF-Bold", 14); c.drawString(M + 76, y0 + 26, "Radar do dia pronto!")
        c.setFillColor(LIGHT); c.setFont("PF-Regular", 11); c.drawString(M + 76, y0 + 9, "O que mais repercutiu nas últimas 24h:")
        bar(c, M + 76, y0 - 6, 150); bar(c, M + 236, y0 - 6, 60)
        c.setFillColor(GREY); c.setFont("OS-Regular", 9); c.drawRightString(M + 350, y0 - 10, "06:52")
        y1 = y0 - 76
        c.setFillColor(WINE_D); c.roundRect(PW - M - 50 - 290, y1, 280, 48, 14, stroke=0, fill=1)
        c.setFillColor(WHITE); c.setFont("PF-Bold", 13); c.drawString(PW - M - 324, y1 + 28, "Valeu, Muse!")
        c.setFillColor(HexColor("#F0DCE0")); c.setFont("PF-Regular", 11); c.drawString(PW - M - 324, y1 + 11, "Já entra na pauta de hoje.")
        monogram(c, PW - M - 38, y1 + 6, 38)
    elif num == "02":
        w, h = PW - 2 * M, min(170, H - 20)
        y = cy - h / 2
        c.setFillColor(HexColor("#121316")); c.setStrokeColor(LINEC); c.roundRect(M, y, w, h, 12, stroke=1, fill=1)
        monogram(c, M + 14, y + h - 36, 24)
        c.setFillColor(GREY); c.setFont("OS-Regular", 9.5); c.drawString(M + 46, y + h - 28, "Instagram  ·  últimos 7 dias")
        cw = (w - 28) / 4
        for k in range(4):
            x = M + 14 + k * cw
            c.setFillColor(HexColor("#1E1F24")); c.roundRect(x, y + h - 86, cw - 8, 38, 6, stroke=0, fill=1)
            bar(c, x + 8, y + h - 60, 34, 5, HexColor("#5A5E66")); bar(c, x + 8, y + h - 76, 58, 6, HexColor("#787C84"))
        import math
        pts = [(M + 14 + i / 40 * (w - 28), y + 18 + (i / 40 * 0.75 + 0.12 * math.sin(i / 40 * 9)) * (h - 120)) for i in range(41)]
        c.setStrokeColor(PINK); c.setLineWidth(2)
        pth = c.beginPath(); pth.moveTo(*pts[0])
        for pt in pts[1:]:
            pth.lineTo(*pt)
        c.drawPath(pth, stroke=1, fill=0)
        c.setFillColor(WHITE); c.circle(*pts[-1], 3.5, stroke=0, fill=1)
    elif num == "04":
        w, h = PW - 2 * M, min(190, H - 20)
        y = cy - h / 2
        c.setFillColor(CARDC); c.setStrokeColor(LINEC); c.roundRect(M, y, w, h, 12, stroke=1, fill=1)
        colw = (w - 60) / 5
        c.setFont("OS-Medium", 9.5); c.setFillColor(GREY)
        for k, d in enumerate(["SEG", "TER", "QUA", "QUI", "SEX"]):
            c.drawCentredString(M + 50 + k * colw + colw / 2, y + h - 20, d)
        rowh = (h - 40) / 5
        for j, hh in enumerate(["09:00", "10:00", "11:00", "14:00", "15:00"]):
            yy = y + h - 34 - (j + 1) * rowh
            c.setFillColor(GREY); c.setFont("OS-Regular", 9); c.drawString(M + 10, yy + rowh / 2 - 3, hh)
        busy = [(0, 0), (1, 1), (2, 0), (2, 3), (3, 2), (4, 1), (0, 3), (4, 4), (1, 4)]
        for a, bb in busy:
            x = M + 50 + a * colw + 3; yy = y + h - 34 - (bb + 1) * rowh + 3
            c.setFillColor(HexColor("#2E3036")); c.roundRect(x, yy, colw - 6, rowh - 6, 4, stroke=0, fill=1)
        x = M + 50 + 3 * colw + 3; yy = y + h - 34 - 4 * rowh + 3
        c.setFillColor(WINE); c.roundRect(x - 2, yy - 2, colw - 2, rowh - 2, 5, stroke=0, fill=1)
        c.setFillColor(WHITE); c.setFont("OS-SemiBold", 10); c.drawCentredString(x + colw / 2 - 3, yy + rowh / 2 - 6, "Reunião ✓" if False else "Reunião")
    elif num == "05":
        labs = [("Painel de prioridades", "Pronto", 1.0), ("Roteiro de vídeo", "Criando…", 0.7), ("Relatório da semana", "Criando…", 0.45)]
        hh = 52
        y = cy + (len(labs) * (hh + 10)) / 2 - hh
        for lab, st, fr in labs:
            c.setFillColor(CARDC); c.setStrokeColor(LINEC); c.roundRect(M, y, PW - 2 * M, hh, 10, stroke=1, fill=1)
            c.setStrokeColor(PINK); c.setLineWidth(1.5); c.roundRect(M + 14, y + 12, 28, 28, 5, stroke=1, fill=0)
            c.setFillColor(WHITE); c.setFont("PF-Bold", 13); c.drawString(M + 56, y + 30, lab)
            c.setFillColor(GREY); c.setFont("OS-Regular", 9.5); c.drawString(M + 56, y + 13, st)
            bx = M + 250; bw = PW - M - 16 - bx
            bar(c, bx, y + 22, bw, 7, HexColor("#2E3036")); bar(c, bx, y + 22, bw * fr, 7, PINK if fr == 1 else WINE)
            y -= hh + 10


def p_use(c, n, u):
    num, t, desc, prompt, tip, pic = u
    inverse = num == "03"
    bg(c, WINE if inverse else BLACK)
    if inverse:
        c.setFillColor(Color(0.23, 0.02, 0.05, alpha=0.55)); c.rect(0, 0, PW, PH * 0.55, stroke=0, fill=1)
    header(c, n, inverse)
    y = number(c, num, PH - 104, WHITE if inverse else PINK)
    size = 28 if len(t) < 24 else 24
    y = title(c, t, y - 4, size)
    body = ParagraphStyle("bx", parent=BODY, textColor=HexColor("#FAE4E8") if inverse else LIGHT)
    y = P(c, desc, M, y - 10, PW - 2 * M, body)
    y = prompt_box(c, bracket(prompt), y - 18)
    tip_style = ParagraphStyle("t", parent=BODY_S, textColor=HexColor("#FAE4E8") if inverse else LIGHT)
    y = P(c, f"<font color='{'#FFFFFF' if inverse else '#E5485E'}'><b>Dica:</b></font> {tip}", M, y - 14, PW - 2 * M, tip_style)
    if not pic:
        mock(c, num, y - 20, 62)
    if pic:
        avail = y - 70
        w = PW - 2 * M
        from reportlab.lib.utils import ImageReader
        iw, ih = ImageReader(str(CUT / pic)).getSize()
        h = min(avail - 10, w * ih / iw)
        w = h * iw / ih
        img(c, pic, (PW - w) / 2, 62, w=w, round_=12)
    footer(c, inverse=inverse)


def p_dados(c):
    bg(c)
    header(c, 9)
    y = kicker(c, "Segurança", PH - 112)
    y = title(c, "Seus dados:\no que controlar", y - 6)
    y = P(c, f"A regra é simples: {b('o agente só acessa o que a tarefa precisa.')}", M, y - 12, PW - 2 * M)
    w = PW - 2 * M
    _, h = img(c, "glasses.jpg", M, y - 16 - w * 286 / 860, w=w, round_=12)
    y = y - 16 - h - 14
    items = ["Você escolhe quais apps conectar e quanto acesso cada um tem.",
             "Dá para mudar ou desconectar um app a qualquer momento.",
             "Ações sensíveis, como enviar e-mail ou comprar, pedem a sua aprovação.",
             "Você pode escolher não ter as suas conversas usadas no treino da IA da Meta.",
             "Segundo a Meta, senhas e meios de pagamento ficam num computador dedicado na nuvem, sem ficar expostos para o agente."]
    for it in items:
        c.setFillColor(WINE); c.rect(M + 2, y - 11, 6, 6, stroke=0, fill=1)
        y = P(c, it, M + 18, y, PW - 2 * M - 18, BODY_S) - 6
    footer(c)


def p_regra(c):
    bg(c, glow=(PW / 2, 150, 260))
    header(c, 10)
    c.setFillColor(WHITE); c.setFont("PF-Bold", 27)
    c.drawString(M, PH - 138, "No fim, a IA só acelera")
    c.setFillColor(PINK); c.setFont("PF-SemiBoldItalic", 29)
    c.drawString(M, PH - 172, "o processo que você já tem.")
    y = P(c, f"{b('Processo bom:')} você ganha tempo pra pensar no que importa. {b('Processo ruim:')} você só erra mais rápido.", M, PH - 190, PW - 2 * M)
    y = P(c, "Antes de colocar qualquer tarefa no Muse, responda:", M, y - 12, PW - 2 * M)
    qs = ["Essa tarefa hoje tem um jeito certo de ser feita, ou cada vez sai de um jeito?",
          "Eu sei dizer em uma frase o que é um bom resultado?",
          "Quem confere antes de virar ação?"]
    y -= 10
    for i, q in enumerate(qs, 1):
        c.setFillColor(PINK); c.setFont("PF-SemiBoldItalic", 20); c.drawString(M, y - 17, str(i))
        y = P(c, q, M + 24, y, PW - 2 * M - 24) - 8
    # bloco vinho
    t = "Ferramenta não substitui gestão."
    c.setFont("PF-Bold", 17)
    tw = c.stringWidth(t, "PF-Bold", 17)
    c.setFillColor(WINE); c.roundRect(M - 4, y - 32, tw + 20, 28, 4, stroke=0, fill=1)
    c.setFillColor(WHITE); c.drawString(M + 6, y - 24, t)
    img(c, "shrug.png", (PW - 170) / 2, 60, h=y - 52 - 60 - 6 if y - 118 > 120 else 150)
    footer(c)


def p_fim(c):
    bg(c, glow=(PW / 2, 330, 300))
    header(c, 11)
    c.setFillColor(WHITE); c.setFont("PF-Bold", 30)
    c.drawString(M, PH - 140, "Começou a usar?")
    y = P(c, f"Me conta no direct {b('qual dos 5 você colocou pra rodar primeiro')}. "
             "E se travar em algum passo, me chama que eu te ajudo.", M, PH - 158, PW - 2 * M)
    img(c, "desk_clean.png", (PW - 330) / 2, 200, w=330)
    c.setFillColor(WHITE); c.setFont("PF-SemiBoldItalic", 20)
    c.drawCentredString(PW / 2, 170, "@souadrianomuniz")
    c.setFillColor(GREY); c.setFont("OS-Regular", 8.5)
    src = ["Fontes: Meta, “Muse, o agente pessoal de IA da Meta, chega ao Brasil” (about.fb.com/br, dez/2026);",
           "Forbes Brasil, “Meta lança no Brasil o Muse” (dez/2026); Data Studios e AI Agents Library (conectores e Spaces).",
           "Menus e conectores disponíveis podem variar por conta e mudar com as atualizações do app."]
    yy = 120
    for s in src:
        c.drawString(M, yy, s); yy -= 12
    footer(c)


def main(out):
    c = canvas.Canvas(str(out), pagesize=(PW, PH))
    c.setTitle("Muse na prática: tutorial dos 5 usos — Adriano Muniz")
    c.setAuthor("Adriano Muniz")
    p_cover(c); c.showPage()
    p_inicio(c); c.showPage()
    p_conectar(c); c.showPage()
    for k, u in enumerate(USES):
        p_use(c, 4 + k, u); c.showPage()
    p_dados(c); c.showPage()
    p_regra(c); c.showPage()
    p_fim(c); c.showPage()
    c.save()
    print(out)


if __name__ == "__main__":
    main(sys.argv[1])
