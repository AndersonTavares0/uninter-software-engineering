"""Gera sprites pixel art originais para Invasao Por Engano.

Os desenhos sao criados em resolucao baixa e ampliados pelo jogo sem
suavizacao. A identidade visual e de oficina de radio retrofuturista:
Cleberson pilota sucata de manutencao e os inimigos sao naves alienigenas
de reconhecimento, ataque e interceptacao.
"""

import os

import pygame


PASTA_SAIDA = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets", "sprites"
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
    """Nave de manutencao remendada, pilotavel por pura insistencia."""
    superficie = pygame.Surface((34, 20), pygame.SRCALPHA)
    chama = 5 if frame else 2
    pygame.draw.polygon(superficie, LARANJA, [(1, 7), (1 + chama, 6), (1 + chama, 10), (0, 10)])
    pygame.draw.polygon(superficie, CHAMA, [(0, 8), (chama, 8), (chama - 1, 10), (1, 10)])
    pygame.draw.polygon(superficie, CONTORNO, [(6, 7), (18, 4), (27, 7), (32, 9), (27, 17), (12, 16), (6, 13)])
    pygame.draw.polygon(superficie, ACO, [(7, 8), (18, 6), (26, 8), (29, 10), (25, 15), (12, 14), (7, 12)])
    pygame.draw.polygon(superficie, ACO_CLARO, [(20, 7), (27, 9), (24, 11), (18, 10)])
    pygame.draw.polygon(superficie, CONTORNO, [(13, 3), (21, 2), (25, 7), (14, 8)])
    pygame.draw.polygon(superficie, VIDRO, [(15, 4), (20, 3), (23, 6), (16, 6)])
    pygame.draw.line(superficie, VIDRO_CLARO, (16, 4), (20, 4), 1)
    # Canhao de pulso improvisado apontado para a direita
    pygame.draw.rect(superficie, CONTORNO, (27, 9, 7, 4))
    pygame.draw.rect(superficie, ACO_CLARO, (29, 10, 5, 2))
    pygame.draw.rect(superficie, VIDRO_CLARO if frame else VIDRO, (32, 10, 2, 2))
    # Lanterna e silver tape segurando o casco
    pygame.draw.circle(superficie, BRANCO, (25, 14), 2)
    pygame.draw.line(superficie, FITA, (10, 7), (15, 15), 2)
    pygame.draw.line(superficie, FITA, (9, 8), (14, 16), 1)
    # Fios e mancha de cafe no painel
    pygame.draw.line(superficie, VERMELHO, (17, 14), (20, 18), 1)
    pygame.draw.circle(superficie, (120, 73, 42), (19, 7), 1)
    return superficie


def drone_verde(frame):
    """Sonda alienigena pequena de reconhecimento."""
    base = (100, 190, 92)
    claro = (176, 240, 145)
    escuro = (47, 110, 67)
    superficie = pygame.Surface((26, 16), pygame.SRCALPHA)
    pygame.draw.polygon(superficie, CONTORNO, [(2, 8), (7, 4), (17, 4), (24, 8), (20, 13), (7, 13)])
    pygame.draw.polygon(superficie, base, [(5, 8), (8, 6), (16, 6), (21, 8), (18, 11), (8, 11)])
    pygame.draw.polygon(superficie, claro, [(8, 6), (14, 6), (17, 8), (10, 8)])
    pygame.draw.rect(superficie, escuro, (17, 9, 4, 2))
    pygame.draw.circle(superficie, BRANCO if frame else VERMELHO, (18, 6), 1)
    pygame.draw.polygon(superficie, escuro, [(5, 12), (9, 12), (7, 16), (5, 16)])
    pygame.draw.polygon(superficie, escuro, [(17, 12), (21, 12), (23, 16), (21, 16)])
    pygame.draw.line(superficie, claro, (9, 4), (7, 1), 1)
    pygame.draw.circle(superficie, claro, (7, 1), 1)
    return superficie


