# -*- coding: utf-8 -*-
"""
Gera os efeitos sonoros originais do jogo "Operação Sinal Perdido".
Todos os sons são sintetizados por código (formas de onda), sem nenhum
arquivo externo. Saída: pasta assets/sons/*.wav
"""

import math
import os
import random
import struct
import wave

TAXA = 22050
random.seed(42)


def salvar_wav(nome, amostras):
    caminho = os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "assets", "sons", nome
    )
    os.makedirs(os.path.dirname(caminho), exist_ok=True)
    with wave.open(caminho, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(TAXA)
        dados = bytearray()
        for a in amostras:
            v = int(max(-1.0, min(1.0, a)) * 32767)
            dados += struct.pack("<h", v)
        w.writeframes(bytes(dados))
    print("OK ->", os.path.relpath(caminho))


def envolve(amostras, ataque=0.004, cauda=1.0):
    """Envelope simples: ataque curto e decaimento exponencial."""
    n_ataque = max(1, int(TAXA * ataque))
    n = len(amostras)
    for i in range(n):
        env_ataque = min(1.0, i / n_ataque)
        env_cauda = math.exp(-cauda * (i / TAXA))
        amostras[i] *= env_ataque * env_cauda
    return amostras


def seno_com_sweep(f_inicial, f_final, duracao, volume=0.5):
    """Seno com frequência variando linearmente (efeito 'zap')."""
    n = int(TAXA * duracao)
    fase = 0.0
    saida = []
    for i in range(n):
        t = i / n
        f = f_inicial + (f_final - f_inicial) * t
        fase += 2 * math.pi * f / TAXA
        saida.append(volume * math.sin(fase))
    return envolve(saida)


def ruido(duracao, volume=0.4, baixo=0.0):
    """Ruído branco com filtro passa-baixa simples (efeito 'chiado')."""
    n = int(TAXA * duracao)
    saida = []
    anterior = 0.0
    for _ in range(n):
        bruto = random.uniform(-1.0, 1.0)
        anterior = anterior * baixo + bruto * (1.0 - baixo)
        saida.append(volume * anterior)
    return envolve(saida)


def nota(frequencia, duracao, volume=0.4):
    """Nota musical senoidal pura com decaimento suave."""
    n = int(TAXA * duracao)
    fase = 0.0
    saida = []
    for i in range(n):
        fase += 2 * math.pi * frequencia / TAXA
        saida.append(volume * math.sin(fase))
    return envolve(saida, ataque=0.008, cauda=2.5)


def misturar(*canais):
    """Soma vários canais de amostras no mesmo comprimento."""
    comp = max(len(c) for c in canais)
    saida = [0.0] * comp
    for c in canais:
        for i, v in enumerate(c):
            saida[i] += v
    return [max(-1.0, min(1.0, v)) for v in saida]


def tiro():
    return seno_com_sweep(950.0, 260.0, 0.13, volume=0.45)


def clique():
    return seno_com_sweep(1300.0, 900.0, 0.05, volume=0.35)


def dano():
    """Chiado de rádio + zumbido grave: o sinal foi 'interferido'."""
    tone = seno_com_sweep(160.0, 120.0, 0.30, volume=0.4)
    static = ruido(0.30, volume=0.4, baixo=0.55)
    return misturar(tone, static)


def explosao():
    return misturar(ruido(0.45, volume=0.55, baixo=0.7), seno_com_sweep(180.0, 40.0, 0.45, volume=0.35))


def vitoria():
    """Arpejo alegre de rádio: Dó-Mi-Sol-Dó."""
    sequencia = []
    for f, d in [(523.25, 0.18), (659.25, 0.18), (783.99, 0.18), (1046.5, 0.34)]:
        sequencia += nota(f, d, volume=0.4)
        sequencia += [0.0] * int(TAXA * 0.02)
    return sequencia


def onda():
    """Chamada de início de onda: dois beeps ascendentes de rádio."""
    sequencia = []
    for f, d in [(440.0, 0.14), (554.37, 0.26)]:
        sequencia += nota(f, d, volume=0.45)
    return sequencia


def tiro_inimigo():
    """Blip rápido descendente, diferente do tiro do jogador."""
    return seno_com_sweep(500.0, 180.0, 0.09, volume=0.3)


def fundo():
    """Música de fundo em loop: melodia leve de 'rádio da cidade'."""
    # Melodia simples e alegre (escala maior)
    melodia = [
        (523.25, 0.42), (659.25, 0.42), (783.99, 0.42), (880.0, 0.42),
        (783.99, 0.42), (659.25, 0.42), (587.33, 0.42), (523.25, 0.42),
        (659.25, 0.42), (783.99, 0.42), (1046.5, 0.42), (880.0, 0.42),
        (783.99, 0.42), (587.33, 0.42), (523.25, 0.84),
    ]
    trilha = []
    for f, d in melodia:
        trilha += nota(f, d, volume=0.16)
        trilha += [0.0] * int(TAXA * 0.06)
    # Chiado suave de rádio ao fundo, bem discreto
    chiado = ruido(len(trilha) / TAXA, volume=0.03, baixo=0.6)
    return misturar(trilha, chiado)


def main():
    salvar_wav("tiro.wav", tiro())
    salvar_wav("clique.wav", clique())
    salvar_wav("dano.wav", dano())
    salvar_wav("explosao.wav", explosao())
    salvar_wav("vitoria.wav", vitoria())
    salvar_wav("onda.wav", onda())
    salvar_wav("tiro_inimigo.wav", tiro_inimigo())
    salvar_wav("fundo.wav", fundo())
    print("Efeitos sonoros gerados com sucesso.")


if __name__ == "__main__":
    main()