# -*- coding: utf-8 -*-
"""Gera sprites pixel art originais para Operacao Sinal Perdido.

Os desenhos sao criados em resolucao baixa e ampliados pelo jogo sem
suavizacao. Eles foram feitos para a historia de Serenopolis e nao reutilizam
assets de terceiros: CraftPix serviu somente como referencia de genero.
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
    """Nave de manutencao de Nivaldo, voltada para a direita."""
    superficie = pygame.Surface((30, 17), pygame.SRCALPHA)
    chama = 3 if frame else 2

    # Propulsores duplos improvisados e chama animada.
    pygame.draw.rect(superficie, LARANJA, (1, 4, chama, 2))
    pygame.draw.rect(superficie, CHAMA, (0, 5, chama, 1))
    pygame.draw.rect(superficie, LARANJA, (1, 11, chama, 2))
    pygame.draw.rect(superficie, CHAMA, (0, 11, chama, 1))
    for y in (3, 11):
        pygame.draw.rect(superficie, CONTORNO, (3, y, 8, 4))
        pygame.draw.rect(superficie, ACO_ESCURO, (4, y + 1, 7, 2))

    # Corpo, nariz e aletas.
    pygame.draw.polygon(
        superficie, CONTORNO,
        [(8, 5), (22, 4), (28, 7), (29, 9), (28, 11), (22, 13), (8, 12)],
    )
    pygame.draw.polygon(
        superficie, ACO,
        [(9, 6), (22, 5), (27, 7), (28, 9), (27, 10), (22, 12), (9, 11)],
    )
    pygame.draw.polygon(superficie, ACO_ESCURO, [(8, 5), (13, 1), (16, 2), (14, 7)])
    pygame.draw.polygon(superficie, ACO_ESCURO, [(9, 11), (16, 12), (14, 16), (7, 14)])
    pygame.draw.line(superficie, ACO_CLARO, (19, 6), (26, 8))

    # Cabine, fita isolante e farol de manutencao.
    pygame.draw.ellipse(superficie, CONTORNO, (15, 2, 9, 6))
    pygame.draw.ellipse(superficie, VIDRO, (16, 3, 7, 4))
    pygame.draw.rect(superficie, VIDRO_CLARO, (18, 3, 3, 1))
    pygame.draw.polygon(superficie, FITA, [(12, 6), (15, 6), (13, 11), (10, 11)])
    pygame.draw.circle(superficie, VERMELHO, (14, 1), 1)
    pygame.draw.circle(superficie, BRANCO, (23, 10), 1)

    # Canhao de pulso no nariz.
    pygame.draw.rect(superficie, CONTORNO, (26, 8, 4, 3))
    pygame.draw.rect(superficie, ACO_CLARO, (27, 9, 3, 1))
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


def antena():
    """Antena comunitaria fixa, voltada para a rota de chegada dos drones."""
    superficie = pygame.Surface((28, 48), pygame.SRCALPHA)
    metal = (140, 160, 190)
    metal_escuro = (71, 87, 119)
    pygame.draw.polygon(superficie, CONTORNO, [(10, 47), (14, 9), (18, 47)])
    pygame.draw.polygon(superficie, metal_escuro, [(11, 46), (14, 10), (17, 46)])
    for y, largura in ((18, 17), (30, 22), (40, 26)):
        pygame.draw.line(superficie, metal, (14 - largura // 2, y), (14 + largura // 2, y), 1)
    pygame.draw.polygon(superficie, metal, [(14, 12), (25, 6), (25, 17)])
    pygame.draw.arc(superficie, CONTORNO, (15, 4, 13, 15), -1.25, 1.25, 2)
    pygame.draw.circle(superficie, VERMELHO, (14, 7), 2)
    pygame.draw.rect(superficie, metal_escuro, (5, 44, 19, 4))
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
    salvar("tiro_jogador.png", tiro_jogador())
    salvar("tiro_inimigo.png", tiro_inimigo())
    salvar("antena.png", antena())


if __name__ == "__main__":
    pygame.init()
    main()
    pygame.quit()
