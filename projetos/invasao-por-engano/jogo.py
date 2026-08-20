# -*- coding: utf-8 -*-
"""Operacao Sinal Perdido - shooter horizontal em Python + Pygame.

Nivaldo protege a Antena comunitaria de Serenopolis do Norte. Os drones
alienigenas entram pela direita, guiados pelo chiado que entenderam como uma
declaracao de guerra. Toda a arte pixelada deste projeto foi criada por codigo.
"""

import math
import os
import random
import sys
import ctypes

import pygame


# A janela permanece em 960x540, mas toda a arte e desenhada em 320x180 e
# ampliada 3x sem suavizacao. Isso preserva pixels grandes e nitidos.
LARGURA, ALTURA = 960, 540
LARGURA_LOGICA, ALTURA_LOGICA, ESCALA = 320, 180, 3
FPS = 60
VIDA_MAX = 3
TITULO = "Operacao Sinal Perdido"
ANTENA_X = 31
LIMITE_NAVE_ESQ = 42
LIMITE_NAVE_DIR = 278
LIMITE_NAVE_CIMA = 20
LIMITE_NAVE_BAIXO = 151
PONTOS_POR_ABATE = 10

CORES = {
    "ceu_topo": (27, 30, 69),
    "ceu_base": (7, 11, 31),
    "estrela": (232, 242, 255),
    "lua": (226, 231, 205),
    "lua_sombra": (172, 183, 172),
    "serras": (25, 36, 68),
    "cidade": (20, 27, 54),
    "cidade_luz": (245, 199, 83),
    "frente": (10, 15, 33),
    "texto": (238, 242, 255),
    "texto_sombra": (18, 23, 47),
    "amarelo": (255, 215, 91),
    "verde": (118, 235, 145),
    "vermelho": (243, 82, 82),
    "vermelho_apagado": (91, 43, 51),
    "painel": (14, 20, 48),
    "painel_borda": (111, 151, 218),
    "botao": (54, 102, 183),
    "botao_suspenso": (82, 137, 222),
    "botao_sair": (153, 62, 68),
    "botao_sair_suspenso": (194, 79, 82),
    "tiro": (130, 255, 255),
    "explosao": (255, 155, 62),
}

ONDAS = [
    {"n": 4, "vel": 0.80, "amp": 0, "cd": (100, 150), "vel_tiro": 1.6,
     "sprite": "verde"},
    {"n": 6, "vel": 1.10, "amp": 17, "cd": (85, 130), "vel_tiro": 1.8,
     "sprite": "violeta"},
    {"n": 8, "vel": 1.40, "amp": 12, "cd": (75, 110), "vel_tiro": 2.0,
     "sprite": "vermelho"},
]

VOLUMES = {
    "tiro": 0.50,
    "clique": 0.50,
    "dano": 0.50,
    "explosao": 0.50,
    "onda": 0.50,
    "tiro_inimigo": 0.18,
}
VOLUME_MUSICA = 0.30
MENSAGENS = [
    "Acho que eles entenderam errado.",
    "Nao deixa eles chegarem perto da antena!",
    "Depois disso eu nunca mais conserto radio de madrugada.",
]


def caminho_base():
    """Pasta do executavel empacotado ou do projeto em desenvolvimento."""
    if getattr(sys, "frozen", False):
        return getattr(sys, "_MEIPASS", os.path.dirname(os.path.abspath(sys.executable)))
    return os.path.dirname(os.path.abspath(__file__))


def caminho_asset(*partes):
    return os.path.join(caminho_base(), "assets", *partes)


def ativar_dpi_nativo():
    """Impede que o Windows amplie a janela do jogo de forma borrada."""
    if sys.platform != "win32":
        return
    try:
        ctypes.windll.shcore.SetProcessDpiAwareness(2)
    except (AttributeError, OSError):
        try:
            ctypes.windll.user32.SetProcessDPIAware()
        except (AttributeError, OSError):
            pass


def carregar_sons():
    sons = {}
    for nome in VOLUMES:
        arquivo = caminho_asset("sons", nome + ".wav")
        if os.path.exists(arquivo):
            try:
                sons[nome] = pygame.mixer.Sound(arquivo)
                sons[nome].set_volume(VOLUMES[nome])
            except pygame.error:
                pass
    return sons


def carregar_sprites():
    nomes = (
        "nave_0", "nave_1", "drone_verde_0", "drone_verde_1",
        "drone_violeta_0", "drone_violeta_1", "drone_vermelho_0",
        "drone_vermelho_1", "tiro_jogador", "tiro_inimigo", "antena",
    )
    sprites = {}
    for nome in nomes:
        arquivo = caminho_asset("sprites", nome + ".png")
        if not os.path.exists(arquivo):
            raise FileNotFoundError(
                f"Sprite ausente: {arquivo}. Execute gera_sprites.py antes de jogar."
            )
        sprites[nome] = pygame.image.load(arquivo).convert_alpha()
    return sprites


