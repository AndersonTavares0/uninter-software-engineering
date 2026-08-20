# -*- coding: utf-8 -*-
"""Gera sprites pixel art originais para Invasao Por Engano.

Os desenhos sao criados em resolucao baixa e ampliados pelo jogo sem
suavizacao. Eles foram feitos para a historia de Estacao Aurora e nao
reutilizam assets de terceiros: CraftPix serviu somente como referencia
de genero.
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
    """Nave de manutencao assimetrica de Cleberson, voltada para a direita."""
    superficie = pygame.Surface((34, 20), pygame.SRCALPHA)
    chama = 4 if frame else 2
    pygame.draw.rect(superficie, LARANJA, (1, 5, chama, 3))
    pygame.draw.rect(superficie, CHAMA, (0, 6, chama, 1))
    pygame.draw.rect(superficie, LARANJA, (1, 14, chama, 3))
    pygame.draw.rect(superficie, CHAMA, (0, 15, chama, 1))
    pygame.draw.polygon(superficie, CONTORNO,
                        [(7, 6), (18, 3), (29, 6), (33, 10), (28, 14),
                         (18, 17), (7, 14), (11, 10)])
    pygame.draw.polygon(superficie, ACO,
                        [(9, 7), (19, 5), (28, 7), (30, 10), (26, 12),
                         (18, 15), (9, 13), (13, 10)])
    pygame.draw.polygon(superficie, ACO_ESCURO, [(8, 6), (14, 1), (18, 3), (15, 8)])
    pygame.draw.polygon(superficie, ACO_ESCURO, [(10, 13), (18, 15), (15, 19), (7, 16)])
    pygame.draw.ellipse(superficie, CONTORNO, (17, 2, 10, 7))
    pygame.draw.ellipse(superficie, VIDRO, (18, 3, 8, 5))
    pygame.draw.rect(superficie, VIDRO_CLARO, (20, 3, 4, 1))
    pygame.draw.line(superficie, FITA, (12, 8), (15, 13), 2)
    pygame.draw.circle(superficie, VERMELHO, (16, 2), 1)
    pygame.draw.circle(superficie, BRANCO, (27, 10), 1)
    pygame.draw.rect(superficie, CONTORNO, (29, 8, 5, 4))
    pygame.draw.rect(superficie, ACO_CLARO, (30, 9, 4, 2))
    return superficie


def drone_verde(frame):
    """Drone explorador: disco arredondado, pequeno e veloz."""
    base = (100, 190, 92)
    claro = (176, 240, 145)
    escuro = (47, 110, 67)
    superficie = pygame.Surface((26, 16), pygame.SRCALPHA)
    pygame.draw.ellipse(superficie, CONTORNO, (3, 6, 20, 7))
    pygame.draw.ellipse(superficie, base, (4, 7, 18, 5))
    pygame.draw.ellipse(superficie, CONTORNO, (9, 2, 9, 8))
    pygame.draw.ellipse(superficie, claro, (10, 3, 7, 6))
    pygame.draw.rect(superficie, escuro, (5, 10, 4, 3))
    pygame.draw.rect(superficie, escuro, (17, 10, 4, 3))
    pygame.draw.circle(superficie, BRANCO if frame else VERMELHO, (13, 12), 1)
    pygame.draw.rect(superficie, claro, (2, 8, 3, 2))
    return superficie


def drone_violeta(frame):
    """Drone oscilante: asas varridas e nucleo violeta."""
    base = (151, 105, 215)
    claro = (211, 175, 250)
    escuro = (76, 48, 128)
    superficie = pygame.Surface((28, 17), pygame.SRCALPHA)
    pygame.draw.polygon(
        superficie, CONTORNO,
        [(2, 8), (10, 2), (17, 5), (25, 3), (27, 8), (24, 13), (16, 12), (9, 16)],
    )
    pygame.draw.polygon(
        superficie, base,
        [(3, 8), (11, 3), (17, 6), (24, 4), (26, 8), (23, 12), (16, 11), (9, 15)],
    )
    pygame.draw.polygon(superficie, escuro, [(4, 8), (11, 7), (8, 12)])
    pygame.draw.polygon(superficie, escuro, [(17, 6), (24, 5), (22, 9)])
    pygame.draw.ellipse(superficie, CONTORNO, (11, 5, 7, 7))
    pygame.draw.ellipse(superficie, claro, (12, 6, 5, 5))
    pygame.draw.circle(superficie, BRANCO if frame else claro, (14, 8), 1)
    return superficie


def drone_vermelho(frame):
    """Drone de ataque: silhueta angular com dois canhoes."""
    base = (215, 79, 83)
    claro = (255, 153, 143)
    escuro = (126, 41, 55)
    superficie = pygame.Surface((27, 17), pygame.SRCALPHA)
    pygame.draw.polygon(
        superficie, CONTORNO,
        [(1, 8), (8, 3), (20, 3), (26, 8), (20, 14), (8, 14)],
    )
    pygame.draw.polygon(
        superficie, base,
        [(3, 8), (9, 4), (19, 4), (24, 8), (19, 13), (9, 13)],
    )
    pygame.draw.polygon(superficie, escuro, [(7, 5), (13, 8), (7, 12)])
    pygame.draw.polygon(superficie, claro, [(17, 5), (22, 8), (17, 11)])
    pygame.draw.rect(superficie, CONTORNO, (0, 5, 5, 2))
    pygame.draw.rect(superficie, CONTORNO, (0, 10, 5, 2))
    pygame.draw.rect(superficie, claro, (1, 6, 3, 1))
    pygame.draw.rect(superficie, claro, (1, 10, 3, 1))
    pygame.draw.circle(superficie, BRANCO if frame else VERMELHO, (20, 8), 1)
    return superficie


def drone_dourado(frame):
    """Drone pesado com nucleo de energia e casco largo."""
    base = (222, 164, 48)
    claro = (255, 225, 118)
    escuro = (126, 79, 30)
    superficie = pygame.Surface((29, 18), pygame.SRCALPHA)
    pygame.draw.polygon(superficie, CONTORNO,
                        [(2, 9), (8, 3), (22, 3), (28, 9), (22, 16), (8, 16)])
    pygame.draw.polygon(superficie, base,
                        [(4, 9), (9, 5), (21, 5), (26, 9), (21, 14), (9, 14)])
    pygame.draw.rect(superficie, escuro, (5, 8, 5, 3))
    pygame.draw.rect(superficie, escuro, (19, 8, 5, 3))
    pygame.draw.circle(superficie, CONTORNO, (15, 9), 5)
    pygame.draw.circle(superficie, claro if frame else (255, 239, 166), (15, 9), 3)
    pygame.draw.rect(superficie, claro, (1, 7, 4, 2))
    pygame.draw.rect(superficie, claro, (25, 7, 4, 2))
    return superficie


def drone_ciano(frame):
    """Drone interceptor com tres laminas e visor pulsante."""
    base = (61, 185, 194)
    claro = (155, 249, 240)
    escuro = (28, 85, 119)
    superficie = pygame.Surface((30, 18), pygame.SRCALPHA)
    pygame.draw.polygon(superficie, CONTORNO,
                        [(1, 10), (9, 5), (14, 1), (18, 5), (29, 8),
                         (22, 12), (17, 17), (11, 12)])
    pygame.draw.polygon(superficie, base,
                        [(4, 10), (10, 6), (14, 3), (17, 6), (26, 9),
                         (21, 11), (16, 15), (12, 11)])
    pygame.draw.polygon(superficie, escuro, [(8, 7), (12, 10), (7, 13)])
    pygame.draw.polygon(superficie, escuro, [(18, 7), (24, 9), (19, 11)])
    pygame.draw.ellipse(superficie, CONTORNO, (12, 6, 7, 7))
    pygame.draw.ellipse(superficie, claro, (13, 7, 5, 5))
    pygame.draw.circle(superficie, BRANCO if frame else claro, (15, 9), 1)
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