def drone_violeta(frame):
    """Interceptador alienigena leve com asas inclinadas."""
    base = (151, 105, 215)
    claro = (211, 175, 250)
    escuro = (76, 48, 128)
    superficie = pygame.Surface((28, 17), pygame.SRCALPHA)
    pygame.draw.polygon(superficie, CONTORNO, [(2, 8), (10, 5), (18, 6), (27, 3), (23, 10), (27, 15), (17, 12), (9, 14)])
    pygame.draw.polygon(superficie, base, [(6, 8), (11, 7), (18, 8), (23, 5), (21, 10), (23, 13), (17, 11), (10, 12)])
    pygame.draw.polygon(superficie, escuro, [(13, 7), (19, 8), (17, 11), (12, 10)])
    pygame.draw.rect(superficie, claro, (14, 8, 3, 1))
    pygame.draw.line(superficie, claro, (8, 6), (3, 2), 1)
    pygame.draw.line(superficie, claro, (20, 12), (26, 16), 1)
    return superficie


def drone_vermelho(frame):
    """Caca alienigena rapido com nariz pontudo e dois canhoes."""
    base = (215, 79, 83)
    claro = (255, 153, 143)
    escuro = (126, 41, 55)
    superficie = pygame.Surface((27, 17), pygame.SRCALPHA)
    pygame.draw.polygon(superficie, CONTORNO, [(1, 9), (8, 3), (20, 3), (26, 8), (20, 14), (8, 14)])
    pygame.draw.polygon(superficie, base, [(5, 9), (9, 5), (19, 5), (22, 8), (19, 11), (9, 12)])
    pygame.draw.polygon(superficie, escuro, [(13, 5), (19, 6), (21, 8), (14, 9)])
    pygame.draw.rect(superficie, claro, (15, 6, 4, 1))
    pygame.draw.rect(superficie, CONTORNO, (0, 5, 7, 2))
    pygame.draw.rect(superficie, CONTORNO, (0, 11, 7, 2))
    pygame.draw.rect(superficie, claro, (1, 6, 4, 1))
    pygame.draw.rect(superficie, claro, (1, 11, 4, 1))
    pygame.draw.circle(superficie, BRANCO if frame else VERMELHO, (21, 4), 1)
    return superficie


def drone_dourado(frame):
    """Cruzador alienigena pesado de casco largo."""
    base = (222, 164, 48)
    claro = (255, 225, 118)
    escuro = (126, 79, 30)
    superficie = pygame.Surface((29, 18), pygame.SRCALPHA)
    pygame.draw.polygon(superficie, CONTORNO, [(1, 9), (5, 4), (23, 3), (28, 8), (24, 15), (5, 15)])
    pygame.draw.polygon(superficie, base, [(4, 9), (7, 6), (22, 5), (25, 8), (22, 12), (7, 13)])
    pygame.draw.polygon(superficie, escuro, [(10, 6), (17, 6), (20, 10), (16, 12), (10, 11)])
    pygame.draw.circle(superficie, claro if frame else (255, 239, 166), (15, 7), 2)
    pygame.draw.circle(superficie, VERMELHO, (22, 7), 1)
    pygame.draw.polygon(superficie, claro, [(5, 13), (9, 13), (7, 18), (4, 18)])
    pygame.draw.polygon(superficie, claro, [(20, 13), (24, 13), (27, 18), (24, 18)])
    return superficie


def drone_ciano(frame):
    """Interceptor alienigena final, estreito e angular."""
    base = (61, 185, 194)
    claro = (155, 249, 240)
    escuro = (28, 85, 119)
    superficie = pygame.Surface((30, 18), pygame.SRCALPHA)
    pygame.draw.polygon(superficie, CONTORNO, [(1, 9), (9, 3), (18, 3), (29, 8), (20, 15), (10, 14)])
    pygame.draw.polygon(superficie, base, [(5, 9), (10, 5), (17, 5), (25, 8), (19, 12), (11, 12)])
    pygame.draw.polygon(superficie, escuro, [(11, 6), (17, 6), (21, 9), (16, 10), (11, 9)])
    pygame.draw.rect(superficie, claro, (12, 7, 6, 2))
    pygame.draw.rect(superficie, BRANCO if frame else claro, (14, 7, 2, 1))
    pygame.draw.line(superficie, claro, (9, 4), (4, 0), 1)
    pygame.draw.line(superficie, claro, (19, 4), (25, 0), 1)
    pygame.draw.circle(superficie, claro, (4, 0), 1)
    pygame.draw.circle(superficie, claro, (25, 0), 1)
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
