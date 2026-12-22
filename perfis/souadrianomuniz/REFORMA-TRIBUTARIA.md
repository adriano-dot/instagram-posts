# Série Reforma Tributária — @souadrianomuniz (pedido do Adriano em 22/12/2026)

Vale de 23/12/2026 até 31/01/2027. A partir de 01/02/2027 a rotina volta a 1 post por dia (9h) + LinkedIn, salvo novo pedido.

## Decisões do Adriano (22/12/2026)
- 3 posts de Instagram por dia, entregues JUNTOS às 8h47 (horários sugeridos para postar: 9h, 12h e 18h).
- 9h = post de sempre (DIARIO-9H.md: rotina, família, saúde, trabalho, liderança...). NÃO é sobre a reforma.
- 12h e 18h = série da reforma tributária.
- LinkedIn do dia também entra na série, pelo ângulo do gestor (layout de cartões, render_linkedin_cards.py).
- Tom (palavras dele): "Não vamos falar só disso de forma negativa: ser informativos, ensinar, ser estratégicos." E variar.

## Tom e posicionamento
- Adriano fala como DONO E GESTOR que estuda a reforma e prepara a empresa, não como contador nem advogado.
- Informativo, didático e estratégico. A reforma como mudança a entender e oportunidade de organizar a empresa
  (preço, margem, crédito, fornecedor, contrato, caixa, venda). Nada de medo, catástrofe, "vai quebrar empresa",
  "governo vai tirar seu dinheiro", e nada de política partidária ou opinião sobre o governo.
- Mostrar também os lados positivos que existem de fato (crédito mais amplo, menos tributos, apuração
  pré-preenchida, imposto que não se acumula na cadeia, nota mais transparente), sem prometer economia.
- Frases curtas, exemplos do dia a dia do empresário, sem juridiquês. Termo técnico sempre explicado na mesma frase.
- Quando a resposta depende do caso: "vale sentar com seu contador" (sem tom de aviso legal pesado).

## Os 3 eixos (rodar entre 12h e 18h; os três aparecem pelo menos 2 vezes por semana cada)
1. O QUE VAI MUDAR — um fato por post: CBS e IBS entram, PIS/Cofins saem, IPI zerado (exceto ZFM), Imposto Seletivo,
   ICMS e ISS até 2033, cesta básica, cashback, MEI/nanoempreendedor, nota fiscal com CBS/IBS destacados.
2. COMO VAI SER — a mecânica: linha do tempo 2027 → 2033, imposto não cumulativo e crédito, imposto "por fora",
   apuração assistida/pré-preenchida, prazos de recolhimento, Simples Nacional x Simples híbrido, split payment
   (só quando houver fonte oficial com data), destino x origem.
3. ADAPTAÇÃO E ESTRATÉGIA — o que o dono faz: perguntas para levar ao contador, revisar formação de preço,
   escolher fornecedor pelo crédito, revisar contratos longos, cadastro e sistema de nota, caixa, como o vendedor
   explica ao cliente, o que o time precisa saber, rotina de acompanhamento mensal.
Regra prática: 12h mais "o que muda / como vai ser" (informar e ensinar); 18h mais "adaptação" (estratégia, ação).
Não repetir o mesmo assunto em 10 dias; avançar como uma série (do básico ao estratégico).

## Formatos (variar todo dia; os dois posts da reforma no mesmo dia com formatos diferentes)
- Carrossel explicativo 5 a 7 slides (C_cover + C_point + C_close; com ou sem "photo").
- Mito x verdade · Antes x depois (hoje x 2027) · Pergunta e resposta · Linha do tempo · Checklist ·
  Erro comum do dono · "3 perguntas para o seu contador" · Glossário rápido (CBS, IBS, IS, crédito).
