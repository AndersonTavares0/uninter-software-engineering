# Invasão por Engano

Jogo 2D em **Python + Pygame** para a disciplina de Linguagem de Programação
Aplicada (UNINTER). Você é **Cleberson**, técnico de rádio da cidade fictícia
de **Estação Aurora**. Ao consertar o rádio comunitário, sua mensagem
*"favor ignorar o chiado"* é mal interpretada por alienígenas como um desafio
de guerra. Sem exército e sem nada fixo para defender, Cleberson decola com a
nave de manutenção improvisada para impedir que as cinco fases de drones
alcancem a cidade.

## Como jogar

- **Movimento** — setas ou WASD (os quatro sentidos)
- **Atirar** — espaço
- **Pausar** — P
- **Silenciar** — M
- **Avançar diálogos** — espaço, Enter ou clique
- **Voltar ao menu** — Esc

Durante a partida, os controles permanecem visíveis na faixa inferior da tela.

Sobreviva às cinco fases. Os drones entram pela direita e avançam para a
esquerda; cada drone que cruza a borda esquerda atinge Estação Aurora e
custa 1 vida. A nave começa com 3 vidas e pode chegar a 4: na 3ª fase surge
um único **kit de manutenção** — colete-o para ganhar +1 vida (sem excesso;
um por partida, só se ainda não estiver com vida máxima). O HUD mostra sempre
três corações; depois da coleta, exibe o selo `REPARO EXTRA`. Você perde 1 vida
ao ser atingido por tiro alienígena, ao colidir com um drone ou quando um
drone escapa para a cidade. Cada drone abatido rende 10 pontos.

As fases:
1. **1ª fase** — 4 sondas lentas (verdes)
2. **2ª fase** — 5 drones com oscilação vertical (violetas)
3. **3ª fase** — 6 caças mais rápidos (vermelhos)
4. **4ª fase** — 7 drones pesados (dourados)
5. **5ª fase** — 8 interceptadores (cianos)

Antes de cada fase e nos encerramentos, diálogos pausados de Cleberson e da
Central Aurora avançam a história. O jogador controla o ritmo com espaço,
Enter ou clique. As falas têm quebra automática e indicador `1/2`, com vozes
distintas — Cleberson improvisado e ansioso, Central Aurora burocrática e
seca — e humor próprio do universo (sem depender de memes externos).

## Direção visual

O jogo é renderizado diretamente em `960x540`; os sprites pixel art são
autorais, ampliados por vizinho mais próximo (sem suavização) para manter os
pixels nítidos. A nave de Cleberson e cinco famílias de inimigos são geradas
por código próprio. Os retratos de Cleberson e da Central Aurora e o kit de
manutenção vêm de `tools/gera_ui.py` e ficam em `assets/ui/`. Os sons também
são sintetizados pelo projeto: a trilha usa camadas suaves de baixo, acordes,
ritmo discreto e ruído de rádio; os tiros têm pulsos curtos e timbres distintos
para não cansar durante o disparo repetido. A nave de Cleberson é uma nave de manutenção
assimétrica, remendada com silver tape, fios expostos e peças reaproveitadas;
os inimigos têm silhuetas de naves alienígenas de reconhecimento, ataque,
cruzeiro e interceptação, não de equipamentos. O cenário de Estação Aurora é
uma cidade costeira tropical fictícia, com montanhas arredondadas, baía, skyline,
morros, palmeiras, telhados e fios em camadas de
parallax para transmitir movimento
horizontal durante o combate. A interface usa a linguagem de um painel de
rádio: azul-noite, verde de transmissão e alertas vermelhos na borda quando
um drone se aproxima da cidade.

Não são usados sprites, sons ou imagens externos. Os geradores de arte e som
estão no próprio projeto e os detalhes de autoria estão em `docs/CREDITOS.md`.

## Vitória e derrota

- **Vitória** — sobreviva às cinco fases.
- **Derrota** — perca todas as vidas (começa com 3, máximo 4 com o kit da 3ª fase).

## Instalação e execução

```bash
pip install -r requirements.txt
python src/jogo.py
```

## Gerar o executável (Windows)

```bash
pip install pyinstaller
pyinstaller --onefile --noconsole --name InvasaoPorEngano \
  --icon assets/icone.ico --add-data "assets;assets" src/jogo.py
```

O executável fica em `dist/`. Sons, ícone, sprites e interface são gerados
por código (`tools/gera_sons.py`, `tools/gera_icone.py`, `tools/gera_sprites.py`
e `tools/gera_ui.py`).

Para a entrega, `InvasaoPorEngano.zip` contém:

```text
InvasaoPorEngano.exe
assets/
README.md
CREDITOS.md
```

O executável foi gerado com `--onefile` e `--noconsole`. Ele funciona no
Windows sem instalar Python, Pygame ou outras dependências.

## Testes

```bash
python src/jogo.py --selftest
```

Roda a lógica sem abrir janela (modo `dummy` do SDL) e verifica que o jogo
progride pelas cinco fases, incluindo as cenas de diálogo, até uma vitória.
Também valida quebra de texto, retratos e o kit único de vida extra. O HUD
mantém três corações, só mostra o indicador de reparo após a coleta e mantém
as instruções de controle visíveis durante o gameplay.

## Licença

MIT — veja `LICENSE`.
