# Invasão por Engano

Jogo 2D em **Python + Pygame** para a disciplina de Fundamentos de
Programação (UNINTER). Você é **Nivaldo**, técnico de rádio de
Serenópolis do Norte. Ao consertar a antena comunitária, sua mensagem
*"favor ignorar o chiado"* é mal interpretada por alienígenas como um
desafio de guerra. Agora você precisa defender a antena contra três
ondas de drones.

## Como jogar

- **Movimento** — setas ou WASD (os quatro sentidos)
- **Atirar** — espaço
- **Pausar** — P
- **Silenciar** — M

Proteja a antena de Serenópolis. Elimine as três ondas de drones
alienígenas que descem do céu. A nave tem 3 pontos de vida: você perde
1 ao ser atingido por um tiro alienígena, ao colidir com um drone ou
quando um drone alcança a antena sem ser abatido. Cada drone abatido
rende 10 pontos de "sinal recuperado".

## Instalação e execução

```bash
pip install -r requirements.txt
python jogo.py
```

## Gerar o executável (Windows)

```bash
pip install pyinstaller
pyinstaller --onefile --noconsole --name OperacaoSinalPerdido \
  --icon assets/icone.ico --add-data "assets;assets" jogo.py
```

O executável fica em `dist/`. Sons e ícone são gerados por código
(`gera_sons.py` e `gera_icone.py`).

## Testes

```bash
python jogo.py --selftest
```

Roda a lógica sem abrir janela (modo `dummy` do SDL) e verifica que o
jogo progride pelas ondas até um fim de partida sem erros.

## Licença

MIT — veja `LICENSE`.