class Estrela:
    """Estrela pequena que desliza para a esquerda no ceu em movimento."""

    def __init__(self):
        self.x = random.randrange(LARGURA_LOGICA)
        self.y = random.randrange(15, 118)
        self.vel = random.choice((0.08, 0.12, 0.18, 0.28))
        self.fase = random.uniform(0, math.tau)

    def atualizar(self):
        self.x -= self.vel
        self.fase += 0.09
        if self.x < 0:
            self.x = LARGURA_LOGICA - 1
            self.y = random.randrange(15, 118)

    def desenhar(self, tela):
        brilho = int(155 + 95 * max(0, math.sin(self.fase)))
        tela.set_at((int(self.x), int(self.y)), (brilho, brilho, min(255, brilho + 12)))


class CamadaParallax:
    """Faixa que se repete horizontalmente para criar profundidade."""

    def __init__(self, superficie, velocidade):
        self.superficie = superficie
        self.velocidade = velocidade
        self.deslocamento = 0.0

    def atualizar(self):
        self.deslocamento = (self.deslocamento + self.velocidade) % self.superficie.get_width()

    def desenhar(self, tela):
        x = -int(self.deslocamento)
        tela.blit(self.superficie, (x, 0))
        tela.blit(self.superficie, (x + self.superficie.get_width(), 0))


def gerar_serras():
    largura = 420
    tela = pygame.Surface((largura, ALTURA_LOGICA), pygame.SRCALPHA)
    pontos = [(0, ALTURA_LOGICA)]
    x = -20
    while x < largura + 20:
        topo = random.randint(111, 132)
        pontos.extend(((x, ALTURA_LOGICA), (x + 24, topo), (x + 52, ALTURA_LOGICA)))
        x += random.randint(42, 64)
    pontos.append((largura, ALTURA_LOGICA))
    pygame.draw.polygon(tela, CORES["serras"], pontos)
    return tela


