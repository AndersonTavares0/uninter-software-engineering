=========================================================
 INVASÃO POR ENGANO
 Jogo 2D em Python + Pygame
 Disciplina: Linguagem de Programação Aplicada - UNINTER
=========================================================

ENREDO
------
Na cidade fictícia de Estação Aurora, o técnico de rádio Nivaldo
conserta o rádio comunitário, que só transmite previsão do tempo e
músicas antigas. Durante o reparo, ele aperta o botão errado e manda
para o espaço a mensagem:

  "Quem estiver ouvindo, favor ignorar o chiado."

Uma frota de alienígenas interpreta a mensagem como um desafio formal
de guerra e envia três ondas de drones para atacar a cidade. Sem
exército, Nivaldo entra na única nave disponível - uma nave de
manutenção adaptada com lanternas, fita isolante e um canhão de pulso
improvisado - e decola para abater os drones antes que alcancem
Estação Aurora.

CONTROLES
---------
  A ou Seta Esquerda    -> mover para a esquerda
  D ou Seta Direita     -> mover para a direita
  W ou Seta Cima        -> subir
  S ou Seta Baixo       -> descer
  ESPAÇO                -> atirar
  P                     -> pausar / continuar
  M                     -> ligar / desligar o som (mudo)
  ESC                   -> voltar ao menu ou sair

OBJETIVO
--------
Sobreviva às TRÊS ONDAS de naves alienígenas que entram pela direita
e avançam horizontalmente para a esquerda. Cada drone que cruza a
borda esquerda atinge Estação Aurora e custa 1 vida. A nave tem 3
pontos de vida: você perde 1 ao ser atingido por um tiro alienígena,
ao colidir com uma nave inimiga ou quando um drone escapa para a
cidade. Cada drone abatido rende 10 pontos, mostrados no placar.

As ondas:
  1a onda: 4 drones lentos (verdes)
  2a onda: 6 drones com movimento vertical (violetas)
  3a onda: 8 drones mais rápidos (vermelhos)

Entre as ondas, Nivaldo comenta a confusão com diálogos e um toque de
humor: "Et Bilu, você tinha razão: busque conhecimento...", "o nível
de misantropia interplanetária bateu quatro", "agora vai ou racha,
Estação Aurora".

DIREÇÃO VISUAL
--------------
O jogo é um shooter horizontal em pixel art renderizado diretamente em
960x540. Os sprites (nave de Nivaldo, os três drones e os tiros) são
artes originais ampliadas sem suavização por gera_sprites.py; as
referências de pixel art serviram apenas como inspiração, sem copiar
assets de terceiros. O cenário de Estação Aurora tem camadas em
parallax (serras, prédios, telhados e fios) e alertas vermelhos na
borda quando um drone se aproxima da cidade.

VITÓRIA
-------
Elimine as três ondas e o mal-entendido se encerra:
"Os alienígenas descobriram que a mensagem era só chiado."

DERROTA
-------
Se a vida chegar a zero, os drones alcançam a cidade:
"Nivaldo: 'Eu só queria consertar o rádio do tempo...'"

COMO ABRIR O JOGO
-----------------
1. Extraia o conteúdo do arquivo ZIP para uma pasta no seu computador.
2. Abra a pasta e dê dois cliques em InvasaoPorEngano.exe.
3. Não é preciso instalar Python nem Pygame: o executável já inclui os
   sons e sprites necessários.

Alternativa (para quem tem Python instalado):
  pip install pygame
  python jogo.py

DICAS DE APRESENTAÇÃO
---------------------
- Use as setas para mostrar o movimento e o ESPAÇO para o tiro.
- Mostre que o ESC volta ao menu.
- Mostre os diálogos entre ondas e a tela final de vitória ou derrota.