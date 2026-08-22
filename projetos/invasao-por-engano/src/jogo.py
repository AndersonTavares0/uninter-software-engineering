"""Invasao Por Engano - shooter horizontal em Python + Pygame.

Cleberson conserta o radio comunitario de Estacao Aurora e, por acidente,
transmite "favor ignorar o chiado". Os aliens decodificam o chiado como
declaracao de guerra e lancam cinco fases de drones contra a cidade. Sem
exercito e sem nada fixo para defender, Cleberson decola com a nave de
manutencao improvisada para abater os drones antes que alcancem Estacao
Aurora. O jogo e desenhado diretamente em 960x540; os sprites sao pixel art
autorais ampliados com vizinho mais proximo para manter o estilo nitido.
"""

import ctypes
import math
import os
import random
import sys

import pygame

LARGURA, ALTURA = 960, 540
FPS = 60
VIDA_INICIAL = 3
VIDA_MAX = 4
KIT_FASE = 3
TITULO = "Invasao Por Engano"
ESCALA_SPRITE = 3
LIMITE_ESCAPE_DRONE = -30
MAX_TIROS_INIMIGOS = 5
LIMITE_NAVE_ESQ = 130
LIMITE_NAVE_DIR = 850
LIMITE_NAVE_CIMA = 60
LIMITE_NAVE_BAIXO = 468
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
    "ciano": (92, 224, 235),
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
    {"n": 4, "vel": 2.4, "amp": 0, "cd": (110, 160), "vel_tiro": 4.6,
     "sprite": "verde"},
    {"n": 5, "vel": 2.9, "amp": 45, "cd": (100, 145), "vel_tiro": 5.0,
     "sprite": "violeta"},
    {"n": 6, "vel": 3.4, "amp": 34, "cd": (92, 135), "vel_tiro": 5.4,
     "sprite": "vermelho"},
    {"n": 7, "vel": 3.8, "amp": 54, "cd": (85, 125), "vel_tiro": 5.8,
     "sprite": "dourado"},
    {"n": 8, "vel": 4.2, "amp": 48, "cd": (78, 115), "vel_tiro": 6.1,
     "sprite": "ciano"},
]
TOTAL_FASES = len(ONDAS)

VOLUMES = {
    "tiro": 0.50,
    "clique": 0.50,
    "dano": 0.50,
    "explosao": 0.50,
    "onda": 0.50,
    "tiro_inimigo": 0.14,
    "vitoria": 0.55,
}
VOLUME_MUSICA = 0.18
DIALOGOS = {
    "inicio": [
        ("CLEBERSON", "Central, confirma: eu só precisava apertar o botão azul?"),
        ("CENTRAL AURORA", "Você apertou o vermelho, Cleberson. O manual dizia 'não apertar'."),
        ("CLEBERSON", "O manual estava embaixo da fita isolante. Vai ou racha!"),
    ],
    "fases": [
        [
            ("CENTRAL AURORA", "Primeira incursão detectada. Quatro sondas vêm pela direita."),
            ("CLEBERSON", "Quatro? Eu só mandei 'ignorem o chiado' e eles entenderam 'venham brigar'."),
        ],
        [
            ("CLEBERSON", "A cidade não tem exército. Só tem café frio e esta nave de manutenção."),
            ("CENTRAL AURORA", "Interferência subiu. Cinco drones com oscilação. Mantenha a rota."),
        ],
        [
            ("CENTRAL AURORA", "Seis caças rápidos a caminho. Eles pararam de sondar e vieram pra cima."),
            ("CLEBERSON", "Se eu passar dessa, prometo ler o manual inteiro. Com lupa."),
        ],
        [
            ("CLEBERSON", "Esses dourados brilham mais que meu salário atrasado. Que exagero."),
            ("CENTRAL AURORA", "Fase quatro. Estratégia oficial continua sendo improvisar e não ser atingido."),
        ],
        [
            ("CLEBERSON", "Última fase. Agora vai ou racha, Estação Aurora."),
            ("CENTRAL AURORA", "Se segurar esta, a gente conserta o rádio sem você encostar de novo."),
        ],
    ],
    "vitoria": [
        ("CENTRAL AURORA", "Todas as cinco fases neutralizadas. A invasão acabou por engano."),
        ("CLEBERSON", "Eu avisei: era só chiado. Alguém me deve férias e um manual novo."),
    ],
    "derrota": [
        ("CENTRAL AURORA", "Perdemos contato com Estação Aurora. Os drones alcançaram a cidade."),
        ("CLEBERSON", "Eu só queria consertar o rádio do tempo..."),
    ],
}


def caminho_base():
    if getattr(sys, "frozen", False):
        return getattr(sys, "_MEIPASS", os.path.dirname(os.path.abspath(sys.executable)))
    return os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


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
    """Carrega os PNGs autorais e amplia 3x com vizinho mais proximo."""
    nomes = (
        "nave_0", "nave_1", "drone_verde_0", "drone_verde_1",
        "drone_violeta_0", "drone_violeta_1", "drone_vermelho_0",
        "drone_vermelho_1", "drone_dourado_0", "drone_dourado_1",
        "drone_ciano_0", "drone_ciano_1", "tiro_jogador", "tiro_inimigo",
    )
    sprites = {}
    for nome in nomes:
        arquivo = caminho_asset("sprites", nome + ".png")
        if not os.path.exists(arquivo):
            raise FileNotFoundError(
                f"Sprite ausente: {arquivo}. Execute tools/gera_sprites.py antes de jogar."
            )
        imagem = pygame.image.load(arquivo).convert_alpha()
        largura, altura = imagem.get_size()
        sprites[nome] = pygame.transform.scale(
            imagem, (largura * ESCALA_SPRITE, altura * ESCALA_SPRITE))
    return sprites


