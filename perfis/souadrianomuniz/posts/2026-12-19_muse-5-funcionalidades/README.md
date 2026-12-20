# 2026-12-19 — Muse: 5 funcionalidades (carrossel animado, pedido do Adriano)
Adaptação do carrossel da V4 (9 slides enviados pelo Adriano em 19/12) com o mesmo conteúdo, layout novo na identidade do perfil
(preto, branco, vinho #A6192E, Playfair + Oswald) e monograma "AM" no lugar da logo. Sem imagens geradas por IA: ilustrações do
original trocadas por elementos desenhados (balões, cards, painel sem números, calendário, permissões) e fotos reais do Adriano
(capa: 1U-4lkRje02FlIYZ6luvgOb8Nt__0RW0v; slide 9: 1YtKmFpCueIqMRV-JyGsL2h0w4nDIfaQi).
Slide 05: o original repetia o título "Agenda no automático"; aqui virou "Spaces".
Gerar: `python3 perfis/souadrianomuniz/render_motion.py perfis/souadrianomuniz/posts/2026-12-19_muse-5-funcionalidades`
Saída: 01–09.png (estático), 01–09.mp4 (cada slide animado, 4,6 s) e reel.mp4 (~41 s). PNG/MP4 ficam fora do Git.

## Versão final (pedido do Adriano, 19/12): personagens do Muse + copy original
`python3 perfis/souadrianomuniz/render_muse.py perfis/souadrianomuniz/posts/2026-12-19_muse-5-funcionalidades`
Fundo claro neutro, grafite e vinho, monograma AM; ilustrações recortadas dos prints do post original (assets/muse-v4/, fora do Git);
sem foto do Adriano. Os PNGs desta pasta são desta versão (a versão escura animada continua em render_motion.py).

## Versão final 2 (revisão do Adriano, 19/12): nada de V4, linguagem dele, cores dele
`python3 perfis/souadrianomuniz/render_muse_dark.py perfis/souadrianomuniz/posts/2026-12-19_muse-5-funcionalidades`
Fundo preto/vinho, Playfair + Oswald, monograma AM. Copy reescrita em primeira pessoa, sem V4 (o slide do código V4 virou CTA de comentário).
Personagens: Muse na mesa (fundo removido, logos apagadas por inpainting), Muse dando de ombros, close dos óculos, avatar do chat
e a tela do Gmail. Ficaram de fora as ilustrações com logo V4 grande ou fantasia de personagem conhecido (Homem-Aranha, Homem de Ferro).
