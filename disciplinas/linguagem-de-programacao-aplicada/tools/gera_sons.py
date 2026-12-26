"""
Gera os efeitos sonoros originais do jogo "Invasão por Engano".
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
        os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets", "sons", nome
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
    """Pulso curto e macio do canhao improvisado de Cleberson."""
    corpo = seno_com_sweep(420.0, 170.0, 0.095, volume=0.20)
    brilho = seno_com_sweep(980.0, 520.0, 0.045, volume=0.08)
    estalo = seno_com_sweep(1800.0, 900.0, 0.018, volume=0.035)
    return misturar(corpo, brilho, estalo)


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
    """Pulso grave de nave alienigena, separado do tiro do jogador."""
    corpo = seno_com_sweep(240.0, 95.0, 0.105, volume=0.13)
    interferencia = ruido(0.055, volume=0.035, baixo=0.72)
    return misturar(corpo, interferencia)


def fundo():
    """Trilha ambiente de radio noturno, espaçada e suave para loop."""
    bpm = 108
    batida = 60.0 / bpm
    duracao = batida * 32
    total = int(TAXA * duracao)
    baixo = [0.0] * total
    acordes = [0.0] * total
    melodia = [0.0] * total
    ritmo = [0.0] * total

    def inserir(canal, amostras, inicio):
        posicao = int(TAXA * inicio)
        for indice, valor in enumerate(amostras):
            if posicao + indice >= total:
                break
            canal[posicao + indice] += valor

    notas_baixo = [110.0, 130.81, 146.83, 98.0, 110.0, 130.81, 164.81, 98.0]
    for indice, frequencia in enumerate(notas_baixo * 2):
        inserir(baixo, nota(frequencia, batida * 1.55, volume=0.075), indice * batida * 2)

    acordes_base = [220.0, 261.63, 293.66, 196.0]
    for indice, frequencia in enumerate(acordes_base * 2):
        inserir(acordes, nota(frequencia, batida * 3.4, volume=0.035), indice * batida * 4)
        inserir(acordes, nota(frequencia * 1.5, batida * 2.8, volume=0.018), indice * batida * 4 + batida)

    frases = [
        (440.0, 0), (523.25, 2), (493.88, 5), (392.0, 8),
        (440.0, 12), (587.33, 16), (523.25, 20), (392.0, 25),
    ]
    for frequencia, batidas in frases:
        inserir(melodia, nota(frequencia, batida * 0.65, volume=0.045), batidas * batida)

    for indice in range(32):
        inicio = indice * batida
        volume = 0.018 if indice % 4 else 0.028
        inserir(ritmo, ruido(0.025, volume=volume, baixo=0.75), inicio)

    chiado = ruido(duracao, volume=0.004, baixo=0.92)
    trilha = misturar(baixo, acordes, melodia, ritmo, chiado)
    fade = int(TAXA * 0.08)
    for indice in range(fade):
        fator = min(indice / fade, (fade - 1 - indice) / fade)
        trilha[indice] *= max(0.0, fator)
        trilha[-indice - 1] *= max(0.0, fator)
    return trilha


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
