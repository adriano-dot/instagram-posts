# Série Reforma Tributária — @souadrianomuniz (pedido do Adriano em 22/12/2026)

Vale de 23/12/2026 até 31/01/2027. A partir de 01/02/2027 a rotina volta a 1 post por dia (9h) + LinkedIn, salvo novo pedido.

## Decisões do Adriano (22/12/2026)
- 3 posts de Instagram por dia, entregues JUNTOS às 8h47 (horários sugeridos para postar: 9h, 12h e 18h).
- 9h = post de sempre (DIARIO-9H.md: rotina, família, saúde, trabalho, liderança...). NÃO é sobre a reforma.
- 12h e 18h = série da reforma tributária.
- LinkedIn do dia também entra na série, pelo ângulo do gestor (layout de cartões, render_linkedin_cards.py).
- ATUALIZAÇÃO 29/12/2026 (Adriano): o LinkedIn NÃO é mais sempre da série; alterna vários temas de empresa (DIARIO-9H.md,
  "AJUSTES DO ADRIANO EM 29/12"). A reforma entra no LinkedIn no máximo 2x por semana.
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
- 01/01/2027 (Adriano): GIF é SÓ para o LinkedIn. No Instagram a série segue em imagem única e carrossel (os dois do dia com formatos
  diferentes). Um LinkedIn de reforma em dia de GIF pode ser linha do tempo, gráfico ou checklist animado, com fonte oficial no painel.
- Carrossel explicativo 5 a 7 slides (C_cover + C_point + C_close; com ou sem "photo").
- Mito x verdade · Antes x depois (hoje x 2027) · Pergunta e resposta · Linha do tempo · Checklist ·
  Erro comum do dono · "3 perguntas para o seu contador" · Glossário rápido (CBS, IBS, IS, crédito).
