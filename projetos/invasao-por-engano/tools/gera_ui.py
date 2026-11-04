"""Gera retratos e kit de interface para Invasao Por Engano.

Toda a arte e autoral e desenhada por codigo com formas do Pygame em
baixa resolucao, ampliada depois pelo jogo com vizinho mais proximo.
Saida: assets/ui/*.png
"""

import os

import pygame


PASTA_SAIDA = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets", "ui"
)

CONTORNO = (16, 20, 36)
ACO = (92, 137, 187)
ACO_CLARO = (170, 205, 232)
FITA = (244, 205, 68)
PELE = (232, 190, 142)
PELE_SOMBRA = (198, 150, 110)
CABELO = (58, 42, 38)
UNIFORME = (226, 190, 44)
UNIFORME_SOMBRA = (184, 148, 30)
VERMELHO = (246, 77, 74)
BRANCO = (242, 248, 255)
VERDE = (118, 235, 145)
CIANO = (92, 224, 235)


def salvar(nome, superficie):
    caminho = os.path.join(PASTA_SAIDA, nome)
    pygame.image.save(superficie, caminho)
    print("OK ->", os.path.relpath(caminho))


def retrato_cleberson():
    """Tecnico de radio: headset, oculos de protecao e uniforme."""
    s = pygame.Surface((48, 48), pygame.SRCALPHA)
    # Fundo do quadro
    pygame.draw.rect(s, (22, 30, 61), (0, 0, 48, 48), border_radius=6)
    pygame.draw.rect(s, ACO, (0, 0, 48, 48), 2, border_radius=6)
    # Pescoco / uniforme
    pygame.draw.rect(s, UNIFORME, (10, 36, 28, 12), border_radius=2)
    pygame.draw.rect(s, UNIFORME_SOMBRA, (10, 36, 28, 3))
    pygame.draw.rect(s, CONTORNO, (22, 38, 4, 8))
    # Rosto
    pygame.draw.ellipse(s, PELE, (12, 12, 24, 22))
    pygame.draw.ellipse(s, PELE_SOMBRA, (12, 24, 24, 10))
    pygame.draw.rect(s, CONTORNO, (12, 12, 24, 22), 1, border_radius=8)
    # Cabelo
    pygame.draw.rect(s, CABELO, (12, 8, 24, 10), border_radius=4)
    pygame.draw.rect(s, CABELO, (11, 14, 4, 10), border_radius=2)
    pygame.draw.rect(s, CABELO, (33, 14, 4, 10), border_radius=2)
    # Oculos / viseira
    pygame.draw.rect(s, (30, 45, 80), (13, 20, 22, 8), border_radius=3)
    pygame.draw.rect(s, (160, 220, 255), (14, 21, 9, 6), border_radius=2)
    pygame.draw.rect(s, (160, 220, 255), (25, 21, 9, 6), border_radius=2)
    pygame.draw.rect(s, CONTORNO, (13, 20, 22, 8), 1, border_radius=3)
    pygame.draw.line(s, CONTORNO, (23, 23), (25, 23), 1)
    # Olhos (brilho atras da lente)
    pygame.draw.circle(s, BRANCO, (18, 24), 1)
    pygame.draw.circle(s, BRANCO, (29, 24), 1)
    # Bigode / boca
    pygame.draw.rect(s, CABELO, (18, 28, 12, 2), border_radius=1)
    pygame.draw.line(s, (110, 60, 50), (20, 30), (28, 30), 1)
    # Headset
    pygame.draw.arc(s, CONTORNO, (8, 12, 32, 22), 3.14, 0, 2)
    pygame.draw.rect(s, FITA, (7, 22, 4, 8), border_radius=2)
    pygame.draw.rect(s, FITA, (37, 22, 4, 8), border_radius=2)
    pygame.draw.rect(s, CONTORNO, (7, 22, 4, 8), 1, border_radius=2)
    pygame.draw.rect(s, CONTORNO, (37, 22, 4, 8), 1, border_radius=2)
    # Microfone do headset
    pygame.draw.line(s, CONTORNO, (37, 26), (32, 30), 2)
    pygame.draw.circle(s, VERDE, (31, 31), 2)
    pygame.draw.circle(s, CONTORNO, (31, 31), 2, 1)
    # Detalhe fita isolante no uniforme
    pygame.draw.line(s, FITA, (14, 40), (20, 40), 2)
    pygame.draw.line(s, CONTORNO, (14, 40), (20, 40), 1)
    return s