- Imagem única com frase forte (A com foto do Adriano, ou B/C sobre preto).
- Público variado: prestador de serviço, comércio, indústria, empresa do Simples, quem vende para empresa (B2B).
- Visual: mesma linha do feed (BRAND.md, REGRA Nº 1) via render_v2.py. Slides de conteúdo podem ser sem foto
  (C_point/C_close/B/D_text sobre preto/vinho). Foto do Adriano quando houver, diferente da foto do post das 9h do
  mesmo dia; nesta série pode repetir foto de mais de 30 dias atrás, nunca a mesma foto em 7 dias. Nunca imagem de IA.

## Fatos: regra de ouro
- NENHUM número, data, alíquota ou regra sem fonte oficial conferida no dia da execução: gov.br (Fazenda, Receita
  Federal, Secom), consumo.tributos.gov.br, Planalto (LC 214/2025, LC 227/2026), Senado/Câmara, Comitê Gestor do IBS.
  Notícia de imprensa ou blog só como pista; confirme na fonte oficial.
- Use WebSearch e o agente web-fetch. Registre as URLs no post.json ("fontes") e em "Fatos conferidos" abaixo.
- Se as fontes divergirem ou não der para confirmar, não use o número: fale do conceito.
- Não inventar exemplos numéricos como se fossem reais; exemplo ilustrativo é marcado como "exemplo".
- Prazos já vencidos não viram chamada para agir (ex.: a desistência do Simples híbrido acabou em 20/12/2026).

## Fatos conferidos (anotar data e URL; reconferir antes de usar)
- 22/12/2026, nota da Secom (26/11/2026): CBS e IBS entram em 01/01/2027; PIS e Cofins são extintos; IPI zerado
  exceto ZFM; ICMS e ISS em transição 2029–2032, extintos em 2033; Simples continua, com opção de recolher CBS/IBS
  no regime regular (Simples híbrido); apuração assistida mensal a partir de 2027 em consumo.tributos.gov.br;
  cashback para famílias do CadÚnico. https://www.gov.br/secom/pt-br/acompanhe-a-secom/noticias/2026/11/reforma-tributaria-entenda-as-regras-que-passam-a-valer-a-partir-de-2027-3
- 22/12/2026, Senado (14/01/2026): LC 227/2026 cria o Comitê Gestor do IBS. https://www12.senado.leg.br/noticias/materias/2026/01/14/reforma-tributaria-lei-cria-comite-gestor-do-ibs-e-define-regras-do-imposto
- A conferir na fonte oficial antes de usar (vistos só em escritório de advocacia, Lefosse 21/12/2026): alíquota de
  referência da CBS de 10,5% para 2027 (Resolução do Senado 09/12/2026); regime transitório de recolhimento
  jan–out/2027; Imposto Seletivo com efeitos a partir de 02/02/2027; Cashback Desconto em contas de consumo.

## Pauta inicial (rascunho; ajustar conforme fontes)
| Data | 12h | 18h |
|---|---|---|
| 23/12 | O que entra e o que sai em 2027 (carrossel, o que muda) | 3 perguntas para levar ao contador antes do dia 1º (imagem única ou carrossel curto) |
| 24/12 | Cesta básica, remédios e cashback: o que muda na conta de casa (leve, informativo) | Mito x verdade: "vou pagar o dobro de imposto em 2027" |
| 25/12 | Glossário de Natal: CBS, IBS, IS em uma frase cada | (leve) A reforma em uma linha do tempo 2027 → 2033 |
| 26/12 | Crédito: por que o seu fornecedor passa a importar | Como revisar o preço sem susto |
| 27/12 | Simples Nacional na reforma: o que continua e o que muda | O que o vendedor responde quando o cliente pergunta da reforma |
| 28/12 | Nota fiscal com CBS e IBS: o que aparece | Contratos longos: o que revisar com o jurídico |
| 29/12 | Apuração pré-preenchida: o que é | Rotina mensal do dono para acompanhar o novo imposto |
| 30/12 | Antes x depois: comprar e vender em 2026 x 2027 | Checklist da virada |
| 31/12 | A reforma começa amanhã: o que já está definido | O que eu fiz na minha empresa para virar o ano preparado (sem inventar fatos: em formato de lista do que um dono deve ter feito) |

## Registro da série (data | horário | eixo | formato | tema | fontes)