- Imagem única com frase forte (A com foto do Adriano, ou B/C sobre preto).
- Público variado: prestador de serviço, comércio, indústria, empresa do Simples, quem vende para empresa (B2B).
- IMAGENS (pedido do Adriano em 23/12/2026: "Alguns posts sobre o imposto, não precisa ter minha imagem, pode ter gráficos ou banco de
  imagens"): nos posts da reforma, priorize GRÁFICOS (barras/linha do tempo desenhados em PIL na mesma paleta, com números de fonte
  oficial e a fonte escrita no slide; ex.: posts-9h/2026-12-23_*/reforma-12h/chart_12h.py) e FOTOS DE BANCO (Unsplash gratuita, mesmo
  processo do LinkedIn em DIARIO-9H.md; nada de cédulas, políticos, logos ou símbolos religiosos/partidários). Foto do Adriano só de vez em
  quando, não é obrigatória.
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
- 23/12/2026, Agência Senado (09/12/2026): alíquota de referência da CBS para 2027 = 10,5%, aprovada pelo Senado (PRS 76/2026);
  em 2027 e 2028 a CBS é reduzida em 0,1 p.p. (compensa o IBS de 0,1%). https://www12.senado.leg.br/noticias/materias/2026/12/09/senado-fixa-em-10-5-a-aliquota-de-referencia-da-cbs-novo-tributo-para-2027
  (Câmara/legin lista a Resolução nº 61, de 10/12/2026: https://www2.camara.leg.br/legin/fed/ressen/2026/resolucao-61-10-dezembro-2026-800467-publicacaooriginal-182479-pl.html — não aberta)
- 23/12/2026, Cartilha CBS da Receita (atualização 16/12/2026): alíquota-padrão da CBS 10,4% em 2027; IBS 0,1% em 2027 e 2028
  (0,05% estadual + 0,05% municipal); Imposto Seletivo começa em 02/02/2027 (até 01/02 os itens seguem com IPI); IPI zero exceto
  produtos da ZFM feitos fora dela; ICMS/ISS a 90%, 80%, 70%, 60% em 2029–2032 e extintos em 2033; notas eletrônicas já têm campos de
  CBS e IBS desde 2026; CBS/IBS cobrados "por fora"; crédito = desconta o que foi pago nas etapas anteriores (LC 214/2025, art. 47);
  pagamento mensal da CBS em 2027 em duas etapas (Ato Conjunto RFB/CGIBS nº 15/2026); cashback por depósito a partir de abril/2027.
  https://www.gov.br/fazenda/pt-br/assuntos/noticias/2026/dezembro/arquivo/cartilha-cbs-perguntas-e-respostas/
- 23/12/2026, Fazenda (18/12/2026), boatos desmentidos: "tudo 10,5% mais caro" (CBS substitui PIS/Cofins já embutidos); "CBS de 26,5%"
  (26,5% é teto de CBS+IBS em 2033); cesta básica com alíquota zero; "cadastro para cashback" é golpe; CBS não incide sobre Pix/transferências.
  https://www.gov.br/fazenda/pt-br/assuntos/noticias/2026/dezembro/cartilha-da-receita-federal-tira-duvidas-sobre-a-cbs-e-desmonta-boatos-sobre-a-reforma-tributaria
- 23/12/2026, Secom (26/11/2026): apuração assistida mensal com ajustes até o fim do mês seguinte; NFS-e na plataforma nacional; Simples
  continua (~6,2 mi empresas), MEI segue no DAS; prazo de desistência do híbrido foi 20/12 (vencido).
- Boato "vou pagar o dobro" NÃO aparece nas fontes oficiais lidas em 23/12: para o mito x verdade de 24/12, usar os boatos acima.

- 24/12/2026, Cartilha Cashback da Receita (atualização 02/12/2026): direito = família no CadÚnico, renda por pessoa até meio salário
  mínimo, CPF regular; inclusão automática, sem inscrição; 100% da CBS no botijão até 13 kg e em luz, água, esgoto, gás canalizado e
  telecom (IBS 20%), 20% de CBS e IBS nas demais compras; cesta básica fora (já tem alíquota zero); CBS desde jan/2027, IBS desde
  jan/2029; não pagar taxas nem enviar senhas. https://www.gov.br/receitafederal/pt-br/acesso-a-informacao/acoes-e-programas/reforma-tributaria-do-consumo/cartilhas/cartilha_receita_federal_cashback.pdf/
- 24/12/2026, Cartilha Medicamentos da Receita (sem data no texto; cita LC 227/2026): redução de 60% nas alíquotas de CBS e IBS para os
  demais medicamentos; alíquota zero para doenças raras/negligenciadas, câncer, diabetes, cardiovasculares, HIV/ISTs, Farmácia Popular,
  soros e vacinas; absorventes e coletores com alíquota zero; lista revista a cada 120 dias. https://www.gov.br/receitafederal/pt-br/acesso-a-informacao/acoes-e-programas/reforma-tributaria-do-consumo/cartilhas/cartilha_receita_federal_medicamentos.pdf/
- 24/12/2026, reconferidos: Fazenda 18/12/2026 (boatos: 10,5% mais caro; CBS de 26,5%; arroz e feijão taxados; cadastro de cashback é
  golpe; autônomo virar empresa; Pix) e Cartilha CBS 16/12/2026 (cesta básica alíquota zero item por item; CBS "por fora"; tributo
  informado na nota "sempre que possível"; nota com CPF para o cashback; primeira devolução do cashback em abril/2027 só na página da Fazenda).
- 24/12/2026, Fazenda (02/12/2026): Programa Nacional de Conformidade Tributária 2027 — adesão automática; quem age de boa-fé com dúvida
  real não é penalizado nas obrigações acessórias; vale até 31/12/2027. https://www.gov.br/fazenda/pt-br/assuntos/noticias/2026/dezembro/programa-de-conformidade-reconhece-boa-fe-do-contribuinte-na-transicao-da-reforma-tributaria

- 25/12/2026, ADIAMENTO (muda a série): comunicado conjunto Receita Federal + Comitê Gestor do IBS de 23/12/2026 (republicado pela
  Receita em 24/12): início "definitivo e improrrogável" da incidência e cobrança da CBS, do IBS e do Imposto Seletivo passa para
  01/03/2027; até 28/02/2027 PIS/Cofins, IPI e IOF-Seguros seguem com o mesmo regime e obrigações (ICMS/ISS pela legislação local);
  notas continuam com destaque de CBS e IBS como teste, sem recolhimento até 28/02, com as alíquotas reais (CBS 10,4%, IBS 0,1%) desde
  01/01/2027; destaque do IS só a partir de 01/03/2027 (até lá, IPI); PIS/Cofins de jan/fev poderá ser apropriado no cálculo da CBS a
  partir de março; cashback para compras a partir de março/2027; Programa de Conformidade prorrogado até 28/02/2027; "todas as empresas
  devem postergar o início da operação com a CBS e IBS para 01/03/2027". Motivo: acordo União + CGIBS + confederações nas ADIs 8.053 e
  8.071, homologado por Toffoli em 21/12 (eficácia imediata), sujeito a referendo; Dino pediu destaque em 21/12 e o caso vai ao
  plenário presencial, sem data (imprensa: Migalhas, Metrópoles, Assertif — pista, não oficial). Fazenda 19/12/2026: "o acordo não
  suspende a exigibilidade de tributos"; em 2027 prioridade para orientação e regularização.
  https://cgibs.gov.br/comite-gestor-do-ibs-e-receita-federal-emitem-comunicado-conjunto-sobre-adiamento-da-reforma-tributaria
  https://www.gov.br/receitafederal/pt-br/assuntos/noticias/2026/dezembro/comunicado-conjunto-receita-federal-do-brasil-2013-rfb-e-comite-gestor-do-ibs-2013-cgibs
  https://www.gov.br/fazenda/pt-br/canais_atendimento/imprensa/notas-conjuntas/fazenda-agu-e-o-comite-gestor-do-ibs-acolhem-pedidos-de-setores-economicos-para-propor-ao-STF-prorrogacao-inicio-da-reforma-tributaria
  ATENÇÃO: a Cartilha CBS (16/12) ainda fala em 01/01/2027 e IS em 02/02/2027 — está desatualizada nesse ponto. Daqui em diante usar
  01/03/2027 e acompanhar o julgamento no plenário do STF. Posts de 23 e 24/12 falavam em 1º de janeiro.
- 25/12/2026, reconferidos na Cartilha CBS (16/12/2026): CBS-padrão 10,4% em 2027 (referência 10,5% − 0,1 p.p.); IBS 0,1% em 2027 e
  2028; ICMS/ISS a 90%, 80%, 70% e 60% em 2029–2032 (ADCT art. 128) e extintos em 2033; 26,5% = teto CBS+IBS em 2033; "por fora";
  crédito = tributo pago nas compras que a empresa desconta. Glossário RTC da Receita (versão III, maio/2026): CBS federal, IBS de
  estados/DF/municípios, IS sobre produtos prejudiciais à saúde e ao meio ambiente, cobrança no destino, split payment sem data oficial.
  https://www.gov.br/receitafederal/pt-br/centrais-de-conteudo/publicacoes/manuais/reforma-tributaria-do-consumo/glossario-rtc-versao-iii-maio-de-2026.pdf

- 26/12/2026, LC 214/2025 compilada no Planalto (lida hoje): crédito de CBS/IBS quando o débito da operação anterior é extinto (art. 47
  caput), exceto uso ou consumo pessoal (art. 57: ex. imóvel residencial e veículo do sócio, §1º; vedado o crédito, §5º); depende de
  documento fiscal eletrônico idôneo (art. 47 §1º II) e corresponde ao valor destacado na nota de aquisição (art. 47 §2º I; art. 48
  parágrafo único: destaque correto); a exigência de extinção é dispensada enquanto split payment/recolhimento pelo adquirente não
  estiverem implementados (art. 48); compras imunes, isentas, alíquota zero, diferimento ou suspensão não geram crédito (art. 49);
  fornecedor do Simples sem opção pelo regime regular: crédito "em montante equivalente ao devido por meio desse regime" (art. 47 §9º II);
  CBS e IBS não integram a própria base (art. 12 §2º I). https://planalto.gov.br/ccivil_03/leis/lcp/Lcp214compilado.htm
- 26/12/2026, Agência Gov (21/12/2026): acordo homologado por Toffoli fixa 01/03/2027 como data "excepcional e improrrogável" para o início
  da cobrança da CBS, do IBS e do IS; até lá, regime vigente em 31/12/2026; decisão com eficácia imediata e "será submetida a referendo do
  Plenário do STF". https://agenciagov.ebc.com.br/noticias/202612/ministro-toffoli-homologa-acordo-e-adia-inicio-da-reforma-tributaria
  (cgibs.gov.br e a Cartilha CBS não abriram hoje pelo leitor; nada novo encontrado na busca depois de 23/12.)

- 27/12/2026, Simples Nacional: Serpro (01/09/2026) — opção facultativa de recolher CBS e IBS fora do DAS ("Simples híbrido"); a partir de 2027 a
  opção ou renúncia pode ser feita nos meses de março e setembro; a adesão não precisa ser renovada a cada semestre; próxima janela em março/2027
  com efeito no 2º semestre de 2027; no regime regular a empresa pode transferir créditos integrais de IBS e CBS.
  https://www.serpro.gov.br/menu/noticias/noticias-2026/simples-no-regime-regular — CGIBS (30/09/2026): opção para jan–jun/2027 de 01/09 a
  30/10/2026; cancelamento de 03/11 a 20/12/2026 (vencidos; Resolução CGSN nº 194). https://www.cgibs.gov.br/embora-os-periodos-sejam-parecidos-tratam-de-escolhas-diferentes-por-isso-e-importante-entender-cada-situacao
  Receita (11/08/2026): CBS e IBS entram na lista de tributos do Simples (no DAS, por padrão); MEI com emissão obrigatória de nota.
  https://www.gov.br/receitafederal/pt-br/assuntos/noticias/2026/agosto/cgsn-atualiza-regras-do-simples-nacional-para-adequacao-a-reforma-tributaria-do-consumo
  (Datas exatas da janela de março — 1 a 31/03/2027, cancelamento até 31/05 — só em resumo da página de agosto: reconferir antes de usar.)
  STF: sessão virtual extraordinária do plenário para referendar o adiamento foi aberta em 21/12 com fim previsto em 22/12 (Brasil 247 e
  SuperVarejo, imprensa); resultado NÃO confirmado em fonte oficial hoje — seguir falando em "acordo homologado, cobrança a partir de 01/03/2027".

- 28/12/2026, comunicado conjunto RFB/CGIBS de 23/12/2026 (página da Fazenda, lida hoje): a partir de 01/01/2027 o destaque de CBS e IBS nas notas
  usa as alíquotas reais (CBS 10,4%, IBS 0,1%, "aplicando-se eventuais redutores"), "como teste até 28/02/2027, sem incidência ou recolhimento";
  PIS/Cofins, IPI e IOF-Seguros seguem até 28/02 com as escriturações atuais; destaque do IS só a partir de 01/03/2027 (até lá, IPI); Simples
  Nacional "puro" sem obrigatoriedade de destaque até 28/02; "não haverá responsabilização para eventuais erros no período de transição" (prorrogado
  até 28/02/2027), cumpridos os requisitos do Programa de Conformidade (Ato RFB/CGIBS nº 5/2026); destaques regidos pelo Ato Conjunto nº 4/2026
  (alterado pelos Atos 7 e 27/2026). https://www.gov.br/fazenda/pt-br/canais_atendimento/imprensa/notas-conjuntas/comite-gestor-do-IBS-e-receita-federal-emitem-comunicado-conjunto-sobre-adiamento-da-reforma-tributaria
  STF: CNN (28/12/2026, imprensa) diz que a homologação de Toffoli segue válida até decisão do plenário físico, sem data (depende de pauta do
  presidente, após destaque de Dino). Agência Brasil e notícias do STF não abriram hoje. Contratos privados: nenhuma regra específica confirmada
  hoje em fonte oficial (Planalto não abriu); o post das 18h ficou no conceito (preço com/sem tributo, cláusula de revisão, transição, nota).

- 29/12/2026, Secom (26/11/2026, lida hoje): Receita e Comitê Gestor "disponibilizam mensalmente a apuração pré-preenchida de CBS e IBS",
  "elaborada com base nas notas fiscais eletrônicas emitidas"; o contribuinte faz os ajustes, se houver necessidade, corrigindo os documentos
  fiscais ou emitindo notas de crédito/débito (há também "módulo de ajuste simplificado"), "até o término do mês seguinte ao do período de
  apuração"; portal https://consumo.tributos.gov.br/; o contador deve conferir. Fazenda (30/04/2026, atualizada 26/10/2026): apuração assistida
  "com todos os documentos fiscais emitidos"; o contribuinte ajusta só os próprios documentos, "sem necessidade de realizar declarações posteriores".
  https://www.gov.br/fazenda/pt-br/assuntos/noticias/2026/abril/regulamento-detalha-as-regras-que-apresentam-sistema-mais-simples-transparente-e-previsivel-para-cidadaos-e-empresas
  Ato Conjunto RFB/CGIBS nº 15 (14/12/2026; anterior ao adiamento): regime transitório de recolhimento jan–out/2027 (estimativa até o último dia
  útil do mês seguinte; saldo no 2º mês seguinte) e diz que RFB/CGIBS "poderão disponibilizar" a apuração assistida do saldo estimado.
  https://cgibs.gov.br/upload/arquivos/202612/16081724-ato-conjunto-rfb-cgibs-15-14-12-dou.pdf — com o adiamento para 01/03/2027, NÃO usar
  esses prazos de pagamento até haver ato novo; nenhuma página oficial lida hoje diz como fica a apuração de jan–fev. Nenhuma diz o que acontece
  se a empresa não ajustar. STF: nada oficial novo hoje (busca só traz imprensa de 21–22/12).

- 30/12/2026, reconferidos (páginas lidas hoje pelo leitor, cópias de 29–30/12): comunicado RFB/CGIBS 23/12/2026 (atualizado 28/12) — CBS, IBS e IS
  começam em 01/03/2027; até 28/02 seguem PIS/Cofins, IPI e IOF-Seguros; destaque de CBS (10,4%) e IBS (0,1%) nas notas desde 01/01/2027 "como teste
  até 28/02/2027, sem incidência ou recolhimento"; Programa de Conformidade (Ato Conjunto nº 5/2026) prorrogado até 28/02/2027 "sem responsabilização
  por eventuais erros", cumpridos os requisitos. PGFN (nota de 23/12/2026, atualizada 29/12): 01/03/2027 é "marco excepcional, único e improrrogável";
  suspensão de 01/01 a 28/02/2027; decisão de Toffoli ad referendum do Plenário, com eficácia imediata; destaque de Dino interrompeu o plenário virtual
  sem suspender a vigência. https://www.gov.br/fazenda/pt-br/canais_atendimento/imprensa/notas-a-imprensa/2026/dezembro/pgfn-reafirma-seguranca-juridica-e-pleno-cumprimento-da-decisao-do-stf-sobre-o-cronograma-da-reforma-tributaria-do-consumo
  Cartilha CBS (PDF, atualização 16/12/2026): PIS e Cofins "vêm embutidos no preço"; nem CBS nem IBS entram no próprio cálculo; crédito = tributo já
  pago nas compras que a empresa desconta; "cada empresa da cadeia paga só sobre o valor que acrescenta"; acaba o efeito cascata; IS não gera crédito.
  https://www.gov.br/receitafederal/pt-br/centrais-de-conteudo/publicacoes/cartilhas-e-folhetos/cartilhas-da-reforma-tributaria-do-consumo/cartilha_receita_federal_cbs.pdf/@@download/file
  Fazenda 18/12/2026 (atualizada 29/12): boato "tudo 10,5% mais caro" — a CBS ocupa o lugar de tributos já embutidos nos preços; "cadastro" de cashback é golpe.
  Divergência a lembrar: a Cartilha CBS ainda diz IS em 02/02/2027; o comunicado diz destaque do IS só a partir de 01/03/2027 (vale o comunicado).
  Obs.: o leitor só abriu páginas que apareceram na busca do dia; URLs copiadas deste arquivo foram recusadas (permissão não respondida).

- 01/01/2027, Cartilha CBS (atualização 16/12/2026, lida hoje): "A CBS é federal e fica a cargo da Receita Federal"; "ocupa o lugar do PIS e da Cofins,
  que deixam de existir"; IBS de estados e municípios, substitui aos poucos ICMS e ISS, 0,1% em 2027 e 2028; IS "para desestimular o consumo de bens e
  serviços prejudiciais à saúde ou ao meio ambiente" (a cartilha ainda diz "2 de fevereiro": vale o comunicado de 23/12, março); crédito = "Tributo já
  pago nas compras da empresa, que ela desconta do que deve"; por fora = "nem a CBS nem o IBS entram no próprio cálculo".
  https://www.gov.br/fazenda/pt-br/assuntos/noticias/2026/dezembro/arquivo/cartilha-cbs-perguntas-e-respostas/
  Curso CFC/Receita, módulo 5 (jun/2026): CST "define objetivamente a regra primordial: se há tributação, isenção, redução, crédito ou regime específico";
  cClassTrib "determinam o preenchimento prático dos grupos de IBS/CBS nos documentos fiscais"; os 3 primeiros dígitos da classificação = o CST;
  "Documento fiscal passa a ser confissão do valor devido". (Não diz nada sobre cadastro/ERP: isso ficou como conceito.)
  https://www.gov.br/receitafederal/pt-br/acesso-a-informacao/acoes-e-programas/programas-e-atividades/reforma-tributaria-do-consumo/curso/material-de-apoio/5o-modulo-cfc-rfb-obrigacoes-acessorias-documentos-fiscais-marco-duran.pdf
  Agência Brasil via Folha PE (28/12/2026, imprensa, cita Receita/CGIBS): notas com CBS 10,4% e IBS 0,1% desde 01/01/2027; sem punição por erros ou omissões
  até 28/02; cobrança de CBS, IBS e IS em 01/03/2027 — confere com o comunicado de 23/12. Nada novo do STF encontrado hoje.
- 02/01/2027, Receita "Entenda a Reforma Tributária do Consumo" (atualizado 16/10/2026, texto verbatim lido hoje): "Princípio do destino com alíquotas
  uniformes: A tributação ocorre no local do consumo, promovendo justiça fiscal entre estados e municípios."; IBS "de competência compartilhada entre
  estados e municípios"; transição "2029: 10% IBS e 90% ICMS e ISS" … "2032: 40% IBS e 60% ICMS e ISS"; 2033 "Extinção do ICMS e do ISS". A página NÃO
  diz qual alíquota de IBS vale (origem/destino) nem regra de local de serviço: não usar sem ler a LC 214 (art. 11).
  https://www.gov.br/receitafederal/pt-br/acesso-a-informacao/acoes-e-programas/reforma-tributaria-do-consumo/entenda
  Receita (30/12/2026), Resolução CGSN nº 200/2026 (aprovada 28/12): no Simples, jan–fev/2027 seguem com as tabelas e a sistemática de 2026; ficam para
  01/03/2027 a cobrança de IBS/CBS e regras de crédito, receita bruta ampliada, novas regras de segregação e alterações de IPI/PIS/Cofins; a opção pelo
  regime regular já feita continua válida, com efeitos a partir de 01/03/2027; NÃO adiados: fim do regime de caixa e sublimite único de R$ 3,6 mi para
  ICMS/ISS (resumo do leitor; reconferir verbatim antes de usar números). Bom tema para depois de 06/01 (Simples foi assunto em 27/12).
  https://www.gov.br/receitafederal/pt-br/assuntos/noticias/2026/dezembro/simples-nacional-mudancas-na-tributacao-decorrentes-da-reforma-tributaria-ficam-para-marco-de-2027
  Comunicado RFB/CGIBS (Receita, publicado 24/12/2026, lido hoje): cobrança de CBS, IBS e IS em 01/03/2027; até 28/02 PIS/Cofins, IPI e IOF-Seguros;
  CBS 10,4% e IBS 0,1% destacados em teste até 28/02; Programa de Conformidade até 28/02/2027. Nada novo do STF encontrado hoje.

## Pauta inicial (rascunho; ajustar conforme fontes)
| Data | 12h | 18h |
|---|---|---|
| 23/12 | O que entra e o que sai em 2027 (carrossel, o que muda) | 3 perguntas para levar ao contador antes do dia 1º (imagem única ou carrossel curto) |
| 24/12 | Cesta básica, remédios e cashback: o que muda na conta de casa (leve, informativo) | Mito x verdade: "vou pagar o dobro de imposto em 2027" |
| 25/12 | (feito: adiamento para 01/03/2027 em pergunta e resposta; o glossário fica para outro dia) | Linha do tempo atualizada + ação do dono em cada fase |
| 26/12 | (feito) Crédito: por que o seu fornecedor passa a importar | (feito) Como revisar o preço sem susto |
| 27/12 | Simples Nacional na reforma: o que continua e o que muda | O que o vendedor responde quando o cliente pergunta da reforma (o LinkedIn de 24/12 já tratou disso: mudar o ângulo, ex.: o que o time interno precisa saber) |
| 28/12 | Nota fiscal com CBS e IBS: o que aparece | Contratos longos: o que revisar com o jurídico |
| 29/12 | Apuração pré-preenchida: o que é | Rotina mensal do dono para acompanhar o novo imposto |
| 30/12 | Antes x depois: comprar e vender em 2026 x 2027 | Checklist da virada |
| 31/12 | PAUSA a pedido do Adriano (30/12): 12h e 18h no tom de virada (ver DIARIO-9H.md); estes temas ficam para janeiro → A reforma começa amanhã: o que já está definido | O que eu fiz na minha empresa para virar o ano preparado (sem inventar fatos: em formato de lista do que um dono deve ter feito) |

## Registro da série (data | horário | eixo | formato | tema | fontes)
2026-12-23 | 12h | O que vai mudar | carrossel explicativo 7 slides (C; refeito às 21:13Z a pedido do Adriano: capa com foto de banco Unsplash xkArbdUcUeE e slide 06 com gráfico ICMS/ISS 2028–2033, sem foto dele) | O que entra e o que sai em 2027 (CBS, IBS 0,1%, PIS/Cofins extintos, IPI zero exceto ZFM, IS em 02/02/2027, ICMS/ISS até 2032) | Secom 26/11/2026; Senado 09/12/2026; Cartilha CBS RFB 16/12/2026; Fazenda 18/12/2026
2026-12-23 | 18h | Adaptação e estratégia | carrossel serifado 5 slides (capa A + B; refeito às 21:13Z com foto de banco Unsplash MhqUBTxQ3Hw, sem foto dele) | 3 perguntas para levar ao contador antes da virada (nota fiscal, preço, apuração) | Cartilha CBS RFB 16/12/2026; Secom 26/11/2026
2026-12-23 | LinkedIn | Adaptação (ângulo do gestor) | imagem única, cartões | A reforma não é só do contador: reunião contador + financeiro + comercial | Secom 26/11/2026; Cartilha CBS RFB 16/12/2026
2026-12-24 | 12h | O que vai mudar | pergunta e resposta, carrossel serifado 7 slides (capa A + B com foto de banco Unsplash HptP2DTMT1g, sem foto dele) | Cesta básica, remédios e cashback: o que muda na conta de casa | Cartilha CBS 16/12/2026; Cartilha Cashback RFB 02/12/2026; Cartilha Medicamentos RFB; Fazenda 18/12/2026
2026-12-24 | 18h | Adaptação e estratégia | mito x verdade, carrossel condensado C 7 slides, sem foto | 5 frases sobre a CBS (10,5% mais caro, 26,5%, Pix, autônomo virar empresa = mitos; CBS por fora = verdade) e conferir na fonte antes de repassar ao time/cliente | Fazenda 18/12/2026; Cartilha CBS 16/12/2026
2026-12-24 | LinkedIn | Adaptação (ângulo do gestor) | carrossel documento 6 páginas, cartões | Seu cliente vai perguntar da reforma: preço, proposta e nota, time comercial | Fazenda 18/12/2026; Cartilha CBS 16/12/2026
2026-12-25 | 12h | O que vai mudar (adiamento) | pergunta e resposta, carrossel condensado C 7 slides (capa com foto de banco Unsplash 7ja5zM7PBu8) | A reforma mudou de data: CBS, IBS e IS começam em 01/03/2027; jan–fev com regras atuais e nota em teste | Comunicado conjunto RFB/CGIBS 23/12/2026; Fazenda 19/12/2026
2026-12-25 | 18h | Como vai ser + adaptação | imagem única, linha do tempo desenhada (timeline_18h.py), sem foto | Linha do tempo 2027–2033 atualizada e o que o dono faz em cada fase | Comunicado conjunto RFB/CGIBS 23/12/2026; Cartilha CBS RFB 16/12/2026
2026-12-25 | LinkedIn | Adaptação (ângulo do gestor) | imagem única, cartões | Prazo adiado não é prazo cancelado: usar jan–fev como ensaio geral (nota em teste, preço/contratos, time que atende cliente) | Comunicado conjunto RFB/CGIBS 23/12/2026; Fazenda 19/12/2026
2026-12-26 | 12h | Como vai ser (crédito) | carrossel explicativo serifado 6 slides (capa A + B com foto de banco Unsplash RVP3wAw9gJY desfocada, fecho B sobre preto), sem foto dele | Crédito: por que o seu fornecedor pesa no seu imposto (o que é, o que fica de fora, nota idônea, fornecedor do Simples) | LC 214/2025 (Planalto, arts. 12, 47, 49, 57); Agência Gov 21/12/2026
2026-12-26 | 18h | Adaptação e estratégia | checklist, carrossel condensado C 7 slides, sem foto | Revisar o preço sem susto: 5 passos para jan–fev (preço x imposto, custo com crédito, nota do fornecedor, simular com contador, tabela e proposta) | LC 214/2025 (arts. 12 e 47); Agência Gov 21/12/2026; comunicado RFB/CGIBS 23/12/2026
2026-12-26 | LinkedIn | Adaptação (ângulo do gestor: compras) | carrossel documento 5 páginas, cartões | Fornecedor mais barato nem sempre custa menos: o comprador negocia custo | LC 214/2025 (arts. 12 e 47); Agência Gov 21/12/2026
2026-12-27 | 12h | O que vai mudar (Simples Nacional) | o que continua x o que muda, carrossel condensado C 6 slides (capa com foto de banco Unsplash 1FBkxz3tbtc), sem foto dele | Simples Nacional na reforma: Simples, DAS e MEI continuam; CBS/IBS no DAS; opção do Simples híbrido; crédito do cliente empresa; próxima janela em março/2027 | Serpro 01/09/2026; CGIBS 30/09/2026; Receita 11/08/2026; LC 214/2025 (art. 47 §9º II); Secom 26/11/2026
2026-12-27 | 18h | Adaptação e estratégia (time interno) | mapa por área, carrossel serifado 6 slides (capa A + B com foto de banco Unsplash RdEFWm0N84o desfocada + fecho B sobre preto), sem foto dele | O que financeiro, compras, faturamento e comercial precisam saber antes de março | comunicado RFB/CGIBS 23/12/2026; Secom 26/11/2026; LC 214/2025 (art. 47); Fazenda 18/12/2026
2026-12-27 | LinkedIn | Adaptação (ângulo do gestor: vendas B2B) | imagem única, cartões | Cliente empresa não compra só o seu preço: compra o crédito da nota (empresa do Simples que vende para empresa) | LC 214/2025 (art. 47 §9º II); Serpro 01/09/2026
2026-12-28 | 12h | (TROCADO a pedido do Adriano às ~12:10Z: saiu da série; o post de nota fiscal com CBS/IBS NÃO foi usado e fica livre para outro dia) | carrossel serifado 6 slides, foto de banco Unsplash X_bbCAYzlTs | A escala 6x1 acabou: EC 141/2026, 5x2 e 42h desde 15/12/2026, 40h em dez/2027, compensação por acordo/convenção coletiva | Agência Senado 14/10/2026; Rádio Senado 16/10/2026; Agência Brasil 16/10/2026
2026-12-28 | 18h | Adaptação e estratégia (contratos) | imagem única tipo A com foto de banco Unsplash QI6NLgN5XnM + checklist de 4 pontos na legenda | Contrato longo foi escrito para o imposto de antes: revisar com jurídico e contador antes de março | comunicado RFB/CGIBS 23/12/2026; Cartilha CBS 16/12/2026; LC 214/2025 art. 12 §2º I (conferido em 26/12)
2026-12-28 | LinkedIn | Adaptação (ângulo do gestor: time que emite e recebe nota) | carrossel documento 6 páginas, cartões | Nota em teste não é nota sem dono: faturamento, compras, comercial e rotina de 30 min/semana | comunicado RFB/CGIBS 23/12/2026; Fazenda 18/12/2026; LC 214/2025 art. 47
2026-12-29 | 12h | Como vai ser (apuração pré-preenchida) | pergunta e resposta, carrossel condensado C 6 slides (capa com foto de banco Unsplash RLGVfefASPo), sem foto dele | Apuração pré-preenchida: quem faz a conta, com base em quê, o que a empresa faz, onde fica; menos declaração | Secom 26/11/2026; Fazenda 30/04/2026; comunicado RFB/CGIBS 23/12/2026
2026-12-29 | 18h | Adaptação e estratégia (rotina mensal) | checklist, carrossel serifado 6 slides (capa A + B com foto de banco Unsplash ob1oe1CGQ1s desfocada + fecho B sobre preto), sem foto dele | Rotina mensal do dono: notas que saíram, notas que entraram, conta pronta (a partir de março), preço e margem | Secom 26/11/2026; LC 214/2025 art. 47; comunicado RFB/CGIBS 23/12/2026
2026-12-29 | LinkedIn | (TROCADO às 15:24Z a pedido do Adriano por um LinkedIn de IA na empresa; este NÃO foi usado e fica livre) | imagem única, cartões | Imposto pré-preenchido não é imposto conferido: faturamento, compras e contador | Secom 26/11/2026; LC 214/2025 art. 47; comunicado RFB/CGIBS 23/12/2026
2026-12-30 | 12h | Como vai ser (antes x depois) | antes x depois, carrossel serifado 6 slides (capa A + B com foto de banco Unsplash qlLIFT8cceo desfocada + fecho B sobre preto), sem foto dele | Comprar e vender na reforma: preço (embutido x por fora), nota (teste jan–fev, vale a partir de 01/03/2027), compra (crédito), cadeia (fim do efeito cascata) | comunicado RFB/CGIBS 23/12/2026; Cartilha CBS RFB 16/12/2026; PGFN 23/12/2026 (atualizada 29/12)
2026-12-30 | 18h | Adaptação e estratégia (erros do dono) | erro comum do dono, carrossel condensado C 6 slides, sem foto | 4 erros na virada: adiado não é cancelado, não somar o imposto novo ao preço, nota do fornecedor, testar já (Programa de Conformidade até 28/02) | comunicado RFB/CGIBS 23/12/2026; Fazenda 18/12/2026; Cartilha CBS RFB 16/12/2026; PGFN 23/12/2026
2026-12-31 | — | 31/12: série pausada a pedido do Adriano (12h e 18h no tom da virada: gratidão às pessoas e motivação para 2027; ver DIARIO-9H.md); volta em 01/01/2027 | — | — | —
2027-01-01 | 12h | O que vai mudar (glossário rápido) | glossário, carrossel condensado C 7 slides, sem foto | 5 palavras que vão aparecer na sua nota: CBS, IBS, Imposto Seletivo, crédito, por fora | Cartilha CBS RFB 16/12/2026; comunicado RFB/CGIBS 23/12/2026; Agência Brasil/Folha PE 28/12/2026 (pista)
2027-01-01 | 18h | Adaptação e estratégia (cadastro e sistema de nota) | imagem única tipo A com foto de banco Unsplash QyFMymchZDE + checklist na legenda, sem foto dele | Nota certa não começa na emissão. Começa no cadastro (CST e classificação tributária; revisar com contador e sistema em jan–fev) | Curso CFC/Receita módulo 5 (jun/2026); Agência Brasil/Folha PE 28/12/2026 (pista); comunicado RFB/CGIBS 23/12/2026
2027-01-02 | 12h | Como vai ser (princípio do destino) | explicativo, carrossel serifado 6 slides (capa A com foto de banco Unsplash Kd27X69pYyo desfocada + B com a mesma foto + fecho B sobre preto), sem foto dele | O imposto vai mudar de endereço: IBS e CBS no local do consumo, por que (justiça fiscal entre estados e municípios), transição 2029–2032, cadastro e nota para quem vende para fora | Receita "Entenda a Reforma" (16/10/2026); comunicado RFB/CGIBS 24/12/2026
2027-01-02 | 18h | Adaptação e estratégia (perguntas ao contador em janeiro) | imagem única tipo A com foto do Adriano (Pessoal > fotos-social-media-047) + 3 perguntas na legenda | Em março começa a cobrança. Janeiro é para perguntar (notas de teste, o que muda em março, preço e propostas com imposto por fora) | comunicado RFB/CGIBS 24/12/2026; Receita 30/12/2026 (Resolução CGSN nº 200/2026)
