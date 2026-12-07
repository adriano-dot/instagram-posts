# Sales Elevator — linha de conteúdo do LinkedIn (página "Sales Elevator | Aceleradora Comercial")

Linha PRÓPRIA, diferente do Instagram. Não repostar os carrosséis do Instagram.
Identidade visual e regras de marca: as mesmas do BRAND.md (logo, laranja #F96500, números oficiais, nada inventado).

## Para quem
Decisores B2B: CEOs, sócios, diretores e gestores comerciais de empresas que já têm (ou estão montando) time de vendas.
Leitura mais longa e reflexiva que no Instagram. Linguagem de negócio, não de "dica rápida".

## Frequência e horário
3 posts por semana: terça, quarta e quinta, às 12h17.
(Histórico da página: dias úteis e meio do dia rendem mais; fim de semana e noite rendem quase nada.)

## Formatos (alternar na semana)
1. TEXTO PURO (storytelling/opinião) — o formato com melhor engajamento da página. 900 a 1.600 caracteres.
   Gancho forte nas 2 primeiras linhas (aparecem antes do "ver mais"), parágrafos de 1 a 2 linhas, uma ideia central.
   Analogias com o que está em pauta (futebol, economia, fim de ano, IA) funcionaram melhor que tudo no histórico.
2. DOCUMENTO PDF (carrossel do LinkedIn) — frameworks, checklists, passo a passo do Método ACP. 6 a 9 páginas, render.py, capa com foto.
   Texto do post curto (400–800 caracteres) chamando para o documento.
3. TEXTO + 1 IMAGEM — opinião/posicionamento com uma imagem de apoio (foto + frase curta), para variar o feed.

## Pilares (diferentes do Instagram)
- Planejamento e previsibilidade (metas, forecast, orçamento comercial, ciclo de vendas B2B)
- Liderança e gestão de time comercial (rituais, contratação, OTE/remuneração, coaching)
- Método ACP e bastidores de como a Sales Elevator estrutura operações (sem citar clientes)
- Vendas B2B e IA (SDR IA, automação, dados no CRM)
- Leitura de mercado: analogias com fatos atuais e o que o gestor comercial aprende com eles

## Tom e regras
- Voz da empresa, em primeira pessoa do plural ("vemos", "na Sales Elevator"), firme e analítica.
- Sem "comente a palavra" (isso é do Instagram). CTA do LinkedIn: pergunta para debate no fim. Link do Diagnóstico Estratégico (saleselevator.com.br) só em 1 dos 3 posts da semana, numa linha curta antes das hashtags.
- NÃO usar primeiro comentário (metadata.linkedin.firstComment): o plano gratuito do Buffer recusa.
- 3 a 5 hashtags no fim: #vendasB2B #gestaocomercial #liderança #saleselevator + 1 do tema.
- Nada de números, cases ou clientes inventados. Só os oficiais: +320 empresas, +R$47 milhões gerados, 1.800+ vendedores capacitados.
- A página tem alcance orgânico baixo; recomenda-se que Geovane e o time repostem/comentem nas primeiras horas.

## Técnico
- Pasta: linkedin/posts/AAAA-MM-DD_slug/ com post.txt (texto) e, se houver, slides.json + PNGs + documento.pdf.
- Documento: PNGs do render.py juntados num PDF (Pillow, save_all). No Buffer: assets [{"document": {"url": <pdf raw com SHA>, "title": <título>, "thumbnailUrl": <01.png raw com SHA>}}].
- Canal Buffer LinkedIn: 69d1d5e4031bfa423ccee02f (organização 69d1d4c5ad39170ebb426745).
