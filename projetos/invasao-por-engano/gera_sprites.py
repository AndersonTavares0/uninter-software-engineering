# -*- coding: utf-8 -*-
"""Gera sprites pixel art originais para Invasao Por Engano.

Os desenhos sao criados em resolucao baixa e ampliados pelo jogo sem
suavizacao. A identidade visual e de oficina de radio retrofuturista:
Cleberson pilota sucata de manutencao e os inimigos sao aparelhos alienigenas
de interferencia, nao naves de guerra genericas.
"""

import os

import pygame


PASTA_SAIDA = os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "assets", "sprites"
)

CONTORNO = (16, 20, 36)
ACO_ESCURO = (47, 67, 105)
ACO = (92, 137, 187)
ACO_CLARO = (170, 205, 232)
VIDRO = (80, 165, 205)
VIDRO_CLARO = (160, 240, 255)
FITA = (244, 205, 68)
LARANJA = (240, 139, 46)
CHAMA = (255, 224, 100)
BRANCO = (242, 248, 255)
VERMELHO = (246, 77, 74)


def salvar(nome, superficie):
    caminho = os.path.join(PASTA_SAIDA, nome)
    pygame.image.save(superficie, caminho)
    print("OK ->", os.path.relpath(caminho))


def nave(frame):
    """Veiculo-oficina assimetrico de Cleberson, nao uma nave de combate."""
    superficie = pygame.Surface((34, 20), pygame.SRCALPHA)
    chama = 4 if frame else 2
    pygame.draw.rect(superficie, LARANJA, (1, 6, chama, 3))
    pygame.draw.rect(superficie, CHAMA, (0, 7, chama, 1))
    pygame.draw.rect(superficie, LARANJA, (2, 14, chama + 1, 3))
    pygame.draw.rect(superficie, CHAMA, (1, 15, chama, 1))
    # Corpo de carrinho de manutencao com frente quadrada e traseira baixa.
    pygame.draw.rect(superficie, CONTORNO, (7, 7, 24, 10))
    pygame.draw.rect(superficie, ACO, (8, 8, 22, 8))
    pygame.draw.rect(superficie, ACO_CLARO, (21, 9, 8, 2))
    pygame.draw.rect(superficie, ACO_ESCURO, (9, 13, 12, 3))
    # Cabine deslocada e carretel de cabo no teto.
    pygame.draw.rect(superficie, CONTORNO, (12, 2, 10, 7))
    pygame.draw.rect(superficie, VIDRO, (14, 3, 7, 4))
    pygame.draw.rect(superficie, VIDRO_CLARO, (15, 3, 4, 1))
    pygame.draw.circle(superficie, FITA, (27, 4), 4)
    pygame.draw.circle(superficie, CONTORNO, (27, 4), 2)
    pygame.draw.line(superficie, FITA, (27, 1), (31, 0), 1)
    # Farol e fita isolante visiveis na lateral.
    pygame.draw.circle(superficie, BRANCO, (30, 12), 2)
    pygame.draw.line(superficie, FITA, (10, 8), (14, 16), 2)
    pygame.draw.rect(superficie, CONTORNO, (30, 9, 4, 5))
    pygame.draw.rect(superficie, ACO_CLARO, (31, 10, 3, 2))
    return superficie


def drone_verde(frame):
    """Sonda alienigena: um sintonizador flutuante com dois pes."""
    base = (100, 190, 92)
    claro = (176, 240, 145)
    escuro = (47, 110, 67)
    superficie = pygame.Surface((26, 16), pygame.SRCALPHA)
    pygame.draw.rect(superficie, CONTORNO, (4, 4, 18, 9))
    pygame.draw.rect(superficie, base, (5, 5, 16, 7))
    pygame.draw.rect(superficie, claro, (7, 6, 6, 2))
    pygame.draw.rect(superficie, escuro, (15, 8, 5, 3))
    pygame.draw.circle(superficie, BRANCO if frame else VERMELHO, (18, 6), 1)
    pygame.draw.line(superficie, escuro, (7, 13), (5, 16), 1)
    pygame.draw.line(superficie, escuro, (19, 13), (21, 16), 1)
    pygame.draw.rect(superficie, claro, (1, 7, 4, 2))
    pygame.draw.line(superficie, claro, (22, 4), (25, 1), 1)
    return superficie


def drone_violeta(frame):
    """Interferidor violeta: toca-fitas alienigena com bobinas expostas."""
    base = (151, 105, 215)
    claro = (211, 175, 250)
    escuro = (76, 48, 128)
    superficie = pygame.Surface((28, 17), pygame.SRCALPHA)
    pygame.draw.rect(superficie, CONTORNO, (3, 4, 22, 10))
    pygame.draw.rect(superficie, base, (4, 5, 20, 8))
    pygame.draw.circle(superficie, escuro, (9, 9), 4)
    pygame.draw.circle(superficie, claro, (9, 9), 2)
    pygame.draw.circle(superficie, escuro, (19, 9), 4)
    pygame.draw.circle(superficie, claro, (19, 9), 2)
    pygame.draw.rect(superficie, BRANCO if frame else claro, (13, 7, 2, 4))
    pygame.draw.line(superficie, claro, (4, 4), (1, 1), 1)
    pygame.draw.line(superficie, claro, (23, 13), (27, 16), 1)
    return superficie