def gerar_cidade():
    """Predios pequenos, janelas e caixas-d'agua em uma faixa repetivel."""
    largura = 420
    tela = pygame.Surface((largura, ALTURA_LOGICA), pygame.SRCALPHA)
    x = 0
    while x < largura:
        predio_largura = random.randint(16, 34)
        predio_altura = random.randint(32, 67)
        y = ALTURA_LOGICA - predio_altura
        pygame.draw.rect(tela, CORES["cidade"], (x, y, predio_largura, predio_altura))
        pygame.draw.line(tela, (42, 53, 90), (x, y), (x + predio_largura - 1, y))
        for janela_x in range(x + 4, x + predio_largura - 2, 7):
            for janela_y in range(y + 6, ALTURA_LOGICA - 6, 9):
                if random.random() < 0.38:
                    pygame.draw.rect(tela, CORES["cidade_luz"], (janela_x, janela_y, 2, 3))
        if random.random() < 0.22:
            pygame.draw.rect(tela, (42, 53, 90), (x + predio_largura // 2 - 1, y - 9, 2, 9))
            pygame.draw.rect(tela, (55, 69, 108), (x + predio_largura // 2 - 5, y - 12, 10, 4))
        x += predio_largura + random.randint(2, 7)
    return tela


def gerar_primeiro_plano():
    """Telhados e fios que passam mais rapido diante da cidade."""
    largura = 420
    tela = pygame.Surface((largura, ALTURA_LOGICA), pygame.SRCALPHA)
    pygame.draw.rect(tela, CORES["frente"], (0, 166, largura, 14))
    for x in range(-15, largura + 20, 52):
        altura = random.randint(8, 17)
        pygame.draw.polygon(tela, (7, 10, 25), [(x, 166), (x + 22, 166 - altura), (x + 46, 166), (x + 46, 180), (x, 180)])
        pygame.draw.line(tela, (57, 65, 95), (x + 5, 144), (x + 5, 166))
        pygame.draw.line(tela, (57, 65, 95), (x + 5, 147), (x + 48, 151))
    return tela


class Nave:
    """Nave de manutencao de Nivaldo, sempre voltada para a direita."""

    def __init__(self, sprites):
        self.sprites = sprites
        self.largura, self.altura = sprites["nave_0"].get_size()
        self.x = 71.0
        self.y = (ALTURA_LOGICA - self.altura) / 2
        self.vel = 2.2
        self.vida = VIDA_MAX
        self.invulneravel = 0
        self.cooldown_tiro = 0

    @property
    def retangulo(self):
        return pygame.Rect(int(self.x) + 4, int(self.y) + 3, self.largura - 7, self.altura - 6)

    def mover(self, teclas):
        esquerda = teclas[pygame.K_LEFT] or teclas[pygame.K_a]
        direita = teclas[pygame.K_RIGHT] or teclas[pygame.K_d]
        cima = teclas[pygame.K_UP] or teclas[pygame.K_w]
        baixo = teclas[pygame.K_DOWN] or teclas[pygame.K_s]
        if esquerda:
            self.x -= self.vel
        if direita:
            self.x += self.vel
        if cima:
            self.y -= self.vel
        if baixo:
            self.y += self.vel
        self.x = max(LIMITE_NAVE_ESQ, min(LIMITE_NAVE_DIR - self.largura, self.x))
        self.y = max(LIMITE_NAVE_CIMA, min(LIMITE_NAVE_BAIXO - self.altura, self.y))

    def tentar_atirar(self):
        if self.cooldown_tiro <= 0:
            self.cooldown_tiro = 10
            return Tiro(self.x + self.largura - 2, self.y + self.altura / 2 - 2)
        return None

    def tomar_dano(self):
        if self.invulneravel <= 0:
            self.vida -= 1
            self.invulneravel = 80
            return True
        return False

    def desenhar(self, tela, tempo):
        if self.invulneravel > 0 and (tempo // 4) % 2 == 0:
            return
        quadro = self.sprites["nave_" + str((tempo // 7) % 2)]
        tela.blit(quadro, (int(self.x), int(self.y)))


class Tiro:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.vel = 5.0

    @property
    def retangulo(self):
        return pygame.Rect(int(self.x), int(self.y), 8, 4)

    def atualizar(self):
        self.x += self.vel

    def desenhar(self, tela, sprite):
        tela.blit(sprite, (int(self.x), int(self.y)))


class TiroInimigo:
    def __init__(self, x, y, velocidade):
        self.x = x
        self.y = y
        self.velocidade = velocidade

    @property
    def retangulo(self):
        return pygame.Rect(int(self.x), int(self.y), 7, 7)

    def atualizar(self):
        self.x -= self.velocidade

    def desenhar(self, tela, sprite):
        tela.blit(sprite, (int(self.x), int(self.y)))


class Drone:
    """Drone alienigena que entra pela direita e tenta alcancar a Antena."""

    def __init__(self, x, y, configuracao):
        self.x = x
        self.y_base = y
        self.y = y
        self.velocidade = configuracao["vel"]
        self.amplitude = configuracao["amp"]
        self.fase = random.uniform(0, math.tau)
        self.tipo = configuracao["sprite"]
        self.intervalo_tiro = configuracao["cd"]
        self.velocidade_tiro = configuracao["vel_tiro"]
        self.cooldown_tiro = random.randint(*self.intervalo_tiro)

    def imagem(self, sprites, tempo):
        return sprites[f"drone_{self.tipo}_{(tempo // 10) % 2}"]

    @property
    def retangulo(self):
        largura = {"verde": 26, "violeta": 28, "vermelho": 27}[self.tipo]
        altura = {"verde": 16, "violeta": 17, "vermelho": 17}[self.tipo]
        return pygame.Rect(int(self.x) + 3, int(self.y) + 3, largura - 6, altura - 6)

    def atualizar(self):
        self.x -= self.velocidade
        self.fase += 0.045
        self.y = self.y_base + math.sin(self.fase) * self.amplitude
        self.y = max(19, min(151, self.y))
        self.cooldown_tiro = max(0, self.cooldown_tiro - 1)

    def tentar_atirar(self):
        if self.x < LARGURA_LOGICA + 3 and self.cooldown_tiro <= 0:
            self.cooldown_tiro = random.randint(*self.intervalo_tiro)
            return TiroInimigo(self.x + 1, self.y + 6, self.velocidade_tiro)
        return None

    def desenhar(self, tela, sprites, tempo):
        tela.blit(self.imagem(sprites, tempo), (int(self.x), int(self.y)))


class Explosao:
    """Explosao curta com particulas quadradas para combinar com pixel art."""

    def __init__(self, x, y, pequena=False):
        self.x = x
        self.y = y
        self.vida = 12 if pequena else 18
        self.max_vida = self.vida
        self.particulas = [
            (random.uniform(0, math.tau), random.uniform(0.7, 2.2), random.choice((1, 1, 2)))
            for _ in range(10 if pequena else 16)
        ]

    def atualizar(self):
        self.vida -= 1

    def desenhar(self, tela):
        progresso = 1 - self.vida / self.max_vida
        cor = CORES["explosao"] if self.vida > self.max_vida // 3 else CORES["amarelo"]
        for angulo, velocidade, tamanho in self.particulas:
            distancia = progresso * velocidade * 12
            x = int(self.x + math.cos(angulo) * distancia)
            y = int(self.y + math.sin(angulo) * distancia)
            pygame.draw.rect(tela, cor, (x, y, tamanho, tamanho))
        if self.vida > self.max_vida // 2:
            pygame.draw.rect(tela, (255, 240, 184), (int(self.x) - 1, int(self.y) - 1, 3, 3))


class Botao:
    def __init__(self, texto, x, y, largura, altura, cor, cor_suspensa, acao):
        self.texto = texto
        self.retangulo = pygame.Rect(x, y, largura, altura)
        self.cor = cor
        self.cor_suspensa = cor_suspensa
        self.acao = acao
        self.suspenso = False

    def atualizar(self, mouse):
        self.suspenso = self.retangulo.collidepoint(mouse)

    def clicar(self):
        self.acao()

    def desenhar(self, tela, fonte):
        cor = self.cor_suspensa if self.suspenso else self.cor
        pygame.draw.rect(tela, cor, self.retangulo, border_radius=3)
        pygame.draw.rect(tela, CORES["painel_borda"], self.retangulo, 1, border_radius=3)
        texto = fonte.render(self.texto, True, CORES["texto"])
        tela.blit(texto, texto.get_rect(center=self.retangulo.center))


def desenhar_coracao(tela, x, y, preenchido):
    cor = CORES["vermelho"] if preenchido else CORES["vermelho_apagado"]
    pygame.draw.rect(tela, cor, (x + 1, y, 2, 2))
    pygame.draw.rect(tela, cor, (x + 4, y, 2, 2))
    pygame.draw.rect(tela, cor, (x, y + 2, 7, 3))
    pygame.draw.rect(tela, cor, (x + 1, y + 5, 5, 1))
    pygame.draw.rect(tela, cor, (x + 2, y + 6, 3, 1))


class Jogo:
    def __init__(self):
        ativar_dpi_nativo()
        pygame.init()
        try:
            pygame.mixer.init()
        except pygame.error:
            pass
        self.tela = pygame.display.set_mode((LARGURA, ALTURA))
        pygame.display.set_caption(TITULO)
        icone = caminho_asset("icone.ico")
        if os.path.exists(icone):
            try:
                pygame.display.set_icon(pygame.image.load(icone))
            except pygame.error:
                pass
        self.canvas = pygame.Surface((LARGURA_LOGICA, ALTURA_LOGICA))
        self.relogio = pygame.time.Clock()
        self.fonte_mini = pygame.font.Font(None, 7)
        self.fonte_pequena = pygame.font.Font(None, 9)
        self.fonte_media = pygame.font.Font(None, 12)
        self.fonte_titulo = pygame.font.Font(None, 22)
        self.fonte_grande = pygame.font.Font(None, 28)
        self.fonte_contagem = pygame.font.Font(None, 40)
        self.sprites = carregar_sprites()
        self.sons = carregar_sons()
        self.mudo = False
        self.iniciar_musica()
        self.ceu = self.gerar_ceu()
        self.estrelas = [Estrela() for _ in range(62)]
        self.serras = CamadaParallax(gerar_serras(), 0.12)
        self.cidade = CamadaParallax(gerar_cidade(), 0.40)
        self.frente = CamadaParallax(gerar_primeiro_plano(), 0.85)
        self.linhas_velocidade = []
        self.estado = "splash"
        self.tempo = 0
        self.teclas = pygame.key.get_pressed()
        self.criar_botoes()
        self.resetar_partida()

    def gerar_ceu(self):
        ceu = pygame.Surface((LARGURA_LOGICA, ALTURA_LOGICA))
        for y in range(ALTURA_LOGICA):
            fator = y / (ALTURA_LOGICA - 1)
            cor = tuple(
                int(a + (b - a) * fator)
                for a, b in zip(CORES["ceu_topo"], CORES["ceu_base"])
            )
            pygame.draw.line(ceu, cor, (0, y), (LARGURA_LOGICA, y))
        pygame.draw.circle(ceu, CORES["lua"], (263, 34), 15)
        pygame.draw.circle(ceu, CORES["lua_sombra"], (258, 30), 4)
        pygame.draw.circle(ceu, CORES["lua_sombra"], (269, 39), 3)
        return ceu

    def iniciar_musica(self):
        try:
            pygame.mixer.music.load(caminho_asset("sons", "fundo.wav"))
            pygame.mixer.music.set_volume(VOLUME_MUSICA)
            pygame.mixer.music.play(-1)
        except (pygame.error, FileNotFoundError):
            pass

    def aplicar_volume(self):
        for nome, som in self.sons.items():
            som.set_volume(0.0 if self.mudo else VOLUMES[nome])
        try:
            pygame.mixer.music.set_volume(0.0 if self.mudo else VOLUME_MUSICA)
        except pygame.error:
            pass

    def alternar_mudo(self):
        self.mudo = not self.mudo
        self.aplicar_volume()

    def som(self, nome):
        if nome in self.sons:
            self.sons[nome].play()

    def criar_botoes(self):
        self.botoes_menu = [
            Botao("DEFENDER A ANTENA", 84, 119, 152, 22, CORES["botao"], CORES["botao_suspenso"], self.iniciar_partida),
            Botao("SAIR", 84, 146, 152, 20, CORES["botao_sair"], CORES["botao_sair_suspenso"], self.sair),
        ]
        self.botoes_fim = [
            Botao("TENTAR DE NOVO", 84, 121, 152, 21, CORES["botao"], CORES["botao_suspenso"], self.iniciar_partida),
            Botao("VOLTAR AO MENU", 84, 147, 152, 19, CORES["botao_sair"], CORES["botao_sair_suspenso"], self.voltar_menu),
        ]

    def sair(self):
        self.rodando = False

    def voltar_menu(self):
        self.estado = "menu"

    def resetar_partida(self):
        self.nave = Nave(self.sprites)
        self.tiros = []
        self.tiros_inimigos = []
        self.drones = []
        self.explosoes = []
        self.onda_atual = 0
        self.onda_fase = "parado"
        self.contador = 0
        self.pontos = 0
        self.tempo_chiado = 0
        self.aviso = ""
        self.aviso_tempo = 0
        self.pausado = False

    def iniciar_onda(self, numero):
        configuracao = ONDAS[numero - 1]
        self.onda_atual = numero
        self.onda_fase = "mensagem"
        self.contador = 110
        self.drones = []
        for indice in range(configuracao["n"]):
            x = LARGURA_LOGICA + 14 + indice * 24
            y = random.randint(27, 139)
            self.drones.append(Drone(x, y, configuracao))
        self.som("onda")

    def iniciar_partida(self):
        self.resetar_partida()
        self.iniciar_onda(1)
        self.estado = "jogo"

    def executar(self):
        self.rodando = True
        while self.rodando:
            self.relogio.tick(FPS)
            self.teclas = pygame.key.get_pressed()
            self.tratar_eventos()
            self.atualizar()
            self.desenhar()
            pygame.display.flip()
        pygame.quit()

    def posicao_logica(self, posicao):
        return posicao[0] // ESCALA, posicao[1] // ESCALA

    def tratar_eventos(self):
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                self.rodando = False
            elif evento.type == pygame.KEYDOWN:
                if self.estado == "splash" and evento.key in (pygame.K_SPACE, pygame.K_RETURN, pygame.K_ESCAPE):
                    self.estado = "menu"
                    self.som("clique")
                elif self.estado == "menu":
                    if evento.key == pygame.K_ESCAPE:
                        self.rodando = False
                    elif evento.key in (pygame.K_RETURN, pygame.K_SPACE):
                        self.iniciar_partida()
                elif self.estado == "jogo":
                    if evento.key == pygame.K_ESCAPE:
                        self.voltar_menu()
                        self.som("clique")
                    elif evento.key == pygame.K_p:
                        self.pausado = not self.pausado
                        self.som("clique")
                elif self.estado in ("vitoria", "derrota"):
                    if evento.key == pygame.K_ESCAPE:
                        self.voltar_menu()
                        self.som("clique")
                    elif evento.key == pygame.K_RETURN:
                        self.iniciar_partida()
                if evento.key == pygame.K_m:
                    self.alternar_mudo()
            elif evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1:
                self.clicar(self.posicao_logica(evento.pos))

    def clicar(self, posicao):
        if self.estado == "splash":
            self.estado = "menu"
            self.som("clique")
            return
        botoes = self.botoes_menu if self.estado == "menu" else self.botoes_fim
        if self.estado in ("menu", "vitoria", "derrota"):
            for botao in botoes:
                if botao.retangulo.collidepoint(posicao):
                    self.som("clique")
                    botao.clicar()

    def atualizar_cenario(self):
        for estrela in self.estrelas:
            estrela.atualizar()
        self.serras.atualizar()
        self.cidade.atualizar()
        self.frente.atualizar()
        if self.estado == "jogo" and self.onda_fase == "ativa" and not self.pausado:
            if random.random() < 0.16:
                self.linhas_velocidade.append([LARGURA_LOGICA, random.randint(23, 157), random.randint(5, 15)])
        for linha in self.linhas_velocidade[:]:
            linha[0] -= 2.4
            if linha[0] + linha[2] < 0:
                self.linhas_velocidade.remove(linha)

    def atualizar(self):
        self.tempo += 1
        self.atualizar_cenario()
        if self.estado == "menu":
            mouse = self.posicao_logica(pygame.mouse.get_pos())
            for botao in self.botoes_menu:
                botao.atualizar(mouse)
        elif self.estado == "jogo":
            self.atualizar_jogo()
        elif self.estado in ("vitoria", "derrota"):
            mouse = self.posicao_logica(pygame.mouse.get_pos())
            for botao in self.botoes_fim:
                botao.atualizar(mouse)

    def atualizar_jogo(self):
        if self.pausado:
            return
        self.tempo_chiado = max(0, self.tempo_chiado - 1)
        self.aviso_tempo = max(0, self.aviso_tempo - 1)
        if self.onda_fase == "mensagem":
            self.contador -= 1
            if self.contador <= 0:
                self.onda_fase = "contagem"
                self.contador = 75
            return
        if self.onda_fase == "contagem":
            self.contador -= 1
            if self.contador <= 0:
                self.onda_fase = "ativa"
            return
        if self.onda_fase == "pausa":
            self.contador -= 1
            if self.contador <= 0:
                self.iniciar_onda(self.onda_atual + 1)
            return

        self.nave.mover(self.teclas)
        self.nave.cooldown_tiro = max(0, self.nave.cooldown_tiro - 1)
        self.nave.invulneravel = max(0, self.nave.invulneravel - 1)
        if self.teclas[pygame.K_SPACE]:
            tiro = self.nave.tentar_atirar()
            if tiro:
                self.tiros.append(tiro)
                self.som("tiro")
        self.atualizar_tiros()
        self.atualizar_drones()
        for explosao in self.explosoes:
            explosao.atualizar()
        self.explosoes = [explosao for explosao in self.explosoes if explosao.vida > 0]
        if self.nave.vida <= 0:
            self.estado = "derrota"
        elif not self.drones:
            if self.onda_atual == len(ONDAS):
                self.estado = "vitoria"
                self.som("vitoria")
            else:
                self.onda_fase = "pausa"
                self.contador = 80

    def aplicar_dano_na_nave(self, x, y):
        if self.nave.tomar_dano():
            self.som("dano")
            self.tempo_chiado = 30
            self.explosoes.append(Explosao(x, y, pequena=True))

    def atualizar_tiros(self):
        for tiro in self.tiros[:]:
            tiro.atualizar()
            if tiro.x > LARGURA_LOGICA + 10:
                self.tiros.remove(tiro)
                continue
            for drone in self.drones[:]:
                if tiro.retangulo.colliderect(drone.retangulo):
                    self.tiros.remove(tiro)
                    self.drones.remove(drone)
                    self.explosoes.append(Explosao(drone.x + 12, drone.y + 8))
                    self.pontos += PONTOS_POR_ABATE
                    self.som("explosao")
                    break
        for tiro in self.tiros_inimigos[:]:
            tiro.atualizar()
            if tiro.x < -10:
                self.tiros_inimigos.remove(tiro)
            elif tiro.retangulo.colliderect(self.nave.retangulo):
                self.tiros_inimigos.remove(tiro)
                self.aplicar_dano_na_nave(tiro.x, tiro.y)

    def atualizar_drones(self):
        for drone in self.drones[:]:
            drone.atualizar()
            tiro = drone.tentar_atirar()
            if tiro:
                self.tiros_inimigos.append(tiro)
                self.som("tiro_inimigo")
            if drone.retangulo.colliderect(self.nave.retangulo):
                self.drones.remove(drone)
                self.explosoes.append(Explosao(drone.x + 12, drone.y + 8))
                self.aplicar_dano_na_nave(drone.x, drone.y)
            elif drone.x < ANTENA_X:
                self.drones.remove(drone)
                self.explosoes.append(Explosao(ANTENA_X - 9, 145))
                self.nave.vida -= 1
                self.som("dano")
                self.tempo_chiado = 36
                self.aviso = "A ANTENA FOI ATINGIDA!"
                self.aviso_tempo = 70

    def desenhar_cenario(self):
        self.canvas.blit(self.ceu, (0, 0))
        for estrela in self.estrelas:
            estrela.desenhar(self.canvas)
        self.serras.desenhar(self.canvas)
        self.cidade.desenhar(self.canvas)
        for x, y, tamanho in self.linhas_velocidade:
            pygame.draw.line(self.canvas, (94, 127, 181), (int(x), y), (int(x + tamanho), y))
        self.frente.desenhar(self.canvas)

        # Ondas do sinal visiveis: a Antena e o motivo da chegada dos inimigos.
        for indice in range(3):
            raio = 14 + (self.tempo * 2 + indice * 21) % 66
            cor = (73, 157, 205) if indice != 2 else (112, 207, 220)
            pygame.draw.arc(self.canvas, cor, (15 - raio, 142 - raio, raio * 2, raio * 2), -math.pi / 2, math.pi / 2, 1)
        self.canvas.blit(self.sprites["antena"], (4, 128))
        if (self.tempo // 18) % 2 == 0:
            pygame.draw.rect(self.canvas, (255, 84, 82), (17, 134, 2, 2))

    def desenhar(self):
        self.desenhar_cenario()
        if self.estado == "splash":
            self.desenhar_splash()
        elif self.estado == "menu":
            self.desenhar_menu()
        elif self.estado == "jogo":
            self.desenhar_jogo()
        else:
            self.desenhar_fim()
        pygame.transform.scale(self.canvas, (LARGURA, ALTURA), self.tela)

    def texto_centralizado(self, texto, fonte, cor, y, sombra=True):
        imagem = fonte.render(texto, True, cor)
        retangulo = imagem.get_rect(center=(LARGURA_LOGICA // 2, y))
        if sombra:
            escuro = fonte.render(texto, True, CORES["texto_sombra"])
            self.canvas.blit(escuro, retangulo.move(1, 1))
        self.canvas.blit(imagem, retangulo)

    def desenhar_splash(self):
        self.texto_centralizado(TITULO.upper(), self.fonte_titulo, CORES["texto"], 47)
        self.texto_centralizado("SERENOPOLIS DO NORTE PRECISA DE VOCE", self.fonte_pequena, CORES["amarelo"], 68)
        self.texto_centralizado("TRABALHO DE LINGUAGEM DE PROGRAMACAO - UNINTER", self.fonte_mini, CORES["texto"], 91)
        if (self.tempo // 28) % 2 == 0:
            self.texto_centralizado("CLIQUE OU ESPACO PARA CONTINUAR", self.fonte_pequena, CORES["texto"], 153)

    def desenhar_menu(self):
        self.texto_centralizado(TITULO.upper(), self.fonte_titulo, CORES["texto"], 31)
        self.texto_centralizado("SHOOTER HORIZONTAL PIXEL ART", self.fonte_pequena, CORES["amarelo"], 48)
        painel = pygame.Rect(60, 59, 200, 50)
        pygame.draw.rect(self.canvas, CORES["painel"], painel, border_radius=3)
        pygame.draw.rect(self.canvas, CORES["painel_borda"], painel, 1, border_radius=3)
        comandos = (
            "WASD / SETAS: MOVER", "ESPACO: PULSO", "P: PAUSA  M: MUDO", "DRONES VEM DA DIREITA",
        )
        for indice, linha in enumerate(comandos):
            self.texto_centralizado(linha, self.fonte_pequena, CORES["texto"], 68 + indice * 10, False)
        for botao in self.botoes_menu:
            botao.desenhar(self.canvas, self.fonte_media)

    def desenhar_jogo(self):
        for drone in self.drones:
            drone.desenhar(self.canvas, self.sprites, self.tempo)
        for tiro in self.tiros_inimigos:
            tiro.desenhar(self.canvas, self.sprites["tiro_inimigo"])
        for explosao in self.explosoes:
            explosao.desenhar(self.canvas)
        self.nave.desenhar(self.canvas, self.tempo)
        for tiro in self.tiros:
            tiro.desenhar(self.canvas, self.sprites["tiro_jogador"])
        self.desenhar_hud()
        self.desenhar_banner()
        if self.onda_fase == "contagem":
            numero = max(1, 1 + self.contador // 25)
            self.texto_centralizado(str(numero), self.fonte_contagem, CORES["verde"] if numero == 1 else CORES["amarelo"], 88)
        if self.aviso_tempo > 0:
            self.texto_centralizado(self.aviso, self.fonte_pequena, CORES["vermelho"], 160)
        if self.tempo_chiado > 0:
            self.desenhar_chiado()
        if self.pausado:
            self.desenhar_pausa()

    def desenhar_hud(self):
        pygame.draw.rect(self.canvas, (9, 14, 35), (0, 0, LARGURA_LOGICA, 15))
        pygame.draw.line(self.canvas, CORES["painel_borda"], (0, 14), (LARGURA_LOGICA, 14))
        for indice in range(VIDA_MAX):
            desenhar_coracao(self.canvas, 4 + indice * 9, 4, indice < self.nave.vida)
        sinal = self.fonte_pequena.render(f"SINAL {self.pontos}", True, CORES["texto"])
        self.canvas.blit(sinal, (35, 4))
        onda = self.fonte_pequena.render(f"ONDA {self.onda_atual}/3", True, CORES["texto"])
        self.canvas.blit(onda, onda.get_rect(center=(171, 8)))
        restantes = self.fonte_pequena.render(f"DRONES {len(self.drones)}", True, CORES["texto"])
        self.canvas.blit(restantes, restantes.get_rect(topright=(315, 4)))
        self.texto_centralizado("PROTEJA A ANTENA DE SERENOPOLIS", self.fonte_mini, CORES["texto"], 175, False)

    def desenhar_banner(self):
        if self.onda_fase == "mensagem":
            titulo = f"ONDA {self.onda_atual}/3"
            fala = "NIVALDO: " + MENSAGENS[self.onda_atual - 1]
        elif self.onda_fase == "pausa":
            titulo = f"ONDA {self.onda_atual} ELIMINADA"
            fala = "O CHIADO ESTA AUMENTANDO..."
        else:
            return
        painel = pygame.Rect(43, 70, 234, 31)
        pygame.draw.rect(self.canvas, CORES["painel"], painel, border_radius=3)
        pygame.draw.rect(self.canvas, CORES["amarelo"], painel, 1, border_radius=3)
        self.texto_centralizado(titulo, self.fonte_media, CORES["amarelo"], 79, False)
        self.texto_centralizado(fala, self.fonte_pequena, CORES["texto"], 91, False)

    def desenhar_chiado(self):
        filtro = pygame.Surface((LARGURA_LOGICA, ALTURA_LOGICA), pygame.SRCALPHA)
        filtro.fill((255, 30, 30, 24))
        for y in range(17, ALTURA_LOGICA, 3):
            if random.random() < 0.55:
                pygame.draw.line(filtro, (255, 255, 255, random.randint(30, 90)), (0, y), (LARGURA_LOGICA, y))
        self.canvas.blit(filtro, (0, 0))

    def desenhar_pausa(self):
        filtro = pygame.Surface((LARGURA_LOGICA, ALTURA_LOGICA), pygame.SRCALPHA)
        filtro.fill((0, 0, 0, 145))
        self.canvas.blit(filtro, (0, 0))
        self.texto_centralizado("PAUSA", self.fonte_grande, CORES["amarelo"], 82)
        self.texto_centralizado("P: CONTINUAR  ESC: MENU", self.fonte_pequena, CORES["texto"], 101)

    def desenhar_fim(self):
        filtro = pygame.Surface((LARGURA_LOGICA, ALTURA_LOGICA), pygame.SRCALPHA)
        filtro.fill((0, 0, 0, 160))
        self.canvas.blit(filtro, (0, 0))
        vitoria = self.estado == "vitoria"
        self.texto_centralizado("VITORIA!" if vitoria else "DERROTA", self.fonte_grande, CORES["verde"] if vitoria else CORES["vermelho"], 43)
        linhas = (
            ("OS ALIENS DESCOBRIRAM QUE ERA SO CHIADO.", "A ANTENA DE SERENOPOLIS ESTA SALVA.", f"SINAL RECUPERADO: {self.pontos}")
            if vitoria else
            ("OS ALIENS ALCANCARAM A ANTENA.", "AGORA A CIDADE SO RECEBE SINAL DE OUTRO PLANETA.", f"SINAL RECUPERADO: {self.pontos}")
        )
        for indice, linha in enumerate(linhas):
            self.texto_centralizado(linha, self.fonte_pequena, CORES["texto"], 72 + indice * 12)
        for botao in self.botoes_fim:
            botao.desenhar(self.canvas, self.fonte_media)


def _registrar(mensagem):
    try:
        print(mensagem)
    except Exception:
        pass


def executar_selftest():
    """Smoke test deterministico sem janela: exercita ondas, pausa e fim de jogo."""
    os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
    os.environ.setdefault("SDL_AUDIODRIVER", "dummy")
    random.seed(12345)
    jogo = Jogo()
    for _ in range(6):
        jogo.atualizar()
        jogo.desenhar()
    jogo.iniciar_partida()
    teclas = {
        pygame.K_LEFT: False, pygame.K_RIGHT: False, pygame.K_a: False, pygame.K_d: False,
        pygame.K_UP: False, pygame.K_DOWN: False, pygame.K_w: False, pygame.K_s: False,
        pygame.K_SPACE: True,
    }
    jogo.teclas = teclas
    frames = 0
    while frames < 7000:
        frames += 1
        teclas[pygame.K_w] = teclas[pygame.K_s] = False
        if jogo.drones:
            # O drone mais proximo da Antena e o mais urgente no shooter lateral.
            alvo = min(jogo.drones, key=lambda drone: drone.x)
            centro_nave = jogo.nave.y + jogo.nave.altura / 2
            centro_alvo = alvo.y + 8
            if centro_alvo < centro_nave - 2:
                teclas[pygame.K_w] = True
            elif centro_alvo > centro_nave + 2:
                teclas[pygame.K_s] = True
        if frames == 180:
            jogo.pausado = True
        elif frames == 190:
            jogo.pausado = False
        jogo.atualizar()
        jogo.desenhar()
        if jogo.estado in ("vitoria", "derrota"):
            break
    _registrar(
        f"selftest: estado={jogo.estado} onda={jogo.onda_atual} "
        f"vida={jogo.nave.vida} pontos={jogo.pontos} frames={frames}"
    )
    pygame.quit()
    return 0 if jogo.estado in ("vitoria", "derrota") else 1


def main():
    if "--selftest" in sys.argv:
        sys.exit(executar_selftest())
    Jogo().executar()


if __name__ == "__main__":
    main()