def carregar_ui():
    """Carrega retratos e kit de vida, ampliados com vizinho mais proximo."""
    ui = {}
    for nome in ("retrato_cleberson", "retrato_central", "extra_vida"):
        arquivo = caminho_asset("ui", nome + ".png")
        if not os.path.exists(arquivo):
            raise FileNotFoundError(
                f"UI ausente: {arquivo}. Execute tools/gera_ui.py antes de jogar."
            )
        imagem = pygame.image.load(arquivo).convert_alpha()
        largura, altura = imagem.get_size()
        ui[nome] = pygame.transform.scale(
            imagem, (largura * ESCALA_SPRITE, altura * ESCALA_SPRITE))
    arquivo = caminho_asset("ui", "kit_vida.png")
    if not os.path.exists(arquivo):
        raise FileNotFoundError(
            f"UI ausente: {arquivo}. Execute tools/gera_ui.py antes de jogar."
        )
    imagem = pygame.image.load(arquivo).convert_alpha()
    largura, altura = imagem.get_size()
    ui["kit_vida"] = pygame.transform.scale(
        imagem, (largura * ESCALA_SPRITE, altura * ESCALA_SPRITE))
    return ui


def quebrar_texto(texto, fonte, largura_max):
    palavras = texto.split()
    linhas = []
    atual = ""
    for palavra in palavras:
        teste = (atual + " " + palavra).strip()
        if fonte.size(teste)[0] <= largura_max:
            atual = teste
        else:
            if atual:
                linhas.append(atual)
            atual = palavra
    if atual:
        linhas.append(atual)
    return linhas if linhas else [texto]


class Estrela:
    """Estrela pequena que desliza para a esquerda no ceu em movimento."""

    def __init__(self):
        self.x = random.randrange(LARGURA)
        self.y = random.randrange(45, 360)
        self.vel = random.choice((0.3, 0.5, 0.8, 1.2))
        self.fase = random.uniform(0, math.tau)

    def atualizar(self):
        self.x -= self.vel
        self.fase += 0.09
        if self.x < 0:
            self.x = LARGURA - 1
            self.y = random.randrange(45, 360)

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
    """Montanhas arredondadas de uma cidade costeira ficticia."""
    largura = 1400
    tela = pygame.Surface((largura, ALTURA), pygame.SRCALPHA)
    pygame.draw.polygon(
        tela, (22, 50, 78),
        [(0, 420), (90, 380), (180, 390), (285, 300), (360, 335),
         (455, 405), (570, 352), (675, 388), (790, 314), (900, 350),
         (1010, 405), (1125, 345), (1235, 380), (1325, 315), (1400, 360),
         (1400, ALTURA), (0, ALTURA)],
    )
    pygame.draw.polygon(
        tela, CORES["serras"],
        [(0, 448), (110, 410), (205, 425), (310, 346), (382, 373),
         (500, 438), (625, 395), (730, 430), (850, 365), (940, 392),
         (1060, 444), (1170, 388), (1280, 420), (1370, 360), (1400, 378),
         (1400, ALTURA), (0, ALTURA)],
    )
    for x, y in ((310, 346), (850, 365), (1370, 360)):
        pygame.draw.line(tela, (57, 78, 107), (x, y), (x + 55, y + 45), 2)
    return tela


def gerar_baia():
    """Baia distante com reflexos de luz, inspirada em paisagem costeira."""
    largura = 1400
    tela = pygame.Surface((largura, ALTURA), pygame.SRCALPHA)
    pygame.draw.rect(tela, (13, 45, 71, 210), (0, 382, largura, 116))
    pygame.draw.line(tela, (62, 116, 135, 170), (0, 386), (largura, 386), 2)
    for y in range(398, 492, 13):
        pygame.draw.line(tela, (31, 86, 109, 125), (0, y), (largura, y), 1)
    for x in range(35, largura, 87):
        comprimento = random.randint(10, 34)
        pygame.draw.line(tela, (245, 196, 83, 115), (x, 418), (x + comprimento, 418), 2)
        pygame.draw.line(tela, (92, 202, 213, 90), (x + 14, 447), (x + comprimento + 5, 447), 1)
    return tela


