# CONTEXT — Operação Sinal Perdido

Glossário do domínio do projeto. Mantenha atualizado conforme os termos
são definidos. Este arquivo não é um spec nem um repositório de decisões
de implementação.

## Glossário

- **Serenópolis do Norte** — cidade fictícia onde o jogo acontece.
  Não existe: é intencionalmente genérica para evitar referência a
  cidades reais.

- **Nivaldo** — técnico de rádio da cidade. Personagem controlado pelo
  jogador. Conserta a antena comunitária e, por acidente, dispara a
  invasão.

- **A antena (a Antena)** — antena comunitária que transmite previsão
  do tempo e músicas antigas. O objeto central a defender. Os aliens a
  confundem com uma arma secreta da Terra.

- **O sinal** — a transmissão da antena. "Cancelar o sinal" é a
  condição de vitória do enredo (o que Nivaldo faria se tivesse tempo).

- **O chiado** — o ruído da transmissão. A mensagem enviada por Nivaldo
  ("favor ignorar o chiado") é o gatilho do enredo, mal interpretada
  como desafio de guerra.

- **Nave de manutenção** — a nave que Nivaldo pilota. Adaptada com
  lanternas, fita isolante e canhão de pulso improvisado. Não é uma
  nave de guerra; o humor vem da improvisação.

- **Drones / naves alienígenas** — inimigos. Pequenas naves de ataque
  que entram pela direita, oscilam verticalmente e disparam para a
  esquerda. Organizados em ondas.

- **Rota de aproximação** — faixa horizontal de combate entre os drones e
  a Antena. A Antena aparece fixa no canto esquerdo da tela; Nivaldo voa
  na rota e dispara pulsos para a direita para impedir que os drones a
  alcancem.

- **Cenário em parallax** — camadas de serras, cidade, telhados e fios que
  se deslocam em velocidades diferentes. Dá sensação de voo sem deslocar a
  Antena, que permanece como objetivo visual fixo.

- **Sprites pixel art autorais** — nave, drones, tiros e Antena gerados por
  `gera_sprites.py` em baixa resolução. Referências externas orientam apenas
  o gênero visual e não são reutilizadas pelo projeto.

- **Onda** — um grupo de inimigos. O jogo tem exatamente três ondas
  (4, 6 e 8 drones). Vitória exige eliminar as três.

- **Vida (3 pontos)** — recurso do jogador. Perde 1 ponto ao receber
  tiro inimigo ou colidir com drone. Zerar = derrota.

- **Invulnerabilidade** — período breve após levar dano em que o
  jogador não pode ser ferido de novo (representado visualmente pela
  nave piscando).

- **Sinal recuperado (pontos)** — placar do jogo. Cada drone abatido
  vale 10 pontos. Sem ranking: é apenas feedback positivo, respeitando
  a regra de não criar ranking no projeto.

- **O chiado na tela** — efeito visual de interferência de rádio
  (scanlines) exibido por um instante quando o jogador leva dano.

## Decisões registradas

- Nenhuma ADR ainda. Decisões atuais (som sintetizado, canvas lógico
  320x180 ampliado para 960x540, idioma pt-BR) são baratas de reverter e
  autoexplicativas no código; registrar apenas se algo difícil de reverter
  surgir.
