=========================================================
 OPERAÇÃO SINAL PERDIDO
 Jogo 2D em Python + Pygame
 Disciplina: Linguagem de Programação Aplicada - UNINTER
=========================================================

ENREDO
------
Na pequena cidade fictícia de Serenópolis do Norte, o técnico de
rádio Nivaldo tenta consertar a antena comunitária, que só transmite
previsão do tempo e músicas antigas. Durante o reparo, ele aperta o
botão errado e manda para o espaço a mensagem:

  "Quem estiver ouvindo, favor ignorar o chiado."

Uma frota de alienígenas interpreta a mensagem como um desafio formal
de guerra e envia pequenas naves para capturar a antena, que eles
acreditam ser uma arma secreta da Terra. Nivaldo entra na única nave
disponível - uma nave de manutenção adaptada com lanternas, fita
isolante e um canhão de pulso improvisado - para defender a antena.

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
Proteja a antena de Serenópolis, visível no lado esquerdo da rota de
combate. Elimine as TRÊS ONDAS de naves alienígenas que entram pela
direita e avançam horizontalmente até ela. A nave tem 3 pontos de vida: você
perde 1 ao ser atingido por um tiro alienígena, ao colidir com uma
nave inimiga ou quando um drone alcança a antena sem ser abatido.
Cada drone abatido rende 10 pontos de "sinal recuperado", mostrados
no placar.

As ondas:
  1a onda: 4 drones lentos - "Acho que eles entenderam errado."
  2a onda: 6 drones com movimento lateral - "Não deixa eles
           chegarem perto da antena!"
  3a onda: 8 drones mais rápidos - "Depois disso eu nunca mais
            conserto rádio de madrugada."

DIREÇÃO VISUAL
---------------
O jogo é um shooter horizontal em pixel art. O cenário de Serenópolis tem
camadas em parallax (serras, prédios, telhados e fios), criando sensação
de movimento durante o voo. A nave de Nivaldo, os drones, os tiros e a
Antena são sprites originais gerados por gera_sprites.py; referências de
pixel art foram usadas somente como inspiração, sem copiar assets de
terceiros.

VITÓRIA
-------
Elimine as três ondas e o sinal será cancelado:
"Os alienígenas descobriram que a mensagem era só chiado.
 A antena de Serenópolis está salva."

DERROTA
-------
Se a vida chegar a zero:
"Os alienígenas levaram a antena. Agora a cidade só recebe
 sinal de outro planeta."

COMO ABRIR O JOGO
-----------------
1. Extraia o conteúdo do arquivo ZIP para uma pasta no seu computador.
2. Abra a pasta e dê dois cliques em OperacaoSinalPerdido.exe.
3. Não é preciso instalar Python nem Pygame: o executável já inclui os
   sons e sprites necessários.

Alternativa (para quem tem Python instalado):
  pip install pygame
  python jogo.py

DICAS DE APRESENTAÇÃO
---------------------
- Use as setas para mostrar o movimento e o ESPAÇO para o tiro.
- Mostre que o ESC volta ao menu.
- Mostre as três ondas e a tela final de vitória ou derrota.
