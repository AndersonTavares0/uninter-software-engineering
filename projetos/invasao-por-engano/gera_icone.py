# -*- coding: utf-8 -*-
"""
Gera o ícone do jogo (assets/icone.ico) a partir de uma arte desenhada
por código com Pygame. Escreve um .ico em formato BMP (compatível com
PyInstaller e com a janela do jogo), sem depender de bibliotecas extras.
"""

import math
import os
import struct

import pygame

TAMANHO = 256
SAIDA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets", "icone.ico")


def desenhar_arte():
    superficie = pygame.Surface((TAMANHO, TAMANHO), pygame.SRCALPHA)

    # Fundo: quadrado arredondado azul-escuro com borda amarela
    pygame.draw.rect(superficie, (24, 30, 72, 255),
                     (8, 8, TAMANHO - 16, TAMANHO - 16), border_radius=52)
    pygame.draw.rect(superficie, (255, 215, 90, 255),
                     (8, 8, TAMANHO - 16, TAMANHO - 16), 6, border_radius=52)

    # Estrelinhas
    for x, y, r in [(46, 52, 3), (205, 60, 4), (58, 196, 2), (198, 182, 3), (128, 40, 2)]:
        pygame.draw.circle(superficie, (255, 255, 235, 255), (x, y), r)

    # Antena pequena no rodapé
    pygame.draw.rect(superficie, (155, 165, 190, 255), (124, 190, 8, 40))
    pygame.draw.arc(superficie, (155, 165, 190, 255),
                    (96, 168, 64, 44), math.radians(180), math.radians(360), 5)
    pygame.draw.circle(superficie, (255, 70, 70, 255), (128, 168), 7)

    # Nave de manutenção (corpo, cockpit, fita isolante e lanternas)
    pygame.draw.rect(superficie, (95, 205, 255, 255), (62, 104, 132, 68), border_radius=16)
    pygame.draw.polygon(superficie, (95, 205, 255, 255),
                        [(92, 108), (164, 108), (128, 70)])
    pygame.draw.ellipse(superficie, (200, 245, 255, 255), (88, 112, 80, 42))
    pygame.draw.polygon(superficie, (225, 185, 60, 255),
                        [(70, 108), (86, 108), (66, 168), (50, 168)])
    pygame.draw.circle(superficie, (255, 245, 200, 255), (92, 158), 7)
    pygame.draw.circle(superficie, (255, 245, 200, 255), (164, 158), 7)
    pygame.draw.rect(superficie, (45, 120, 175, 255),
                     (120, 96, 16, 16), border_radius=4)
    # Canhão de pulso
    pygame.draw.rect(superficie, (45, 120, 175, 255), (118, 88, 20, 10), border_radius=3)

    return superficie


def bmp_para_ico(superficie):
    """Converte uma Surface BGRA em um .ico em formato BMP (32bpp)."""
    largura, altura = superficie.get_size()
    bgra = pygame.image.tobytes(superficie, "BGRA")

    # Linhas de baixo para cima (formato BMP)
    xor = bytearray()
    for linha in range(altura - 1, -1, -1):
        xor += bgra[linha * largura * 4:(linha + 1) * largura * 4]

    # Máscara AND (1bpp) zerada: transparência fica por conta do canal alfa
    bytes_por_linha = ((largura + 31) // 32) * 4
    and_mask = bytearray(bytes_por_linha * altura)

    cabecalho = struct.pack("<HHH", 0, 1, 1)
    imagem_bmp = (
        struct.pack(
            "<IiiHHIIiiII",
            40, largura, altura * 2, 1, 32, 0, len(xor), 0, 0, 0, 0,
        )
        + bytes(xor)
        + bytes(and_mask)
    )
    entrada = struct.pack(
        "<BBBBHHII",
        0 if largura == 256 else largura,
        0 if altura == 256 else altura,
        0, 0, 1, 32, len(imagem_bmp), 22,
    )
    return cabecalho + entrada + imagem_bmp


def main():
    os.makedirs(os.path.dirname(SAIDA), exist_ok=True)
    arte = desenhar_arte()
    with open(SAIDA, "wb") as f:
        f.write(bmp_para_ico(arte))
    print("OK ->", os.path.relpath(SAIDA))


if __name__ == "__main__":
    pygame.init()
    main()
    pygame.quit()