# REGRA Nº 1 (Adriano, 06/12/2026): seguir EXATAMENTE a linha visual dos prints do Instagram dele
Arquivos: referencias/feed-print-1.jpg, feed-print-2.jpg, feed-post-o-problema-nao-e-vender-pouco.jpg e ESTILO-FEED.md.
Todo post novo tem que parecer que saiu desse feed: foto real dele escurecida + frase em Playfair com bloco vinho
(Template A, gabarito "O problema não é vender pouco"), frase em CAIXA ALTA serifada sobre foto escura (B com foto),
ou carrossel condensado com foto do evento saindo do preto (C_cover com photo + fade). Antes de entregar, compare a
folha de contato com os prints: se destoar (fonte, peso, margem, cor, posição), ajuste até ficar igual.
FORMATO: não é sempre imagem única — use carrossel sempre que a Muse mandar carrossel (ou o conteúdo tiver passos/lista).
Carrossel na linha dos prints, duas famílias (escolha a que combina com o texto):
  1) Carrossel serifado: capa tipo "A" (foto + frase Playfair, bloco vinho) e slides internos em Playfair sobre a
     mesma foto bem escurecida/desfocada (tipo "A" com "blur": 18, "dark": 0.6, ou "B" com "photo"), fecho com CTA.
  2) Carrossel condensado (como "ANOTEI 7 LIÇÕES"): capa "C_cover" com "photo" (foto saindo do preto), etiqueta
     vermelha e contador, slides internos "C_point" e fecho "C_close".
Da Muse vêm o TEXTO, a FOTO escolhida e o formato (imagem única/carrossel); se a DIREÇÃO VISUAL dela pedir algo
que fuja dessa linha (ex.: arte sem foto, fundo claro, outra fonte), vale a linha dos prints e você avisa no aviso final.

# Adriano Muniz — guia para os posts diários (@souadrianomuniz)

Fontes: artes do próprio perfil no Drive (capas, postagens estáticas e destaques de out/2026) e o acervo de fotos.
Perfil verificado e pessoal. Não é a Sales Elevator: não use a identidade laranja nem fale em nome da Sales Elevator.

