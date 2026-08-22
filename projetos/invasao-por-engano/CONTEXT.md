# CONTEXT — Invasão por Engano

Glossário do domínio do projeto. Mantenha atualizado conforme os termos
são definidos. Este arquivo não é um spec nem um repositório de decisões
de implementação.

## Glossário

- **Estação Aurora** — cidade fictícia onde o jogo acontece. Não existe:
  é intencionalmente genérica para evitar referência a cidades reais.

- **Cleberson** — técnico de rádio da cidade. Personagem controlado pelo
  jogador. Conserta o rádio comunitário e, por acidente, dispara a invasão.

- **O rádio comunitário** — equipamento que transmite previsão do tempo e
  músicas antigas. É o objeto do enredo (o que Cleberson consertou), mas **não
  é um objetivo de jogo**: não há nada fixo a defender.

- **O sinal** — a transmissão do rádio. "Cancelar o sinal" é o desejo de
  Cleberson; no jogo, a vitória vem de sobreviver às cinco fases.

- **O chiado** — o ruído da transmissão. A mensagem enviada por Cleberson
  ("favor ignorar o chiado") é o gatilho do enredo, mal interpretada como
  desafio de guerra.

- **Nave de manutenção** — a nave assimétrica que Cleberson pilota. Adaptada com
  lanternas, fita isolante e canhão de pulso improvisado. Não é uma nave de
  guerra; o humor vem da improvisação.

- **Drones / naves alienígenas** — inimigos. Sondas, interceptadores, caças,
  cruzadores e naves finais que entram pela direita, oscilam verticalmente
  (a partir da 2ª onda) e disparam para a esquerda. Organizados em ondas.

- **Rota de aproximação** — faixa horizontal de combate. Os drones entram
  pela direita; Cleberson voa na rota e dispara pulsos para a direita. Um drone
  que cruza a borda esquerda atinge a cidade e custa 1 vida.

- **Cenário em parallax** — camadas de montanhas arredondadas, baía, skyline
  costeiro, morros, telhados e fios que se deslocam em velocidades diferentes.
  A composição é inspirada na atmosfera do Rio de Janeiro, mas Estação Aurora
  continua fictícia e não reproduz pontos turísticos reais.

- **Alerta de borda** — faixa vermelha à esquerda que acende quando um drone
  se aproxima da cidade (feedback de perigo iminente).

- **Sprites pixel art autorais** — nave, drones e tiros gerados por
  `tools/gera_sprites.py` em baixa resolução e ampliados pelo jogo por vizinho mais
  próximo (nitidez). Referências externas orientam apenas o gênero visual e
  não são reutilizadas pelo projeto.

- **Retratos e kit (assets/ui)** — retratos de Cleberson (técnico com headset),
  da Central Aurora (terminal CRT com antena), o kit de manutenção e o
  indicador de reparo extra gerados por `tools/gera_ui.py` e ampliados por
  vizinho mais próximo.

- **Fase** — um grupo de inimigos. O jogo tem exatamente cinco fases
  (4, 5, 6, 7 e 8 inimigos). Vitória exige sobreviver a todas.

- **Vida (3 → máx. 4)** — recurso do jogador. Começa com 3, pode chegar a 4
  com um único kit de manutenção que surge na 3ª fase (se ainda não estiver
  no máximo). Perde 1 ponto ao receber tiro inimigo, colidir com drone ou
  deixar um drone escapar para a cidade. Zerar = derrota.

- **Kit de manutenção** — pickup raro que concede +1 vida. Surge no máximo
  uma vez por partida, na 3ª fase, desliza para a esquerda e desaparece se
  sair da tela. Não surge se o jogador já estiver com 4 vidas.

- **Invulnerabilidade** — período breve após levar dano em que o jogador não
  pode ser ferido de novo (representado visualmente pela nave piscando).

- **Pontos** — placar do jogo. Cada drone abatido vale 10 pontos. Sem ranking:
  é apenas feedback positivo, respeitando a regra de não criar ranking no
  projeto.

- **Diálogos** — cenas pausadas de Cleberson e da Central Aurora exibidas
  antes e depois de cada fase e nas telas finais.
  Incluem alusões sutis a memes (Et Bilu / "busque conhecimento",
  "misantropia" / "vai ou racha") sem citar nomes, manter o roteiro próprio.
  Cada fala tem até três linhas com quebra automática e indicador `1/2`.

- **O chiado na tela** — efeito visual de interferência de rádio (scanlines)
  exibido quando o jogador leva dano ou quando uma nova onda se aproxima.

- **Tiros** — o pulso do jogador é curto, grave e ciano, como um canhão
  improvisado; o tiro inimigo é mais escuro e grave, com interferência breve.
  Os dois foram desenhados para permanecerem audíveis sem dominar a música.

## Decisões registradas

- Nenhuma ADR ainda. Decisões atuais (som sintetizado, renderização direta em
  960x540 com sprites ampliados por vizinho mais próximo, idioma pt-BR,
  sobrevivência às ondas sem objeto fixo a defender) são baratas de reverter e
  autoexplicativas no código; registrar apenas se algo difícil de reverter
  surgir.
