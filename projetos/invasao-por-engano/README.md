# Invasão por Engano

Jogo 2D em **Python + Pygame** para a disciplina de Linguagem de Programação
Aplicada (UNINTER). Você é **Nivaldo**, técnico de rádio da cidade fictícia
de **Estação Aurora**. Ao consertar o rádio comunitário, sua mensagem
*"favor ignorar o chiado"* é mal interpretada por alienígenas como um desafio
de guerra. Sem exército e sem nada fixo para defender, Nivaldo decola com a
nave de manutenção improvisada para impedir que as três ondas de drones
alcancem a cidade.

## Como jogar

- **Movimento** — setas ou WASD (os quatro sentidos)
- **Atirar** — espaço
- **Pausar** — P
- **Silenciar** — M

Sobreviva às três ondas. Os drones entram pela direita e avançam para a
esquerda; cada drone que cruza a borda esquerda atinge Estação Aurora e
custa 1 vida. A nave tem 3 pontos de vida: você perde 1 ao ser atingido por
um tiro alienígena, ao colidir com um drone ou quando um drone escapa para a
cidade. Cada drone abatido rende 10 pontos.

As ondas:
1. **1ª onda** — 4 drones lentos (verdes)
2. **2ª onda** — 6 drones com oscilação vertical (violetas)
3. **3ª onda** — 8 drones mais rápidos (vermelhos)

Entre as ondas, diálogos de Nivaldo avançam a história (com um toque de
humor: "Et Bilu, você tinha razão: busque conhecimento...", "o nível de
misantropia interplanetária bateu quatro", "agora vai ou racha, Estação
Aurora").

## Direção visual

O jogo é renderizado diretamente em `960x540`; os sprites pixel art são
autorais, ampliados por vizinho mais próximo (sem suavização) para manter os
pixels nítidos. O cenário de Estação Aurora tem camadas em parallax (serras,
prédios, telhados e fios) para transmitir movimento horizontal durante o
combate. A interface usa a linguagem de um painel de rádio: azul-noite,
verde de transmissão e alertas vermelhos na borda quando um drone se
aproxima da cidade.

## Instalação e execução

```bash
pip install -r requirements.txt
python jogo.py
```

## Gerar o executável (Windows)

```bash
pip install pyinstaller
pyinstaller --onefile --noconsole --name InvasaoPorEngano \
  --icon assets/icone.ico --add-data "assets;assets" jogo.py
```

O executável fica em `dist/`. Sons, ícone e sprites são gerados por código
(`gera_sons.py`, `gera_icone.py` e `gera_sprites.py`).

## Testes

```bash
python jogo.py --selftest
```

Roda a lógica sem abrir janela (modo `dummy` do SDL) e verifica que o jogo
progride pelas ondas até um fim de partida sem erros.

## Licença

MIT — veja `LICENSE`.