## Quem fala
Adriano Muniz, empresário e operador comercial: gestão, vendas e estruturação de times comerciais.
Atua com franquia V4 Company, aceleração comercial (Sales Elevator), varejo (L'essence Store) e consultoria.
Participa de eventos de gestão (G4 Traction, G4 Tools, Expansão Empresarial, IA na Prática, O Poder do Network Médicos, BGS, CVT | IBC).
Trajetória em vendas corporativas (Vivo, BRF, Hinode) antes de empreender.
Assinatura das artes: "ADRIANO MUNIZ | GESTÃO & VENDAS".
Não invente fatos da vida dele (datas, números, cargos, clientes, conquistas). Use só o que estiver no e-mail da Muse,
nas pastas/nomes das fotos ou aqui. Na dúvida, escreva em forma de opinião ou aprendizado, sem cifras.

## Público
Donos e sócios de pequenas e médias empresas, gestores comerciais, vendedores que querem crescer
e empreendedores que acompanham a rotina de quem equilibra empresa, família e saúde.

## Linha editorial (alternar; não repetir a mesma linha em dias seguidos)
1. **Rotina** — bastidores do dia, agenda, viagens, eventos, hábitos de produtividade.
2. **Família** — valores, presença, equilíbrio, o porquê de trabalhar. Sem expor detalhes privados.
3. **Saúde, corpo e mente** — treino, disciplina, energia, sono, foco, saúde mental do empresário.
4. **Trabalho** — dia a dia de empresário, decisões, aprendizados, trajetória (TBT).
5. **Técnica** — vendas na prática: prospecção, follow-up, objeções, negociação, funil, IA aplicada a vendas.
6. **Gestão de empresas** — indicadores, processo, caixa, crescimento, erros do dono.
7. **Cultura da empresa** — rituais, valores, ambiente, contratação pelo comportamento.
8. **Gestão de pessoas** — liderança, feedback, formar time, delegar, remuneração variável.
Proporção sugerida na semana: 3 de negócio (Técnica, Gestão de empresas, Gestão de pessoas/Cultura),
2 pessoais (Rotina, Família, Saúde) e 2 de Trabalho/trajetória.

## Identidade visual (o render.py já aplica; não mudar)
- Preto #0A0A0A, vermelho #FC1A1B, branco (fundo claro #F4F4F2 só em slides de virada). Nenhuma outra cor.
- Assinatura no topo de todos os slides: ADRIANO MUNIZ (MUNIZ em vermelho) + linha vermelha + GESTÃO & VENDAS.
- Faixa vermelha vertical na borda esquerda. Rodapé com @SOUADRIANOMUNIZ, barra de progresso e "ARRASTA →".
- Títulos em Anton (condensada), CAIXA ALTA, curtos (até 3 linhas). [palavra] = vermelho; linha com "!" = tarja vermelha.
- Selo (kicker) em letras espaçadas com traço vermelho embaixo, com a linha editorial ou o assunto.
- Fundos: dark (padrão), light (no máximo 1 por post), red (preferir no último slide/CTA).

## Fotos (sempre usar fotos reais do Adriano)
O perfil é pessoal: a CAPA de todo carrossel usa foto real (campo "photo"), e pelo menos mais 1 slide com foto.
Acervo no Google Drive (pasta "marketing@souadrianomuniz.com.br", id 1MEp05BE10qwPmn93pRD-NNNb9q7E2Nb6). Ver FOTOS.md.
- Escolha a foto pelo SENTIDO do conteúdo: abra (baixe e olhe) 3 a 6 candidatas da pasta certa e escolha a que
  conversa com o texto (expressão, cenário, gesto). Descreva no slides.json, campo "fotos_drive", quais usou.
- Foto horizontal: ajuste "focus_x"/"focus" para o rosto do Adriano não ficar sob o texto (o texto fica no terço inferior).
- Não repita a mesma foto em menos de 15 dias (confira os slides.json em posts/).
- Fotos de crianças da família: só quando o e-mail da Muse pedir ou a linha for Família, e nunca com nome, escola ou local.
- Nunca use fotos de documentos, prints com dados pessoais, nem fotos de clientes (pastas FLASHCAR, EDUARDO, Bench, Documentos).
- Não diga que esteve em um evento além do que a pasta indica; não cite palestrantes como se fossem falas dele.

## Tom
Primeira pessoa, direto, firme e humano. Frases curtas. Opinião clara, contrastes ("dono x empresa", "talento x processo").
Mistura de autoridade em gestão/vendas com vida real (família, rotina, saúde). Sem promessas de ganho financeiro.
Política: só como analogia para negócios, sem tomar partido.

## CTA
Varie: comentar uma palavra ("Comenta TIME"), salvar, mandar para o sócio, responder uma pergunta.
Legenda: até 150 palavras (gancho, desenvolvimento, CTA) + hashtags: #adrianomuniz #gestao #vendas + 2 do tema.

## ESTILO DO FEED (prints de 05/12) — ler referencias/ESTILO-FEED.md antes de criar qualquer post
O padrão visual é o do feed real: foto do Adriano escurecida + frase serifada Playfair (bloco vinho na palavra-chave),
ou carrossel condensado com foto do evento. Os próximos e-mails da Muse vão seguir essa linha.

## FOTOS: QUEM ESCOLHE É A MUSE (correção mandatória de 05/12) — ver MUSE-FOTOS.md
Todo post tem foto real do Adriano, mas a foto é sempre a que a Muse indicar (anexo do e-mail ou id do Drive em MUSE-FOTOS.md).
O Claude nunca escolhe, troca, gera ou improvisa foto. Se a foto não abrir ou não servir: refaça com a mesma foto ou pare e avise.
As seções antigas deste guia que falam em "escolher a foto pelo tema" NÃO valem mais.

## E-mails da Muse (V3 em diante — vale mais que o resto deste guia, exceto a regra acima)
V3 (05/12): foto real em todos os posts; fontes SOMENTE Playfair Display e Oswald/Anton (o render_v2 já usa só essas);
Template C com foto = texto na metade de cima, foto inteira na metade de baixo, sem texto por cima, "arrasta →" sobre a foto.
Se a Muse disser que uma foto "não existe no Drive", procure mesmo assim (ex.: 08/12 — havia foto dele com microfone em G4 Traction).
Remetente: adriano@v4company.com → adriano@souadrianomuniz.com.br. Assunto "[POST @souadrianomuniz] AAAA-MM-DD - tema".
Os e-mails "V2 — DIREÇÃO VISUAL COMPLETA" mandam executar EXATAMENTE a DIREÇÃO VISUAL: não inventar cor, fonte, layout ou imagem.
Nesses posts NÃO use render.py nem a identidade da seção acima (assinatura, faixa lateral, @ no rodapé): use render_v2.py,
que desenha só o que o post.json pede. Templates:
- A — (linha "_frase" = frase secundária em itálico menor abaixo do traço vinho) foto + frase (foto real à direita, gradiente preto à esquerda, serifada Playfair, palavra-chave itálica em bloco vinho #A6192E, @ no topo).
- B — frase editorial em fundo preto (serifada caixa alta centralizada, bloco vinho, traço e frase em itálico). Pode ser 1:1.
- C — carrossel editorial (fundo #0A0A0A, Anton caixa alta à esquerda, etiqueta vermelha #E30613, contador cinza #9CA3AF,
  bloco vermelho vivo, números grandes vermelhos, fecho em vinho #A6192E, "arrasta →").
- D — foto crua (sem nada por cima; capa pronta "asis"; frames de vídeo) + fecho em texto serifado.
Textos: use exatamente as frases da DIREÇÃO VISUAL (CAIXA ALTA quando pedido). Na imagem nunca vai a pergunta do CTA.
Legenda do post: OBS ("Legenda: ...") + pergunta do CTA + 3 a 4 hashtags (#adrianomuniz + tema). Se OBS não trouxer legenda,
escreva uma curta a partir do CONTEÚDO, sem inventar fatos.
Fotos: anexo do e-mail (download_gmail_attachment) > arquivo citado no Drive (procure pelo nome) > foto do Drive que bata
exatamente com a descrição (ex.: "Adriano com microfone, de perfil" — olhe as candidatas antes). Nunca gere imagem.
Vídeos (ex.: frames de V4 Campinas): baixe o vídeo do Drive, extraia frames com ffmpeg, olhe e escolha os que batem com a descrição.
Se não for possível cumprir a direção (foto não encontrada, vídeo grande demais), entregue o que der e diga no aviso o que faltou.
Depois de entregar, marque a thread com o marcador Gmail "Muse/Usado" (labelId Label_2).
