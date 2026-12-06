# Estilo real do feed @souadrianomuniz (prints enviados pelo Adriano em 05/12/2026)
Arquivos: feed-print-1.jpg e feed-print-2.jpg. Siga ESTE padrão; os próximos e-mails da Muse vão seguir esta linha.

## O que o feed tem em comum
- Quase todo post tem FOTO REAL do Adriano (eventos G4 Traction: blazer bege, crachá azul G4, microfone; retratos V4 com parede vermelha).
- Paleta: preto, branco, vermelho-vinho (#A6192E) nos destaques; vermelho vivo (#E30613) só nos carrosséis condensados.
- Topo: "@souadrianomuniz" pequeno + linha fina cinza até a borda direita.

## Formatos (mapeados no render_v2.py)
1. **Foto + frase serifada (Template A)** — o mais usado e os de maior alcance ("O problema não é vender pouco. É depender de esforço
   demais para vender." 1.187 views; "Quem domina o processo, não depende da sorte." 580; "Venda não cresce no improviso. Cresce no método." 571).
   Foto escurecida, Adriano à direita, gradiente preto à esquerda, Playfair Display grande em caixa baixa, alinhada à esquerda,
   começando em ~25% da altura; traço vinho curto separando as duas frases; a palavra final em itálico semibold sobre bloco vinho.
   → tipo "A" (zoom/focus_x para empurrar o Adriano para a direita).
2. **Frase serifada sobre foto desfocada** ("Disciplina é aparecer até nos dias improváveis." 934): fundo foto com blur e bem escuro,
   palavra em bloco vinho, outra em itálico solto, sublinhado vinho na última linha. → tipo "A" com "blur": 18, "dark": 0.55,
   marcação "[aparecer]", "*improváveis.*~".
3. **Frase em CAIXA ALTA serifada sobre foto escura** ("DISCIPLINA É O QUE SUSTENTA O CRESCIMENTO", "RESULTADO NÃO NASCE NO CAOS",
   "SAÚDE MENTAL TAMBÉM É LIDERANÇA"): última linha em bloco vinho ou em vermelho, traço e frase secundária em itálico.
   → tipo "B" com "photo".
4. **Carrossel condensado (Template C)** ("CACAU SHOW, BLUEFIT E PANOBIANCO ABRIRAM A CONTA. ANOTEI 7 LIÇÕES." 872):
   etiqueta vermelha no topo esquerdo, contador no topo direito, Anton caixa alta, linha final em bloco vermelho vivo,
   subtítulo, e FOTO do evento na metade de baixo. → tipo "C_cover" com "photo".
5. **Fundo claro** ("O comercial da sua empresa revela o nível da sua gestão." 229) — menos alcance; usar pouco.
6. Capas tipo "UM DIA NA MATRIZ DA V4" (Reels) e fotos com o crachá de sócio V4 (1.966 — melhor post: foto real, sorriso, troféu V4).

## Lições de alcance (views dos prints)
Foto real + frase curta de opinião > carrossel só de texto. O post mais visto é foto pura dele com o troféu da V4.

## Gabarito exato do Template A (print enviado em 05/12: "O problema não é vender pouco." — 1,1 mil views)
Arquivo: feed-post-o-problema-nao-e-vender-pouco.jpg. O tipo "A" do render_v2.py copia este layout:
@ em sans pequena cinza no topo (x 73, y ~80) + linha fina até a borda; texto a partir de ~21% da altura, margem 91;
Playfair SemiBold ~92 px com entrelinha 0,9; traço vinho 104x4 entre as duas frases; última linha "[palavra.]" sozinha
em Playfair Bold Italic ~1,45x sobre bloco vinho; foto escurecida (~30%) com gradiente preto forte à esquerda.