def retrato_central():
    """Terminal de radio da Central Aurora: CRT com antena e luz de transmissao."""
    s = pygame.Surface((48, 48), pygame.SRCALPHA)
    pygame.draw.rect(s, (22, 30, 61), (0, 0, 48, 48), border_radius=6)
    pygame.draw.rect(s, ACO, (0, 0, 48, 48), 2, border_radius=6)
    # Corpo do radio
    pygame.draw.rect(s, (38, 52, 88), (6, 14, 36, 26), border_radius=4)
    pygame.draw.rect(s, CONTORNO, (6, 14, 36, 26), 1, border_radius=4)
    # Tela CRT
    pygame.draw.rect(s, (14, 22, 44), (10, 18, 20, 16), border_radius=3)
    pygame.draw.rect(s, CONTORNO, (10, 18, 20, 16), 1, border_radius=3)
    pygame.draw.rect(s, CIANO, (12, 20, 16, 10), border_radius=2)
    pygame.draw.rect(s, (180, 255, 245), (13, 21, 14, 2))
    pygame.draw.line(s, BRANCO, (14, 26), (26, 26), 1)
    pygame.draw.line(s, BRANCO, (14, 28), (22, 28), 1)
    # Botoes e grade de alto-falante
    pygame.draw.circle(s, VERDE, (35, 22), 3)
    pygame.draw.circle(s, CONTORNO, (35, 22), 3, 1)
    pygame.draw.circle(s, BRANCO, (34, 21), 1)
    pygame.draw.circle(s, VERMELHO, (35, 30), 2)
    pygame.draw.circle(s, CONTORNO, (35, 30), 2, 1)
    for ly in (32, 34, 36):
        pygame.draw.line(s, ACO_CLARO, (32, ly), (38, ly), 1)
    # Antena
    pygame.draw.line(s, ACO_CLARO, (24, 14), (30, 4), 2)
    pygame.draw.circle(s, VERMELHO, (30, 4), 3)
    pygame.draw.circle(s, BRANCO, (29, 3), 1)
    pygame.draw.circle(s, CONTORNO, (30, 4), 3, 1)
    # Luz de transmissao piscando (sinal)
    pygame.draw.rect(s, FITA, (12, 38, 10, 2), border_radius=1)
    # Sombra inferior
    pygame.draw.rect(s, (18, 24, 52), (6, 38, 36, 2), border_radius=2)
    return s


def kit_vida():
    """Kit de manutencao: caixa amarela com cruz e fita isolante."""
    s = pygame.Surface((18, 14), pygame.SRCALPHA)
    pygame.draw.rect(s, CONTORNO, (0, 0, 18, 14), border_radius=3)
    pygame.draw.rect(s, FITA, (1, 1, 16, 12), border_radius=2)
    pygame.draw.rect(s, UNIFORME_SOMBRA, (1, 7, 16, 6), border_radius=2)
    # Tampa
    pygame.draw.rect(s, (255, 232, 120), (2, 2, 14, 4), border_radius=1)
    pygame.draw.rect(s, CONTORNO, (2, 2, 14, 4), 1, border_radius=1)
    # Cruz vermelha (vida)
    pygame.draw.rect(s, VERMELHO, (7, 4, 4, 8))
    pygame.draw.rect(s, VERMELHO, (4, 7, 10, 3))
    pygame.draw.rect(s, BRANCO, (8, 5, 2, 6))
    pygame.draw.rect(s, BRANCO, (5, 8, 8, 1))
    # Fita na lateral
    pygame.draw.line(s, CONTORNO, (2, 10), (6, 10), 1)
    return s


def extra_vida():
    """Indicador compacto do reparo extra ativo no HUD."""
    s = pygame.Surface((12, 12), pygame.SRCALPHA)
    pygame.draw.circle(s, CONTORNO, (6, 6), 6)
    pygame.draw.circle(s, FITA, (6, 6), 5)
    pygame.draw.rect(s, VERMELHO, (5, 2, 2, 8))
    pygame.draw.rect(s, VERMELHO, (2, 5, 8, 2))
    pygame.draw.rect(s, BRANCO, (5, 3, 2, 6))
    pygame.draw.rect(s, BRANCO, (3, 5, 6, 2))
    return s


def main():
    os.makedirs(PASTA_SAIDA, exist_ok=True)
    salvar("retrato_cleberson.png", retrato_cleberson())
    salvar("retrato_central.png", retrato_central())
    salvar("kit_vida.png", kit_vida())
    salvar("extra_vida.png", extra_vida())


if __name__ == "__main__":
    pygame.init()
    main()
    pygame.quit()