def gerar_cidade():
    """Skyline costeiro com apartamentos, morros e luzes quentes."""
    largura = 1400
    tela = pygame.Surface((largura, ALTURA), pygame.SRCALPHA)
    x = 0
    while x < largura:
        predio_largura = random.randint(55, 105)
        predio_altura = random.randint(120, 210)
        y = ALTURA - predio_altura
        cor_predio = random.choice((CORES["cidade"], (27, 34, 63), (31, 40, 70)))
        pygame.draw.rect(tela, cor_predio, (x, y, predio_largura, predio_altura))
        pygame.draw.line(tela, (42, 53, 90), (x, y), (x + predio_largura - 1, y))
        for janela_x in range(x + 12, x + predio_largura - 8, 22):
            for janela_y in range(y + 16, ALTURA - 18, 28):
                if random.random() < 0.38:
                    pygame.draw.rect(tela, CORES["cidade_luz"], (janela_x, janela_y, 6, 9))
        if random.random() < 0.22:
            pygame.draw.rect(tela, (42, 53, 90), (x + predio_largura // 2 - 3, y - 27, 6, 27))
            pygame.draw.rect(tela, (55, 69, 108), (x + predio_largura // 2 - 15, y - 36, 30, 12))
        if random.random() < 0.16:
            pygame.draw.polygon(tela, (32, 45, 63), [(x, y), (x + predio_largura // 2, y - 20),
                                                      (x + predio_largura, y),])
        x += predio_largura + random.randint(6, 21)
    for x in range(20, largura, 170):
        base = random.randint(405, 452)
        pygame.draw.line(tela, (15, 30, 45), (x, base), (x + 28, base - 48), 4)
        pygame.draw.line(tela, (15, 30, 45), (x + 28, base - 48), (x + 54, base), 3)
        pygame.draw.circle(tela, (44, 79, 71), (x + 28, base - 55), 7)
    return tela


def gerar_primeiro_plano():
    """Telhados, postes e fios de um bairro costeiro em primeiro plano."""
    largura = 1400
    tela = pygame.Surface((largura, ALTURA), pygame.SRCALPHA)
    pygame.draw.rect(tela, CORES["frente"], (0, 498, largura, 42))
    for x in range(-45, largura + 60, 156):
        altura = random.randint(24, 51)
        pygame.draw.polygon(tela, (7, 10, 25),
                            [(x, 498), (x + 66, 498 - altura), (x + 138, 498), (x + 138, 540), (x, 540)])
        pygame.draw.line(tela, (57, 65, 95), (x + 15, 432), (x + 15, 498))
        pygame.draw.line(tela, (57, 65, 95), (x + 15, 441), (x + 144, 453))
        pygame.draw.line(tela, (30, 38, 58), (x + 15, 447), (x + 156, 426), 2)
    return tela


class Nave:
    """Nave de manutencao de Cleberson, sempre voltada para a direita."""

    def __init__(self, sprites):
        self.sprites = sprites
        self.largura, self.altura = sprites["nave_0"].get_size()
        self.x = 213.0
        self.y = (ALTURA - self.altura) / 2
        self.vel = 6.5
        self.vida = VIDA_INICIAL
        self.invulneravel = 0
        self.cooldown_tiro = 0

    @property
    def retangulo(self):
        return pygame.Rect(int(self.x) + 12, int(self.y) + 9,
                           self.largura - 21, self.altura - 18)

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
            return Projetil(self.x + self.largura - 9,
                            self.y + self.altura / 2 - 6, 15.0, 24, 12)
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


class Projetil:
    """Projetil horizontal; a direcao distingue jogador e inimigos."""

    def __init__(self, x, y, velocidade, largura, altura):
        self.x = x
        self.y = y
        self.velocidade = velocidade
        self.largura = largura
        self.altura = altura

    @property
    def retangulo(self):
        return pygame.Rect(int(self.x), int(self.y), self.largura, self.altura)

    def atualizar(self):
        self.x += self.velocidade

    def desenhar(self, tela, sprite):
        tela.blit(sprite, (int(self.x), int(self.y)))


class Drone:
    """Drone alienigena que entra pela direita e tenta alcancar a cidade."""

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
        largura = {"verde": 78, "violeta": 84, "vermelho": 81,
                   "dourado": 87, "ciano": 90}[self.tipo]
        altura = {"verde": 48, "violeta": 51, "vermelho": 51,
                  "dourado": 54, "ciano": 54}[self.tipo]
        return pygame.Rect(int(self.x) + 9, int(self.y) + 9, largura - 18, altura - 18)

    def atualizar(self):
        self.x -= self.velocidade
        self.fase += 0.045
        self.y = self.y_base + math.sin(self.fase) * self.amplitude
        self.y = max(LIMITE_NAVE_CIMA, min(LIMITE_NAVE_BAIXO - 45, self.y))
        self.cooldown_tiro = max(0, self.cooldown_tiro - 1)

    def tentar_atirar(self):
        if self.x < LARGURA + 9 and self.cooldown_tiro <= 0:
            self.cooldown_tiro = random.randint(*self.intervalo_tiro)
            return Projetil(self.x + 3, self.y + 18,
                            -self.velocidade_tiro, 21, 21)
        return None

    def desenhar(self, tela, sprites, tempo):
        tela.blit(self.imagem(sprites, tempo), (int(self.x), int(self.y)))


class KitVida:
    """Kit de manutencao que concede uma vida extra, sem excesso."""

    def __init__(self, x, y):
        self.x = x
        self.y_base = y
        self.y = y
        self.velocidade = 2.6
        self.fase = random.uniform(0, math.tau)
        self.coletado = False

    @property
    def retangulo(self):
        return pygame.Rect(int(self.x) + 6, int(self.y) + 6, 42, 30)

    def atualizar(self):
        self.x -= self.velocidade
        self.fase += 0.08
        self.y = self.y_base + math.sin(self.fase) * 10
        self.y = max(LIMITE_NAVE_CIMA, min(LIMITE_NAVE_BAIXO - 36, self.y))

    def desenhar(self, tela, sprite, tempo):
        brilho = 1 if (tempo // 12) % 2 == 0 else 0
        if brilho:
            pygame.draw.rect(tela, (255, 240, 120, 45),
                             (int(self.x) - 4, int(self.y) - 4, 62, 50), border_radius=8)
        tela.blit(sprite, (int(self.x), int(self.y)))
        # Pequeno brilho pulsante
        if (tempo // 8) % 2 == 0:
            pygame.draw.rect(tela, (255, 255, 255, 90),
                             (int(self.x) + 14, int(self.y) + 6, 12, 2))


class Explosao:
    """Explosao curta com particulas quadradas para combinar com pixel art."""

    def __init__(self, x, y, pequena=False):
        self.x = x
        self.y = y
        self.vida = 12 if pequena else 18
        self.max_vida = self.vida
        self.particulas = [
            (random.uniform(0, math.tau), random.uniform(0.7, 2.2), random.choice((2, 3, 5)))
            for _ in range(10 if pequena else 16)
        ]

    def atualizar(self):
        self.vida -= 1

    def desenhar(self, tela):
        progresso = 1 - self.vida / self.max_vida
        cor = CORES["explosao"] if self.vida > self.max_vida // 3 else CORES["amarelo"]
        for angulo, velocidade, tamanho in self.particulas:
            distancia = progresso * velocidade * 36
            x = int(self.x + math.cos(angulo) * distancia)
            y = int(self.y + math.sin(angulo) * distancia)
            pygame.draw.rect(tela, cor, (x, y, tamanho, tamanho))
        if self.vida > self.max_vida // 2:
            pygame.draw.rect(tela, (255, 240, 184),
                             (int(self.x) - 3, int(self.y) - 3, 9, 9))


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
        pygame.draw.rect(tela, cor, self.retangulo, border_radius=12)
        pygame.draw.rect(tela, CORES["painel_borda"], self.retangulo, 2, border_radius=12)
        texto = fonte.render(self.texto, True, CORES["texto"])
        tela.blit(texto, texto.get_rect(center=self.retangulo.center))


def desenhar_coracao(tela, x, y, preenchido):
    cor = CORES["vermelho"] if preenchido else CORES["vermelho_apagado"]
    pygame.draw.circle(tela, cor, (x, y), 8)
    pygame.draw.circle(tela, cor, (x + 16, y), 8)
    pygame.draw.polygon(tela, cor, [(x - 8, y + 6), (x + 24, y + 6), (x + 8, y + 20)])
    if preenchido:
        pygame.draw.circle(tela, CORES["texto"], (x + 4, y - 4), 3)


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
        self.relogio = pygame.time.Clock()
        self.fonte_mini = pygame.font.Font(None, 16)
        self.fonte_pequena = pygame.font.Font(None, 20)
        self.fonte_media = pygame.font.Font(None, 28)
        self.fonte_titulo = pygame.font.Font(None, 44)
        self.fonte_grande = pygame.font.Font(None, 60)
        self.fonte_contagem = pygame.font.Font(None, 120)
        self.sprites = carregar_sprites()
        self.ui = carregar_ui()
        self.sons = carregar_sons()
        self.mudo = False
        self.iniciar_musica()
        self.ceu = self.gerar_ceu()
        self.estrelas = [Estrela() for _ in range(80)]
        self.serras = CamadaParallax(gerar_serras(), 0.36)
        self.baia = CamadaParallax(gerar_baia(), 0.55)
        self.cidade = CamadaParallax(gerar_cidade(), 1.2)
        self.frente = CamadaParallax(gerar_primeiro_plano(), 2.55)
        self.linhas_velocidade = []
        self.hud_superficie = pygame.Surface((LARGURA, 42), pygame.SRCALPHA)
        self.hud_superficie.fill((9, 14, 35, 190))
        self.alerta_superficie = self.gerar_alerta_superficie()
        self.estado = "splash"
        self.tempo = 0
        self.teclas = pygame.key.get_pressed()
        self.criar_botoes()
        self.resetar_partida()

    def gerar_ceu(self):
        ceu = pygame.Surface((LARGURA, ALTURA))
        for y in range(ALTURA):
            fator = y / (ALTURA - 1)
            cor = tuple(
                int(a + (b - a) * fator)
                for a, b in zip(CORES["ceu_topo"], CORES["ceu_base"])
            )
            pygame.draw.line(ceu, cor, (0, y), (LARGURA, y))
        pygame.draw.circle(ceu, CORES["lua"], (790, 100), 45)
        pygame.draw.circle(ceu, CORES["lua_sombra"], (774, 90), 12)
        pygame.draw.circle(ceu, CORES["lua_sombra"], (807, 117), 9)
        pygame.draw.circle(ceu, CORES["lua_sombra"], (800, 85), 6)
        return ceu

    def gerar_alerta_superficie(self):
        """Faixa vermelha na borda esquerda quando um drone se aproxima."""
        superficie = pygame.Surface((180, ALTURA), pygame.SRCALPHA)
        for x in range(180):
            alfa = int(110 * (1 - x / 180) ** 2)
            for y in range(0, ALTURA, 2):
                superficie.set_at((x, y), (243, 82, 82, alfa))
        return superficie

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
            Botao("INICIAR MISSAO", 310, 350, 340, 54,
                  CORES["botao"], CORES["botao_suspenso"], self.iniciar_partida),
            Botao("SAIR", 310, 418, 340, 54,
                  CORES["botao_sair"], CORES["botao_sair_suspenso"], self.sair),
        ]
        self.botoes_fim = [
            Botao("TENTAR DE NOVO", 310, 362, 340, 54,
                  CORES["botao"], CORES["botao_suspenso"], self.iniciar_partida),
            Botao("VOLTAR AO MENU", 310, 430, 340, 54,
                  CORES["botao_sair"], CORES["botao_sair_suspenso"], self.voltar_menu),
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
        self.kit = None
        self.kit_coletado = False
        self.onda_atual = 0
        self.onda_fase = "contagem"
        self.contador = 0
        self.pontos = 0
        self.tempo_chiado = 0
        self.aviso = ""
        self.aviso_tempo = 0
        self.pausado = False
        self.linhas_velocidade = []
        self.dialogo_tipo = None
        self.dialogo_fase = 0
        self.dialogo_indice = 0

    def iniciar_onda(self, numero):
        configuracao = ONDAS[numero - 1]
        self.estado = "jogo"
        self.onda_atual = numero
        self.onda_fase = "contagem"
        self.contador = 75
        self.drones = []
        self.tiros_inimigos.clear()
        for indice in range(configuracao["n"]):
            x = LARGURA + 42 + indice * 135
            y = random.randint(80, 430)
            self.drones.append(Drone(x, y, configuracao))
        self.tentar_surgir_kit()
        self.som("onda")

    def tentar_surgir_kit(self):
        if self.kit_coletado or self.kit is not None:
            return
        if self.onda_atual != KIT_FASE:
            return
        if self.nave.vida >= VIDA_MAX:
            return
        # Um unico kit na fase intermediaria
        x = LARGURA + 260
        y = random.randint(100, 420)
        self.kit = KitVida(x, y)

    def abrir_dialogo(self, tipo, fase=0):
        self.dialogo_tipo = tipo
        self.dialogo_fase = fase
        self.dialogo_indice = 0
        self.estado = "dialogo"

    def linhas_dialogo(self):
        if self.dialogo_tipo == "fases":
            return DIALOGOS["fases"][self.dialogo_fase - 1]
        return DIALOGOS[self.dialogo_tipo]

    def avancar_dialogo(self):
        linhas = self.linhas_dialogo()
        if self.dialogo_indice < len(linhas) - 1:
            self.dialogo_indice += 1
            self.som("clique")
            return
        tipo = self.dialogo_tipo
        fase = self.dialogo_fase
        self.dialogo_tipo = None
        if tipo == "inicio":
            self.abrir_dialogo("fases", 1)
        elif tipo == "fases":
            self.iniciar_onda(fase)
        elif tipo in ("vitoria", "derrota"):
            self.estado = tipo
        self.som("clique")

    def iniciar_partida(self):
        self.resetar_partida()
        self.abrir_dialogo("inicio")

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
                elif self.estado == "dialogo":
                    if evento.key in (pygame.K_RETURN, pygame.K_SPACE):
                        self.avancar_dialogo()
                    elif evento.key == pygame.K_ESCAPE:
                        self.voltar_menu()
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
                self.clicar(evento.pos)

    def clicar(self, posicao):
        if self.estado == "splash":
            self.estado = "menu"
            self.som("clique")
            return
        if self.estado == "dialogo":
            self.avancar_dialogo()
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
                self.linhas_velocidade.append([LARGURA, random.randint(70, 470), random.randint(15, 45)])
        for linha in self.linhas_velocidade[:]:
            linha[0] -= 7.2
            if linha[0] + linha[2] < 0:
                self.linhas_velocidade.remove(linha)

    def atualizar(self):
        self.tempo += 1
        self.atualizar_cenario()
        if self.estado == "menu":
            for botao in self.botoes_menu:
                botao.atualizar(pygame.mouse.get_pos())
        elif self.estado == "jogo":
            self.atualizar_jogo()
        elif self.estado in ("vitoria", "derrota"):
            for botao in self.botoes_fim:
                botao.atualizar(pygame.mouse.get_pos())

    def atualizar_jogo(self):
        if self.pausado:
            return
        self.tempo_chiado = max(0, self.tempo_chiado - 1)
        self.aviso_tempo = max(0, self.aviso_tempo - 1)
        if self.onda_fase == "contagem":
            self.contador -= 1
            if self.contador <= 0:
                self.onda_fase = "ativa"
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
        self.atualizar_kit()
        for explosao in self.explosoes:
            explosao.atualizar()
        self.explosoes = [explosao for explosao in self.explosoes if explosao.vida > 0]
        if self.nave.vida <= 0:
            self.abrir_dialogo("derrota")
        elif not self.drones:
            if self.onda_atual == TOTAL_FASES:
                self.abrir_dialogo("vitoria")
                self.som("vitoria")
            else:
                self.abrir_dialogo("fases", self.onda_atual + 1)

    def aplicar_dano_na_nave(self, x, y):
        if self.nave.tomar_dano():
            self.som("dano")
            self.tempo_chiado = 30
            self.explosoes.append(Explosao(x, y, pequena=True))
            return True
        return False

    def atualizar_tiros(self):
        for tiro in self.tiros[:]:
            tiro.atualizar()
            if tiro.x > LARGURA + 30:
                self.tiros.remove(tiro)
                continue
            for drone in self.drones[:]:
                if tiro.retangulo.colliderect(drone.retangulo):
                    self.tiros.remove(tiro)
                    self.drones.remove(drone)
                    self.explosoes.append(Explosao(drone.x + 36, drone.y + 24))
                    self.pontos += PONTOS_POR_ABATE
                    self.som("explosao")
                    break
        for tiro in self.tiros_inimigos[:]:
            tiro.atualizar()
            if tiro.x < -30:
                self.tiros_inimigos.remove(tiro)
            elif tiro.retangulo.colliderect(self.nave.retangulo):
                self.tiros_inimigos.remove(tiro)
                self.aplicar_dano_na_nave(tiro.x, tiro.y)

    def atualizar_drones(self):
        for drone in self.drones[:]:
            drone.atualizar()
            tiro = drone.tentar_atirar() if len(self.tiros_inimigos) < MAX_TIROS_INIMIGOS else None
            if tiro:
                self.tiros_inimigos.append(tiro)
                self.som("tiro_inimigo")
            if drone.retangulo.colliderect(self.nave.retangulo):
                self.drones.remove(drone)
                self.explosoes.append(Explosao(drone.x + 36, drone.y + 24))
                self.aplicar_dano_na_nave(drone.x, drone.y)
            elif drone.x < LIMITE_ESCAPE_DRONE:
                self.drones.remove(drone)
                if self.aplicar_dano_na_nave(16, drone.y + 24):
                    self.aviso = "O DRONE ALCANÇOU A CIDADE!"
                    self.aviso_tempo = 70

    def atualizar_kit(self):
        if self.kit is None:
            return
        self.kit.atualizar()
        if self.kit.retangulo.colliderect(self.nave.retangulo):
            if self.nave.vida < VIDA_MAX:
                self.nave.vida += 1
                self.kit_coletado = True
                self.aviso = "KIT DE MANUTENÇÃO! +1 VIDA"
                self.aviso_tempo = 90
                self.som("onda")
                self.explosoes.append(Explosao(self.kit.x + 20, self.kit.y + 14, pequena=True))
            else:
                self.aviso = "VIDA MÁXIMA!"
                self.aviso_tempo = 60
            self.kit = None
        elif self.kit.x < -60:
            self.kit = None

    def desenhar_cenario(self):
        self.tela.blit(self.ceu, (0, 0))
        for estrela in self.estrelas:
            estrela.desenhar(self.tela)
        self.serras.desenhar(self.tela)
        self.baia.desenhar(self.tela)
        self.cidade.desenhar(self.tela)
        for x, y, tamanho in self.linhas_velocidade:
            pygame.draw.line(self.tela, (94, 127, 181), (int(x), y), (int(x + tamanho), y))
        self.frente.desenhar(self.tela)

    def desenhar(self):
        self.desenhar_cenario()
        if self.estado == "splash":
            self.desenhar_splash()
        elif self.estado == "menu":
            self.desenhar_menu()
        elif self.estado == "jogo":
            self.desenhar_jogo()
        elif self.estado == "dialogo":
            self.desenhar_dialogo()
        else:
            self.desenhar_fim()

    def texto_centralizado(self, texto, fonte, cor, y, sombra=True):
        imagem = fonte.render(texto, True, cor)
        retangulo = imagem.get_rect(center=(LARGURA // 2, y))
        if sombra:
            escuro = fonte.render(texto, True, CORES["texto_sombra"])
            self.tela.blit(escuro, retangulo.move(2, 2))
        self.tela.blit(imagem, retangulo)

    def desenhar_splash(self):
        tamanho = int(56 + 12 * math.sin(self.tempo / 42))
        fonte_titulo = pygame.font.Font(None, max(44, tamanho))
        titulo = fonte_titulo.render(TITULO.upper(), True, CORES["texto"])
        sombra = fonte_titulo.render(TITULO.upper(), True, CORES["texto_sombra"])
        ret = titulo.get_rect(center=(LARGURA // 2, 200))
        self.tela.blit(sombra, ret.move(3, 3))
        self.tela.blit(titulo, ret)
        self.texto_centralizado("ESTAÇÃO AURORA PRECISA DE VOCÊ",
                                self.fonte_media, CORES["amarelo"], 262)
        self.texto_centralizado("TRABALHO DE LINGUAGEM DE PROGRAMAÇÃO - UNINTER",
                                self.fonte_pequena, CORES["texto"], 300)
        if (self.tempo // 28) % 2 == 0:
            self.texto_centralizado("CLIQUE OU ESPAÇO PARA CONTINUAR",
                                    self.fonte_media, CORES["texto"], 460)

    def desenhar_menu(self):
        self.texto_centralizado(TITULO.upper(), self.fonte_titulo, CORES["texto"], 82)
        self.texto_centralizado(f"SOBREVIVA ÀS {TOTAL_FASES} FASES DE DRONES",
                                self.fonte_media, CORES["amarelo"], 122)
        self.texto_centralizado("CLEBERSON: 'Eu só queria consertar o rádio do tempo...'",
                                self.fonte_pequena, CORES["texto"], 146, False)
        painel = pygame.Rect(230, 166, 500, 158)
        superficie = pygame.Surface(painel.size, pygame.SRCALPHA)
        superficie.fill((12, 16, 44, 205))
        self.tela.blit(superficie, painel.topleft)
        pygame.draw.rect(self.tela, CORES["painel_borda"], painel, 2, border_radius=8)
        self.texto_centralizado("RÁDIO COMUNITÁRIO DE ESTAÇÃO AURORA",
                                self.fonte_mini, CORES["amarelo"], 186, False)
        comandos = (
            "WASD / SETAS: MOVER",
            "ESPAÇO: CANHÃO DE PULSO",
            "DRONES QUE PASSAREM ATINGEM A CIDADE",
            "P: PAUSA   M: MUDO",
        )
        for indice, linha in enumerate(comandos):
            self.texto_centralizado(linha, self.fonte_media, CORES["texto"], 216 + indice * 30, False)
        for botao in self.botoes_menu:
            botao.desenhar(self.tela, self.fonte_media)

    def desenhar_jogo(self):
        for drone in self.drones:
            drone.desenhar(self.tela, self.sprites, self.tempo)
        if self.kit is not None:
            self.kit.desenhar(self.tela, self.ui["kit_vida"], self.tempo)
        for tiro in self.tiros_inimigos:
            tiro.desenhar(self.tela, self.sprites["tiro_inimigo"])
        for explosao in self.explosoes:
            explosao.desenhar(self.tela)
        self.nave.desenhar(self.tela, self.tempo)
        for tiro in self.tiros:
            tiro.desenhar(self.tela, self.sprites["tiro_jogador"])
        self.desenhar_hud()
        self.desenhar_alerta_cidade()
        if self.onda_fase == "contagem":
            numero = max(1, 1 + self.contador // 25)
            self.texto_centralizado(str(numero), self.fonte_contagem,
                                    CORES["verde"] if numero == 1 else CORES["amarelo"], 250)
        if self.aviso_tempo > 0:
            self.texto_centralizado(self.aviso, self.fonte_media, CORES["vermelho"], 496)
        if self.tempo_chiado > 0:
            self.desenhar_chiado()
        if self.pausado:
            self.desenhar_pausa()

    def desenhar_hud(self):
        self.tela.blit(self.hud_superficie, (0, 0))
        for indice in range(VIDA_INICIAL):
            desenhar_coracao(self.tela, 22 + indice * 34, 22, indice < self.nave.vida)
        pontos_x = 150
        if self.nave.vida > VIDA_INICIAL:
            pygame.draw.rect(self.tela, (20, 29, 60), (132, 5, 150, 33), border_radius=6)
            pygame.draw.rect(self.tela, CORES["amarelo"], (132, 5, 150, 33), 1, border_radius=6)
            self.tela.blit(self.ui["extra_vida"], (140, 15))
            extra = self.fonte_mini.render("REPARO EXTRA", True, CORES["amarelo"])
            self.tela.blit(extra, extra.get_rect(midleft=(180, 22)))
            pontos_x = 300
        pontos = self.fonte_media.render(f"PONTOS {self.pontos}", True, CORES["texto"])
        self.tela.blit(pontos, pontos.get_rect(midleft=(pontos_x, 22)))
        onda = self.fonte_media.render(f"FASE {self.onda_atual}/{TOTAL_FASES}", True, CORES["amarelo"])
        self.tela.blit(onda, onda.get_rect(center=(LARGURA // 2, 22)))
        restantes = self.fonte_media.render(f"DRONES {len(self.drones)}", True, CORES["texto"])
        self.tela.blit(restantes, restantes.get_rect(midright=(LARGURA - 24, 22)))
        self.desenhar_controles()

    def desenhar_controles(self):
        painel = pygame.Rect(0, ALTURA - 28, LARGURA, 28)
        superficie = pygame.Surface(painel.size, pygame.SRCALPHA)
        superficie.fill((8, 14, 35, 220))
        self.tela.blit(superficie, painel.topleft)
        pygame.draw.line(self.tela, CORES["painel_borda"], (0, painel.top),
                         (LARGURA, painel.top), 1)
        controles = (
            "WASD / SETAS: MOVER    ESPAÇO: ATIRAR    "
            "P: PAUSAR    M: MUDO    ESC: MENU"
        )
        self.texto_centralizado(controles, self.fonte_mini, CORES["texto"],
                                ALTURA - 14, False)

    def desenhar_retrato(self, centro, interlocutor):
        """Retrato autoral em pixel art, distinto entre Cleberson e Central."""
        x, y = centro
        pygame.draw.rect(self.tela, (22, 30, 61), (x - 72, y - 72, 144, 144), border_radius=10)
        pygame.draw.rect(self.tela, CORES["painel_borda"], (x - 72, y - 72, 144, 144), 2, border_radius=10)
        chave = "retrato_cleberson" if interlocutor == "CLEBERSON" else "retrato_central"
        sprite = self.ui.get(chave) if hasattr(self, "ui") else None
        if sprite is not None:
            self.tela.blit(sprite, (x - 72, y - 72))
        else:
            # Fallback geométrico caso o asset falhe
            pygame.draw.circle(self.tela, (224, 177, 131), (x, y - 8), 30)

    def desenhar_dialogo(self):
        """Cena de dialogo pausada: o jogador avanca manualmente."""
        escurecer = pygame.Surface((LARGURA, ALTURA), pygame.SRCALPHA)
        escurecer.fill((4, 7, 24, 135))
        self.tela.blit(escurecer, (0, 0))
        linhas = self.linhas_dialogo()
        interlocutor, fala = linhas[self.dialogo_indice]
        total = len(linhas)
        self.desenhar_retrato((145, 276), interlocutor)
        painel = pygame.Rect(245, 204, 600, 144)
        superficie = pygame.Surface(painel.size, pygame.SRCALPHA)
        superficie.fill((10, 17, 42, 235))
        self.tela.blit(superficie, painel.topleft)
        pygame.draw.rect(self.tela, CORES["ciano"], painel, 2, border_radius=10)
        titulos = {
            "inicio": "BRIEFING INICIAL",
            "fases": f"FASE {self.dialogo_fase}/{TOTAL_FASES}",
            "vitoria": "EPÍLOGO: MISSÃO CUMPRIDA",
            "derrota": "EPÍLOGO: SINAL PERDIDO",
        }
        self.texto_centralizado(titulos[self.dialogo_tipo], self.fonte_mini,
                                CORES["verde"], 222, False)
        nome_txt = f"{interlocutor}  •  {self.dialogo_indice + 1}/{total}"
        nome = self.fonte_media.render(nome_txt, True, CORES["amarelo"])
        self.tela.blit(nome, (270, 240))
        falas = quebrar_texto(fala, self.fonte_pequena, 545)
        for i, linha in enumerate(falas[:3]):
            img = self.fonte_pequena.render(linha, True, CORES["texto"])
            self.tela.blit(img, (270, 266 + i * 20))
        prompt = "ESPAÇO / ENTER / CLIQUE PARA CONTINUAR  ▶"
        if (self.tempo // 24) % 2 == 0:
            self.texto_centralizado(prompt, self.fonte_mini, CORES["texto"], 414, False)

    def desenhar_chiado(self):
        superficie = pygame.Surface((LARGURA, ALTURA), pygame.SRCALPHA)
        superficie.fill((255, 30, 30, 18))
        for y in range(50, ALTURA, 6):
            if random.random() < 0.55:
                pygame.draw.line(superficie, (255, 255, 255, random.randint(30, 90)),
                                 (0, y), (LARGURA, y))
        self.tela.blit(superficie, (0, 0))

    def desenhar_alerta_cidade(self):
        """Alerta de borda quando um drone se aproxima da cidade."""
        if not any(drone.x < 240 for drone in self.drones):
            return
        self.tela.blit(self.alerta_superficie, (0, 0))
        if (self.tempo // 20) % 2 == 0:
            self.texto_centralizado("INVASOR PRÓXIMO DA CIDADE",
                                    self.fonte_pequena, CORES["vermelho"], 64)

    def desenhar_pausa(self):
        escurecer = pygame.Surface((LARGURA, ALTURA), pygame.SRCALPHA)
        escurecer.fill((0, 0, 0, 145))
        self.tela.blit(escurecer, (0, 0))
        self.texto_centralizado("PAUSA", self.fonte_grande, CORES["amarelo"], 230)
        self.texto_centralizado("P: CONTINUAR   ESC: MENU", self.fonte_media, CORES["texto"], 280)

    def desenhar_fim(self):
        escurecer = pygame.Surface((LARGURA, ALTURA), pygame.SRCALPHA)
        escurecer.fill((0, 0, 0, 160))
        self.tela.blit(escurecer, (0, 0))
        vitoria = self.estado == "vitoria"
        self.texto_centralizado("VITÓRIA!" if vitoria else "DERROTA",
                                self.fonte_grande,
                                CORES["verde"] if vitoria else CORES["vermelho"], 130)
        mensagem = "TODAS AS FASES CONCLUÍDAS" if vitoria else "A CIDADE PRECISA DE OUTRA TENTATIVA"
        self.texto_centralizado(mensagem, self.fonte_media, CORES["texto"], 220)
        self.texto_centralizado(f"PONTOS: {self.pontos}", self.fonte_media,
                                CORES["amarelo"], 264)
        for botao in self.botoes_fim:
            botao.desenhar(self.tela, self.fonte_media)


def _registrar(mensagem):
    try:
        print(mensagem)
    except Exception:
        pass


def executar_selftest():
    """Smoke test deterministico que atravessa dialogos e cinco fases."""
    os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
    os.environ.setdefault("SDL_AUDIODRIVER", "dummy")
    random.seed(12345)
    jogo = Jogo()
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
            alvo = min(jogo.drones, key=lambda drone: drone.x)
            centro_nave = jogo.nave.y + jogo.nave.altura / 2
            centro_alvo = alvo.y + 24
            if centro_alvo < centro_nave - 6:
                teclas[pygame.K_w] = True
            elif centro_alvo > centro_nave + 6:
                teclas[pygame.K_s] = True
        if frames == 180:
            jogo.pausado = True
        elif frames == 190:
            jogo.pausado = False
        if jogo.estado == "dialogo":
            jogo.avancar_dialogo()
        if jogo.estado == "jogo":
            jogo.tiros_inimigos.clear()
        jogo.atualizar()
        jogo.desenhar()
        if jogo.estado in ("vitoria", "derrota"):
            break
    _registrar(
        f"selftest: estado={jogo.estado} onda={jogo.onda_atual} "
        f"vida={jogo.nave.vida} pontos={jogo.pontos} frames={frames}"
    )
    if jogo.estado != "vitoria" or jogo.onda_atual != TOTAL_FASES:
        pygame.quit()
        return 1
    # Teste dedicado a diálogos e kit sem interferir na vitória
    assert VIDA_INICIAL == 3 and VIDA_MAX == 4, "Vida inicial/max inválidos"
    assert all(jogo.fonte_pequena.size(fala)[0] <= 860 for _, fala in DIALOGOS["inicio"]), "Fala inicial muito longa"
    # Quebra de texto não deve estourar o painel de 545px
    for _, fala in DIALOGOS["inicio"]:
        linhas = quebrar_texto(fala, jogo.fonte_pequena, 545)
        assert len(linhas) <= 3, f"Fala excede 3 linhas: {fala}"
    for fase in DIALOGOS["fases"]:
        for _, fala in fase:
            assert len(quebrar_texto(fala, jogo.fonte_pequena, 545)) <= 3
    random.seed(999)
    jogo2 = Jogo()
    jogo2.iniciar_partida()
    while jogo2.estado == "dialogo":
        jogo2.avancar_dialogo()
        jogo2.atualizar()
    jogo2.nave.vida = 2
    jogo2.onda_atual = KIT_FASE
    jogo2.kit = None
    jogo2.kit_coletado = False
    jogo2.tentar_surgir_kit()
    assert jogo2.kit is not None, "Kit deveria surgir na fase 3 com vida < max"
    jogo2.kit.x = jogo2.nave.x + 10
    jogo2.kit.y = jogo2.nave.y + 10
    jogo2.kit.y_base = jogo2.kit.y
    jogo2.atualizar_kit()
    assert jogo2.nave.vida == 3, "Kit deveria conceder +1 vida"
    assert jogo2.kit is None and jogo2.kit_coletado, "Kit deveria sumir após coleta"
    jogo2.tentar_surgir_kit()
    assert jogo2.kit is None, "Kit não deve surgir duas vezes"
    jogo2.nave.vida = VIDA_MAX
    jogo2.kit_coletado = False
    jogo2.onda_atual = KIT_FASE
    jogo2.tentar_surgir_kit()
    assert jogo2.kit is None, "Kit não deve surgir com vida máxima"
    # Teste de limite: vida nunca passa de VIDA_MAX
    jogo2.nave.vida = VIDA_MAX
    jogo2.kit = KitVida(jogo2.nave.x + 10, jogo2.nave.y + 10)
    jogo2.kit_coletado = False
    jogo2.atualizar_kit()
    assert jogo2.nave.vida == VIDA_MAX, "Vida não pode exceder VIDA_MAX"
    pygame.quit()
    return 0


def main():
    if "--selftest" in sys.argv:
        sys.exit(executar_selftest())
    Jogo().executar()


if __name__ == "__main__":
    main()