def drone_vermelho(frame):
    """Emissor vermelho: caixa de som alienigena com pulsos laterais."""
    base = (215, 79, 83)
    claro = (255, 153, 143)
    escuro = (126, 41, 55)
    superficie = pygame.Surface((27, 17), pygame.SRCALPHA)
    pygame.draw.rect(superficie, CONTORNO, (3, 2, 20, 14))
    pygame.draw.rect(superficie, base, (5, 4, 16, 10))
    pygame.draw.rect(superficie, escuro, (7, 6, 12, 6))
    onda = 7 if frame else 6
    pygame.draw.line(superficie, claro, (9, 9), (onda, 6), 1)
    pygame.draw.line(superficie, claro, (onda, 6), (onda - 1, 12), 1)
    pygame.draw.rect(superficie, CONTORNO, (0, 5, 5, 2))
    pygame.draw.rect(superficie, CONTORNO, (0, 10, 5, 2))
    pygame.draw.rect(superficie, claro, (1, 6, 3, 1))
    pygame.draw.rect(superficie, claro, (1, 10, 3, 1))
    pygame.draw.circle(superficie, BRANCO if frame else VERMELHO, (22, 3), 1)
    return superficie


def drone_dourado(frame):
    """Repetidor dourado: modulo pesado com lampadas penduradas."""
    base = (222, 164, 48)
    claro = (255, 225, 118)
    escuro = (126, 79, 30)
    superficie = pygame.Surface((29, 18), pygame.SRCALPHA)
    pygame.draw.rect(superficie, CONTORNO, (3, 3, 23, 12))
    pygame.draw.rect(superficie, base, (5, 5, 19, 8))
    pygame.draw.rect(superficie, escuro, (8, 7, 5, 4))
    pygame.draw.rect(superficie, escuro, (16, 7, 5, 4))
    pygame.draw.circle(superficie, claro if frame else (255, 239, 166), (14, 6), 2)
    pygame.draw.circle(superficie, VERMELHO, (21, 6), 1)
    pygame.draw.line(superficie, claro, (7, 15), (5, 18), 1)
    pygame.draw.line(superficie, claro, (22, 15), (25, 18), 1)
    pygame.draw.circle(superficie, claro, (5, 18), 1)
    pygame.draw.circle(superficie, claro, (25, 18), 1)
    return superficie


def drone_ciano(frame):
    """Monitor ciano: aparelho de tubo com antenas e tela pulsante."""
    base = (61, 185, 194)
    claro = (155, 249, 240)
    escuro = (28, 85, 119)
    superficie = pygame.Surface((30, 18), pygame.SRCALPHA)
    pygame.draw.rect(superficie, CONTORNO, (4, 3, 20, 13))
    pygame.draw.rect(superficie, base, (6, 5, 16, 9))
    pygame.draw.rect(superficie, escuro, (8, 7, 12, 5))
    pygame.draw.rect(superficie, claro, (10, 8, 8, 3))
    pygame.draw.rect(superficie, BRANCO if frame else claro, (13, 8, 3, 1))
    pygame.draw.line(superficie, claro, (8, 3), (5, 0), 1)
    pygame.draw.line(superficie, claro, (20, 3), (24, 0), 1)
    pygame.draw.circle(superficie, claro, (5, 0), 1)
    pygame.draw.circle(superficie, claro, (24, 0), 1)
    pygame.draw.rect(superficie, escuro, (1, 8, 4, 3))
    pygame.draw.rect(superficie, escuro, (24, 8, 5, 3))
    return superficie


def tiro_jogador():
    superficie = pygame.Surface((8, 4), pygame.SRCALPHA)
    pygame.draw.rect(superficie, (58, 145, 180), (0, 1, 8, 2))
    pygame.draw.rect(superficie, (130, 255, 255), (1, 1, 6, 2))
    pygame.draw.rect(superficie, BRANCO, (3, 1, 3, 2))
    return superficie


def tiro_inimigo():
    superficie = pygame.Surface((7, 7), pygame.SRCALPHA)
    pygame.draw.circle(superficie, (104, 38, 122), (3, 3), 3)
    pygame.draw.circle(superficie, (255, 94, 221), (3, 3), 2)
    pygame.draw.circle(superficie, BRANCO, (2, 2), 1)
    return superficie


def main():
    os.makedirs(PASTA_SAIDA, exist_ok=True)
    salvar("nave_0.png", nave(0))
    salvar("nave_1.png", nave(1))
    salvar("drone_verde_0.png", drone_verde(0))
    salvar("drone_verde_1.png", drone_verde(1))
    salvar("drone_violeta_0.png", drone_violeta(0))
    salvar("drone_violeta_1.png", drone_violeta(1))
    salvar("drone_vermelho_0.png", drone_vermelho(0))
    salvar("drone_vermelho_1.png", drone_vermelho(1))
    salvar("drone_dourado_0.png", drone_dourado(0))
    salvar("drone_dourado_1.png", drone_dourado(1))
    salvar("drone_ciano_0.png", drone_ciano(0))
    salvar("drone_ciano_1.png", drone_ciano(1))
    salvar("tiro_jogador.png", tiro_jogador())
    salvar("tiro_inimigo.png", tiro_inimigo())


if __name__ == "__main__":
    pygame.init()
    main()
    pygame.quit()
