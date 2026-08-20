# -*- coding: utf-8 -*-
"""
Operação Sinal Perdido
Jogo 2D em Python + Pygame — Disciplina Linguagem de Programação Aplicada (UNINTER)

Na pequena cidade fictícia de Serenópolis do Norte, o técnico de rádio Nivaldo
aperta o botão errado e manda "Quem estiver ouvindo, favor ignorar o chiado."
Uma frota alienígena interpreta a mensagem como um desafio de guerra e vem
capturar a antena. Nivaldo entra na nave de manutenção adaptada com lanternas,
fita isolante e um canhão de pulso improvisado para defender a antena e
sobreviver às três ondas de invasores.
"""

import math
import os
import random
import sys

import pygame

# ---------------------------------------------------------------------------
# Constantes
# ---------------------------------------------------------------------------
LARGURA = 960
ALTURA = 540
FPS = 60
VIDA_MAX = 3
TITULO = "Operação Sinal Perdido"

# Limites de movimento da nave (não entra no HUD nem na cidade/antena)
Y_MIN = 60
Y_MAX = ALTURA - 110

# Paleta cartunesca do jogo
CORES = {
    "ceu_topo": (24, 30, 72),
    "ceu_base": (6, 8, 26),
    "estrela": (255, 255, 235),
    "lua": (240, 240, 210),
    "lua_sombra": (205, 205, 175),
    "cidade": (14, 16, 38),
    "janela": (255, 210, 90),
    "antena": (155, 165, 190),
    "antena_escuro": (95, 105, 130),
    "sinal_vermelho": (255, 70, 70),
    "nave_corpo": (95, 205, 255),
    "nave_escuro": (45, 120, 175),
    "nave_cockpit": (200, 245, 255),
    "nave_fita": (225, 185, 60),
    "nave_lanterna": (255, 245, 200),
    "propulsor": (255, 150, 50),
    "tiro_jogador": (130, 255, 255),
    "tiro_inimigo": (255, 95, 220),
    "explosao": (255, 160, 60),
    "branco": (255, 255, 255),
    "preto": (0, 0, 0),
    "vermelho": (235, 80, 80),
    "vermelho_apagado": (70, 45, 45),
    "texto_claro": (235, 235, 235),
    "texto_escuro": (30, 34, 60),
    "painel": (28, 34, 68),
    "painel_contorno": (110, 130, 200),
    "botao": (60, 90, 170),
    "botao_suspenso": (85, 120, 205),
    "botao_sair": (150, 60, 60),
    "botao_sair_suspenso": (185, 80, 80),
    "banner": (12, 16, 44),
    "banner_borda": (255, 215, 90),
    "amarelo": (255, 215, 90),
    "verde": (110, 225, 120),
}

# Configuração das três ondas: quantidade, velocidade, movimento lateral,
# cadência de tiro e velocidade do projétil inimigo
ONDAS = [
    {"n": 4, "vel": 1.2, "amp": 0, "cd": (75, 115), "vel_tiro": 4.0,
     "cor": (145, 255, 125), "cor_domo": (205, 255, 190)},
    {"n": 6, "vel": 1.6, "amp": 95, "cd": (65, 100), "vel_tiro": 4.5,
     "cor": (190, 145, 255), "cor_domo": (225, 205, 255)},
    {"n": 8, "vel": 2.1, "amp": 60, "cd": (60, 90), "vel_tiro": 5.0,
     "cor": (255, 125, 125), "cor_domo": (255, 205, 205)},
]

# Pontos por drone abatido
PONTOS_POR_ABATE = 10

# Volume base de cada efeito sonoro (a música usa volume próprio)
VOLUMES = {
    "tiro": 0.5,
    "clique": 0.5,
    "dano": 0.5,
    "explosao": 0.5,
    "onda": 0.5,
    "tiro_inimigo": 0.18,
}
VOLUME_MUSICA = 0.3

# Falas de Nivaldo ao longo das ondas
MENSAGENS = [
    "Acho que eles entenderam errado.",
    "Não deixa eles chegarem perto da antena!",
    "Depois disso eu nunca mais conserto rádio de madrugada.",
]


def caminho_base():
    """Pasta do executável (empacotado) ou do script (desenvolvimento)."""
    if getattr(sys, "frozen", False):
        return os.path.dirname(os.path.abspath(sys.executable))
    return os.path.dirname(os.path.abspath(__file__))


def caminho_asset(*partes):
    """Caminho relativo para os assets, sempre junto ao executável/script."""
    return os.path.join(caminho_base(), "assets", *partes)


def carregar_sons():
    """Carrega os WAVs da pasta assets/sons. Sem som, o jogo segue rodando."""
    sons = {}
    for nome in ("tiro", "clique", "dano", "explosao", "onda", "tiro_inimigo"):
        arquivo = caminho_asset("sons", nome + ".wav")
        if os.path.exists(arquivo):
            try:
                sons[nome] = pygame.mixer.Sound(arquivo)
                sons[nome].set_volume(VOLUMES.get(nome, 0.5))
            except pygame.error:
                pass
    return sons


# ---------------------------------------------------------------------------
# Elementos de cenário
# ---------------------------------------------------------------------------
class Estrela:
    """Estrela que pisca e desce devagar (parallax em duas camadas)."""

    def __init__(self):
        self.x = random.randrange(0, LARGURA)
        self.y = random.randrange(0, ALTURA)
        # Velocidades diferentes criam a sensação de profundidade
        self.vel = random.choice([0.12, 0.12, 0.3, 0.3, 0.55])
        self.tamanho = 2 if self.vel > 0.35 else 1
        self.fase = random.uniform(0, math.tau)

    def atualizar(self):
        self.fase += 0.05
        self.y += self.vel
        if self.y > ALTURA:
            self.y = 0
            self.x = random.randrange(0, LARGURA)

    def desenhar(self, tela):
        brilho = int(110 + 110 * math.sin(self.fase))
        pygame.draw.circle(tela, (brilho, brilho, brilho + 12), (int(self.x), int(self.y)), self.tamanho)


class EstrelaCadente:
    """Meteoro ocasional que cruza o céu com rastro."""

    def __init__(self):
        self.x = random.randrange(0, LARGURA)
        self.y = random.randrange(-50, 200)
        self.vel = random.uniform(7, 10)
        self.vida = 40

    def atualizar(self):
        self.x -= self.vel
        self.y += self.vel * 0.45
        self.vida -= 1

    def desenhar(self, tela):
        pygame.draw.line(tela, CORES["estrela"],
                         (int(self.x), int(self.y)),
                         (int(self.x + self.vel * 3.2), int(self.y - self.vel * 1.6)), 2)
        pygame.draw.circle(tela, CORES["branco"], (int(self.x), int(self.y)), 2)


def gerar_cidade():
    """Silhueta da cidade fictícia com janelas acesas (gerada uma única vez)."""
    edificios = []
    x = 0
    while x < LARGURA:
        largura = random.randint(45, 95)
        altura = random.randint(35, 95)
        edificios.append((x, ALTURA - altura, largura, altura))
        x += largura + random.randint(2, 14)
    janelas = []
    for bx, by, bw, bh in edificios:
        for wx in range(bx + 6, bx + bw - 6, 13):
            for wy in range(by + 9, by + bh - 6, 13):
                if random.random() < 0.35:
                    janelas.append((wx, wy, 4, 5))
    return edificios, janelas


def desenhar_antena(tela, tempo):
    """Antena comunitária grande ao fundo, com a luz vermelha piscando."""
    cx = LARGURA // 2
    base = ALTURA - 30
    aceso = (tempo // 25) % 2 == 0
    cor = CORES

    # Mastro e braços
    pygame.draw.rect(tela, cor["antena"], (cx - 4, 155, 8, base - 155))
    pygame.draw.line(tela, cor["antena"], (cx - 42, 235), (cx + 42, 235), 4)
    pygame.draw.line(tela, cor["antena"], (cx - 32, 305), (cx + 32, 305), 4)

    # Base com pernas de apoio
    pygame.draw.polygon(
        tela, cor["antena_escuro"],
        [(cx - 26, base), (cx - 14, base - 26), (cx - 4, base - 26), (cx - 4, base)],
    )
    pygame.draw.polygon(
        tela, cor["antena_escuro"],
        [(cx + 26, base), (cx + 14, base - 26), (cx + 4, base - 26), (cx + 4, base)],
    )
    pygame.draw.rect(tela, cor["antena_escuro"], (cx - 14, base - 18, 28, 18))

    # Prato parabólico voltado para o céu
    pygame.draw.arc(tela, cor["antena"], (cx - 48, 100, 96, 80),
                    math.radians(180), math.radians(360), 6)
    pygame.draw.line(tela, cor["antena"], (cx, 180), (cx, 105), 3)
    pygame.draw.circle(tela, cor["antena"], (cx, 103), 6)

    # Luz de sinal piscando no topo do mastro
    if aceso:
        pygame.draw.circle(tela, cor["sinal_vermelho"], (cx, 150), 6)
        pygame.draw.circle(tela, cor["sinal_vermelho"], (cx, 150), 10, 2)


def desenhar_cenario(tela, estrelas, tempo, cidade):
    """Céu em gradiente + lua + estrelas + cidade + antena."""
    for i in range(60):
        fator = i / 59
        cor = tuple(
            int(a + (b - a) * fator) for a, b in zip(CORES["ceu_topo"], CORES["ceu_base"])
        )
        pygame.draw.rect(tela, cor, (0, i * 9, LARGURA, 10))

    for e in estrelas:
        e.desenhar(tela)

    # Lua com crateras
    lua_x, lua_y = LARGURA - 130, 70
    pygame.draw.circle(tela, CORES["lua"], (lua_x, lua_y), 42)
    pygame.draw.circle(tela, CORES["lua_sombra"], (lua_x - 16, lua_y - 8), 9)
    pygame.draw.circle(tela, CORES["lua_sombra"], (lua_x + 12, lua_y + 10), 7)
    pygame.draw.circle(tela, CORES["lua_sombra"], (lua_x + 6, lua_y - 18), 5)

    desenhar_antena(tela, tempo)

    edificios, janelas = cidade
    for bx, by, bw, bh in edificios:
        pygame.draw.rect(tela, CORES["cidade"], (bx, by, bw, bh))
    for wx, wy, ww, wh in janelas:
        pygame.draw.rect(tela, CORES["janela"], (wx, wy, ww, wh))


# ---------------------------------------------------------------------------
# Entidades do jogo
# ---------------------------------------------------------------------------
class Nave:
    """Nave de manutenção do Nivaldo: fita isolante, lanternas e canhão."""

    def __init__(self):
        self.largura = 64
        self.altura = 46
        self.x = (LARGURA - self.largura) / 2
        self.y = ALTURA - 130
        self.vel = 6.5
        self.vida = VIDA_MAX
        self.invulneravel = 0
        self.cooldown_tiro = 0
        self.inclinacao = 0.0

    @property
    def retangulo(self):
        return pygame.Rect(self.x, self.y, self.largura, self.altura)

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
        self.x = max(8, min(LARGURA - self.largura - 8, self.x))
        self.y = max(Y_MIN, min(Y_MAX, self.y))

        # Inclinação suave ao virar (visual cartunesco)
        alvo = 0.0
        if direita:
            alvo = -7.0
        elif esquerda:
            alvo = 7.0
        self.inclinacao += (alvo - self.inclinacao) * 0.2

    def tentar_atirar(self):
        if self.cooldown_tiro <= 0:
            self.cooldown_tiro = 12
            return Tiro(self.x + self.largura / 2, self.y - 6)
        return None

    def tomar_dano(self):
        """Aplica dano só quando a invulnerabilidade terminou."""
        if self.invulneravel <= 0:
            self.vida -= 1
            self.invulneravel = 90
            return True
        return False

    def desenhar(self, tela, tempo):
        # Pisca enquanto está invulnerável (efeito visual breve)
        if self.invulneravel > 0 and (tempo // 6) % 2 == 0:
            return

        # Desenha a nave numa superfície própria e rotaciona conforme a inclinação
        superficie = pygame.Surface((100, 84), pygame.SRCALPHA)
        c = CORES
        x, y = 18, 22

        # Canhão de pulso improvisado
        pygame.draw.rect(superficie, c["nave_escuro"], (x + 27, y - 6, 10, 12), border_radius=3)

        # Propulsores com chama animada
        chama = 5 + (tempo // 4) % 4
        pygame.draw.polygon(superficie, c["propulsor"],
                            [(x + 10, y + 38), (x + 16, y + 38), (x + 13, y + 38 + chama)])
        pygame.draw.polygon(superficie, c["propulsor"],
                            [(x + 48, y + 38), (x + 54, y + 38), (x + 51, y + 38 + chama)])

        # Corpo principal
        pygame.draw.rect(superficie, c["nave_corpo"], (x + 6, y + 10, 52, 30), border_radius=9)
        pygame.draw.polygon(superficie, c["nave_corpo"],
                            [(x + 18, y + 12), (x + 46, y + 12), (x + 32, y - 2)])

        # Cockpit
        pygame.draw.ellipse(superficie, c["nave_cockpit"], (x + 20, y + 15, 24, 13))
        pygame.draw.ellipse(superficie, c["nave_escuro"], (x + 30, y + 18, 10, 7), 1)

        # Fita isolante diagonal
        pygame.draw.polygon(superficie, c["nave_fita"],
                            [(x + 12, y + 14), (x + 19, y + 14), (x + 9, y + 39), (x + 2, y + 39)])

        # Lanternas e feixes de luz
        pygame.draw.circle(superficie, c["nave_lanterna"], (x + 16, y + 38), 3)
        pygame.draw.circle(superficie, c["nave_lanterna"], (x + 48, y + 38), 3)
        pygame.draw.polygon(superficie, c["nave_lanterna"],
                            [(x + 14, y + 40), (x + 19, y + 40), (x + 16, y + 46), (x + 12, y + 46)])
        pygame.draw.polygon(superficie, c["nave_lanterna"],
                            [(x + 46, y + 40), (x + 51, y + 40), (x + 49, y + 46), (x + 45, y + 46)])

        pygame.draw.rect(superficie, c["nave_escuro"], (x + 6, y + 10, 52, 30), 2, border_radius=9)

        # Rotaciona e reposiciona no centro da nave
        rotacionada = pygame.transform.rotate(superficie, self.inclinacao)
        ret = rotacionada.get_rect(
            center=(self.x + self.largura / 2, self.y + self.altura / 2))
        tela.blit(rotacionada, ret)


class Tiro:
    """Pulso de energia disparado pela nave."""

    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.vel = 11
        self.raio = 5

    @property
    def retangulo(self):
        return pygame.Rect(self.x - 6, self.y - 6, 12, 12)

    def atualizar(self):
        self.y -= self.vel

    def desenhar(self, tela):
        pygame.draw.circle(tela, CORES["tiro_jogador"], (int(self.x), int(self.y)), self.raio + 4, 1)
        pygame.draw.circle(tela, CORES["tiro_jogador"], (int(self.x), int(self.y)), self.raio)
        pygame.draw.circle(tela, CORES["branco"], (int(self.x), int(self.y)), 2)


class TiroInimigo:
    """Projétil alienígena que desce até o jogador."""

    def __init__(self, x, y, vel=5.0):
        self.x = x
        self.y = y
        self.vel = vel
        self.raio = 6

    @property
    def retangulo(self):
        return pygame.Rect(self.x - 6, self.y - 6, 12, 12)

    def atualizar(self):
        self.y += self.vel

    def desenhar(self, tela):
        pygame.draw.circle(tela, CORES["tiro_inimigo"], (int(self.x), int(self.y)), self.raio + 4, 1)
        pygame.draw.circle(tela, CORES["tiro_inimigo"], (int(self.x), int(self.y)), self.raio)
        pygame.draw.circle(tela, CORES["branco"], (int(self.x), int(self.y)), 2)


class Drone:
    """Nave alienígena de ataque. Desce, oscila e dispara."""

    def __init__(self, x, y, vel, amplitude, fase, cor, cor_domo,
                 intervalo=(75, 115), vel_tiro=5.0):
        self.x = x
        self.x_base = x
        self.y = y
        self.vel = vel
        self.amplitude = amplitude
        self.fase = fase
        self.cor = cor
        self.cor_domo = cor_domo
        self.largura = 48
        self.altura = 32
        self.intervalo = intervalo
        self.vel_tiro = vel_tiro
        self.cooldown_tiro = random.randint(*intervalo)

    @property
    def retangulo(self):
        return pygame.Rect(self.x - self.largura / 2, self.y, self.largura, self.altura)

    def atualizar(self):
        self.y += self.vel
        if self.amplitude:
            self.x = self.x_base + math.sin(self.fase) * self.amplitude
            self.fase += 0.035
        if self.cooldown_tiro > 0:
            self.cooldown_tiro -= 1

    def tentar_atirar(self):
        # Só atira quando já entrou na tela
        if self.y > -10 and self.cooldown_tiro <= 0:
            self.cooldown_tiro = random.randint(*self.intervalo)
            return TiroInimigo(self.x, self.y + self.altura, self.vel_tiro)
        return None

    def desenhar(self, tela, tempo):
        x, y = int(self.x), int(self.y)
        # Disco do disco-voador
        pygame.draw.ellipse(tela, self.cor, (x - 24, y + 8, 48, 14))
        pygame.draw.ellipse(tela, CORES["branco"], (x - 24, y + 8, 48, 14), 1)
        # Domo do cockpit
        pygame.draw.circle(tela, self.cor_domo, (x, y + 8), 10)
        # Perninhas
        pygame.draw.rect(tela, self.cor, (x - 14, y + 20, 4, 10))
        pygame.draw.rect(tela, self.cor, (x + 10, y + 20, 4, 10))
        # Luz piscando
        if (tempo // 18) % 2 == 0:
            pygame.draw.circle(tela, CORES["branco"], (x, y - 2), 3)


class Explosao:
    """Explosão curta e cartunesca com partículas."""

    def __init__(self, x, y, pequena=False):
        self.x = x
        self.y = y
        self.vida = 14 if pequena else 22
        self.max_vida = self.vida
        self.particulas = [
            (random.uniform(0, math.tau), random.uniform(1.5, 3.5)) for _ in range(8)
        ]

    def atualizar(self):
        self.vida -= 1

    def desenhar(self, tela):
        t = 1 - self.vida / self.max_vida
        raio = int(4 + t * 10)
        pygame.draw.circle(tela, CORES["explosao"], (int(self.x), int(self.y)), raio)
        pygame.draw.circle(tela, CORES["branco"], (int(self.x), int(self.y)), max(1, raio // 2))
        for angulo, dist in self.particulas:
            px = self.x + math.cos(angulo) * dist * t * 8
            py = self.y + math.sin(angulo) * dist * t * 8
            pygame.draw.circle(tela, CORES["explosao"], (int(px), int(py)), 2)


# ---------------------------------------------------------------------------
# Interface
# ---------------------------------------------------------------------------
class Botao:
    def __init__(self, texto, x, y, largura, altura, cor, cor_suspensa, acao=None):
        self.retangulo = pygame.Rect(x, y, largura, altura)
        self.texto = texto
        self.cor = cor
        self.cor_suspensa = cor_suspensa
        self.acao = acao
        self.suspenso = False

    def atualizar(self, mouse):
        self.suspenso = self.retangulo.collidepoint(mouse)

    def clicar(self):
        if self.acao:
            self.acao()

    def desenhar(self, tela, fonte):
        cor = self.cor_suspensa if self.suspenso else self.cor
        pygame.draw.rect(tela, cor, self.retangulo, border_radius=12)
        pygame.draw.rect(tela, CORES["painel_contorno"], self.retangulo, 2, border_radius=12)
        texto = fonte.render(self.texto, True, CORES["branco"])
        tela.blit(texto, texto.get_rect(center=self.retangulo.center))


def desenhar_coracao(tela, x, y, raio=8, cor=None, preenchido=True):
    cor = cor or CORES["vermelho"]
    if not preenchido:
        cor = CORES["vermelho_apagado"]
    pygame.draw.circle(tela, cor, (x, y), raio)
    pygame.draw.circle(tela, cor, (x + 2 * raio, y), raio)
    pygame.draw.polygon(tela, cor,
                        [(x - raio, y + raio), (x + 3 * raio, y + raio), (x + raio, y + 2 * raio + 6)])
    if preenchido:
        pygame.draw.circle(tela, CORES["branco"], (x + 3, y - 3), raio // 3)


# ---------------------------------------------------------------------------
# Jogo
# ---------------------------------------------------------------------------
class Jogo:
    def __init__(self):
        pygame.init()
        pygame.mixer.init()
        self.tela = pygame.display.set_mode((LARGURA, ALTURA))
        pygame.display.set_caption(TITULO)
        icone = caminho_asset("icone.ico")
        if os.path.exists(icone):
            try:
                pygame.display.set_icon(pygame.image.load(icone))
            except pygame.error:
                pass
        self.relogio = pygame.time.Clock()
        self.fonte_grande = pygame.font.Font(None, 62)
        self.fonte_titulo = pygame.font.Font(None, 46)
        self.fonte_media = pygame.font.Font(None, 28)
        self.fonte_pequena = pygame.font.Font(None, 22)
        self.fonte_botao = pygame.font.Font(None, 30)
        self.fonte_contagem = pygame.font.Font(None, 120)

        self.sons = carregar_sons()
        self.mudo = False
        self.iniciar_musica()
        self.estrelas = [Estrela() for _ in range(85)]
        self.estrelas_cadentes = []
        self.cidade = gerar_cidade()
        self.hud_superficie = pygame.Surface((LARGURA, 42), pygame.SRCALPHA)
        self.hud_superficie.fill((10, 12, 40, 170))

        self.estado = "splash"
        self.tempo = 0
        self.teclas = pygame.key.get_pressed()
        self.criar_botoes()
        self.resetar_partida()

    def iniciar_musica(self):
        """Música de fundo em loop (canal de música, separado dos efeitos)."""
        try:
            pygame.mixer.music.load(caminho_asset("sons", "fundo.wav"))
            pygame.mixer.music.set_volume(VOLUME_MUSICA)
            pygame.mixer.music.play(-1)
        except Exception:
            pass

    def aplicar_volume(self):
        """Aplica o mudo (ou restaura) em todos os sons e na música."""
        for nome, som in self.sons.items():
            som.set_volume(0.0 if self.mudo else VOLUMES.get(nome, 0.5))
        try:
            pygame.mixer.music.set_volume(0.0 if self.mudo else VOLUME_MUSICA)
        except Exception:
            pass

    def alternar_mudo(self):
        self.mudo = not self.mudo
        self.aplicar_volume()

    def som(self, nome):
        if nome in self.sons:
            self.sons[nome].play()

    def criar_botoes(self):
        cx = LARGURA // 2
        self.botoes_menu = [
            Botao("Defender a antena", cx - 150, 350, 300, 54,
                  CORES["botao"], CORES["botao_suspenso"],
                  acao=self.iniciar_partida),
            Botao("Sair", cx - 150, 418, 300, 54,
                  CORES["botao_sair"], CORES["botao_sair_suspenso"],
                  acao=self.sair),
        ]
        self.botoes_fim = [
            Botao("Tentar novamente", cx - 150, 360, 300, 54,
                  CORES["botao"], CORES["botao_suspenso"],
                  acao=self.iniciar_partida),
            Botao("Voltar ao menu", cx - 150, 428, 300, 54,
                  CORES["botao_sair"], CORES["botao_sair_suspenso"],
                  acao=lambda: setattr(self, "estado", "menu")),
        ]

    def sair(self):
        self.rodando = False

    def resetar_partida(self):
        self.nave = Nave()
        self.tiros = []
        self.tiros_inimigos = []
        self.drones = []
        self.explosoes = []
        self.onda_atual = 0
        self.onda_fase = "parado"
        self.contador = 0
        self.pontos = 0
        self.tempo_chiado = 0
        self.pausado = False

    def iniciar_onda(self, numero):
        cfg = ONDAS[numero - 1]
        self.onda_atual = numero
        self.onda_fase = "mensagem"
        self.contador = 150
        self.drones = []
        for i in range(cfg["n"]):
            x = random.randint(90, LARGURA - 90)
            y = -40 - i * 48
            self.drones.append(
                Drone(x, y, cfg["vel"], cfg["amp"], random.uniform(0, math.tau),
                      cfg["cor"], cfg["cor_domo"], cfg["cd"], cfg["vel_tiro"])
            )
        self.som("onda")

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
                if self.estado == "splash" and evento.key in (
                        pygame.K_SPACE, pygame.K_RETURN, pygame.K_ESCAPE):
                    self.estado = "menu"
                    self.som("clique")
                elif self.estado == "menu" and evento.key == pygame.K_ESCAPE:
                    self.rodando = False
                elif self.estado == "menu" and evento.key in (
                        pygame.K_RETURN, pygame.K_SPACE):
                    self.iniciar_partida()
                elif self.estado == "jogo":
                    if evento.key == pygame.K_ESCAPE:
                        self.estado = "menu"
                        self.som("clique")
                    elif evento.key == pygame.K_p:
                        self.pausado = not self.pausado
                        self.som("clique")
                elif self.estado in ("vitoria", "derrota"):
                    if evento.key == pygame.K_ESCAPE:
                        self.estado = "menu"
                        self.som("clique")
                    elif evento.key == pygame.K_RETURN:
                        self.iniciar_partida()
                if evento.key == pygame.K_m:
                    self.alternar_mudo()
            elif evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1:
                self.clicar(evento.pos)

    def iniciar_partida(self):
        """Começa (ou recomeça) uma partida do zero."""
        self.resetar_partida()
        self.iniciar_onda(1)
        self.estado = "jogo"

    def clicar(self, pos):
        if self.estado == "splash":
            self.estado = "menu"
            self.som("clique")
        elif self.estado == "menu":
            for botao in self.botoes_menu:
                if botao.retangulo.collidepoint(pos):
                    self.som("clique")
                    botao.clicar()
        elif self.estado in ("vitoria", "derrota"):
            for botao in self.botoes_fim:
                if botao.retangulo.collidepoint(pos):
                    self.som("clique")
                    botao.clicar()

    # ------------------------------------------------------------------
    def atualizar(self):
        self.tempo += 1
        for e in self.estrelas:
            e.atualizar()

        # Estrelas cadentes ocasionais (não durante a pausa do jogador)
        if self.estado != "splash" and random.random() < 0.0035 and len(self.estrelas_cadentes) < 3:
            self.estrelas_cadentes.append(EstrelaCadente())
        for meteor in self.estrelas_cadentes[:]:
            meteor.atualizar()
            if meteor.vida <= 0 or meteor.x < -80:
                self.estrelas_cadentes.remove(meteor)

        if self.estado == "splash":
            pass
        elif self.estado == "menu":
            mouse = pygame.mouse.get_pos()
            for botao in self.botoes_menu:
                botao.atualizar(mouse)
        elif self.estado == "jogo":
            self.atualizar_jogo()
        elif self.estado in ("vitoria", "derrota"):
            mouse = pygame.mouse.get_pos()
            for botao in self.botoes_fim:
                botao.atualizar(mouse)

    def atualizar_jogo(self):
        if self.pausado:
            return

        if self.tempo_chiado > 0:
            self.tempo_chiado -= 1

        if self.onda_fase == "mensagem":
            self.contador -= 1
            if self.contador <= 0:
                self.onda_fase = "contagem"
                self.contador = 90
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

        # Onda ativa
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
        self.explosoes = [e for e in self.explosoes if e.vida > 0]

        if self.nave.vida <= 0:
            self.estado = "derrota"
        elif not self.drones:
            if self.onda_atual >= len(ONDAS):
                self.estado = "vitoria"
                self.som("vitoria")
            else:
                self.onda_fase = "pausa"
                self.contador = 90

    def atualizar_tiros(self):
        # Tiros do jogador
        for tiro in self.tiros[:]:
            tiro.atualizar()
            if tiro.y < -20:
                self.tiros.remove(tiro)
                continue
            atingiu = False
            for drone in self.drones[:]:
                if drone.retangulo.colliderect(tiro.retangulo):
                    self.drones.remove(drone)
                    self.tiros.remove(tiro)
                    self.explosoes.append(Explosao(drone.x, drone.y))
                    self.pontos += PONTOS_POR_ABATE
                    self.som("explosao")
                    atingiu = True
                    break
            if atingiu:
                continue

        # Tiros inimigos
        retangulo_nave = self.nave.retangulo
        for tiro in self.tiros_inimigos[:]:
            tiro.atualizar()
            if tiro.y > ALTURA + 20:
                self.tiros_inimigos.remove(tiro)
            elif tiro.retangulo.colliderect(retangulo_nave):
                self.tiros_inimigos.remove(tiro)
                if self.nave.tomar_dano():
                    self.som("dano")
                    self.tempo_chiado = 36
                    self.explosoes.append(Explosao(tiro.x, tiro.y, pequena=True))

    def atualizar_drones(self):
        retangulo_nave = self.nave.retangulo
        for drone in self.drones[:]:
            drone.atualizar()
            tiro = drone.tentar_atirar()
            if tiro:
                self.tiros_inimigos.append(tiro)
                self.som("tiro_inimigo")
            if drone.retangulo.colliderect(retangulo_nave):
                self.drones.remove(drone)
                self.explosoes.append(Explosao(drone.x, drone.y))
                if self.nave.tomar_dano():
                    self.som("dano")
                    self.tempo_chiado = 36
            elif drone.y > ALTURA + 20:
                # O drone alcançou a antena: ela é atingida e custa 1 vida
                self.drones.remove(drone)
                self.explosoes.append(Explosao(drone.x, ALTURA - 20))
                self.nave.vida -= 1
                self.som("dano")
                self.tempo_chiado = 36
                self.aviso = "A antena foi atingida!"
                self.aviso_tempo = 70

    # ------------------------------------------------------------------
    def desenhar(self):
        desenhar_cenario(self.tela, self.estrelas, self.tempo, self.cidade)
        for meteor in self.estrelas_cadentes:
            meteor.desenhar(self.tela)

        if self.estado == "splash":
            self.desenhar_splash()
        elif self.estado == "menu":
            self.desenhar_menu()
        elif self.estado == "jogo":
            self.desenhar_jogo()
        else:
            self.desenhar_fim()

    def desenhar_splash(self):
        t = self.tempo

        # Título com leve pulsação
        tamanho = int(54 + 10 * math.sin(t / 42))
        fonte = pygame.font.Font(None, max(42, tamanho))
        titulo = fonte.render(TITULO.upper(), True, CORES["branco"])
        sombra = fonte.render(TITULO.upper(), True, CORES["texto_escuro"])
        ret = titulo.get_rect(center=(LARGURA // 2, 190))
        self.tela.blit(sombra, ret.move(3, 3))
        self.tela.blit(titulo, ret)

        subtitulo = self.fonte_media.render(
            "Serenópolis do Norte precisa de você", True, CORES["amarelo"])
        self.tela.blit(subtitulo, subtitulo.get_rect(center=(LARGURA // 2, 240)))

        # Linha de créditos do trabalho
        trabalho = self.fonte_pequena.render(
            "Trabalho de Linguagem de Programação Aplicada - UNINTER",
            True, CORES["texto_claro"])
        self.tela.blit(trabalho, trabalho.get_rect(center=(LARGURA // 2, 300)))

        # Aviso piscante
        if (t // 30) % 2 == 0:
            aviso = self.fonte_media.render(
                "Clique ou pressione ESPAÇO para continuar", True, CORES["texto_claro"])
            self.tela.blit(aviso, aviso.get_rect(center=(LARGURA // 2, ALTURA - 80)))

    def desenhar_menu(self):
        # Subtítulo e título
        titulo = self.fonte_titulo.render(TITULO.upper(), True, CORES["branco"])
        self.tela.blit(titulo, titulo.get_rect(center=(LARGURA // 2, 135)))
        subtitulo = self.fonte_media.render(
            "Uma invasão alienígena meio desastrada em Serenópolis do Norte", True,
            CORES["amarelo"],
        )
        self.tela.blit(subtitulo, subtitulo.get_rect(center=(LARGURA // 2, 178)))

        # Painel de comandos
        painel = pygame.Rect(LARGURA // 2 - 210, 208, 420, 128)
        superficie = pygame.Surface(painel.size, pygame.SRCALPHA)
        superficie.fill((12, 16, 44, 200))
        self.tela.blit(superficie, painel.topleft)
        pygame.draw.rect(self.tela, CORES["painel_contorno"], painel, 2, border_radius=8)

        comandos = [
            "A / D  ou  ← →: mover",
            "W / S  ou  ↑ ↓: subir e descer",
            "Espaço: atirar",
            "ESC: voltar ao menu ou sair",
            "M: mudo   ·   P: pausa",
        ]
        for i, linha in enumerate(comandos):
            texto = self.fonte_pequena.render(linha, True, CORES["texto_claro"])
            self.tela.blit(texto, texto.get_rect(
                center=(LARGURA // 2, 222 + i * 24)))

        for botao in self.botoes_menu:
            botao.desenhar(self.tela, self.fonte_botao)

    def desenhar_jogo(self):
        # Drones, projéteis e explosões atrás da nave
        for drone in self.drones:
            drone.desenhar(self.tela, self.tempo)
        for tiro in self.tiros_inimigos:
            tiro.desenhar(self.tela)
        for explosao in self.explosoes:
            explosao.desenhar(self.tela)

        self.nave.desenhar(self.tela, self.tempo)

        for tiro in self.tiros:
            tiro.desenhar(self.tela)

        self.desenhar_hud()
        self.desenhar_banner()

        if self.onda_fase == "contagem":
            self.desenhar_contagem()

        if self.tempo_chiado > 0:
            self.desenhar_chiado()

        if self.pausado:
            self.desenhar_pausa()

    def desenhar_contagem(self):
        numero = 1 + self.contador // 30
        cor = CORES["verde"] if numero == 1 else CORES["amarelo"]
        texto = self.fonte_contagem.render(str(max(1, numero)), True, cor)
        self.tela.blit(texto, texto.get_rect(center=(LARGURA // 2, 230)))

    def desenhar_chiado(self):
        """Interferência de rádio após levar dano (scanlines + vinheta)."""
        superficie = pygame.Surface((LARGURA, ALTURA), pygame.SRCALPHA)
        superficie.fill((255, 0, 0, 8))
        for i in range(0, ALTURA, 4):
            if random.random() < 0.5:
                alpha = random.randint(30, 90)
                pygame.draw.line(superficie, (255, 255, 255, alpha), (0, i), (LARGURA, i))
        self.tela.blit(superficie, (0, 0))

    def desenhar_pausa(self):
        escurecer = pygame.Surface((LARGURA, ALTURA), pygame.SRCALPHA)
        escurecer.fill((0, 0, 0, 130))
        self.tela.blit(escurecer, (0, 0))
        titulo = self.fonte_grande.render("PAUSA", True, CORES["amarelo"])
        self.tela.blit(titulo, titulo.get_rect(center=(LARGURA // 2, 210)))
        dica = self.fonte_media.render(
            "P: continuar   ·   ESC: voltar ao menu", True, CORES["texto_claro"])
        self.tela.blit(dica, dica.get_rect(center=(LARGURA // 2, 280)))

    def desenhar_hud(self):
        self.tela.blit(self.hud_superficie, (0, 0))

        # Vida (corações)
        for i in range(VIDA_MAX):
            desenhar_coracao(self.tela, 28 + i * 34, 22,
                             preenchido=i < self.nave.vida)

        # Pontuação (sinal recuperado)
        pontos = self.fonte_pequena.render(
            f"Sinal: {self.pontos}", True, CORES["texto_claro"])
        self.tela.blit(pontos, pontos.get_rect(midleft=(155, 22)))

        # Onda atual
        if self.onda_atual:
            texto = self.fonte_pequena.render(
                f"Onda {self.onda_atual} de {len(ONDAS)}", True, CORES["texto_claro"])
            self.tela.blit(texto, texto.get_rect(center=(LARGURA // 2, 22)))

        # Inimigos restantes
        texto = self.fonte_pequena.render(
            f"Inimigos restantes: {len(self.drones)}", True, CORES["texto_claro"])
        self.tela.blit(texto, texto.get_rect(midright=(LARGURA - 20, 22)))

        # Objetivo
        objetivo = self.fonte_pequena.render(
            "Proteja a antena de Serenópolis", True, CORES["texto_claro"])
        self.tela.blit(objetivo, objetivo.get_rect(center=(LARGURA // 2, ALTURA - 16)))

    def desenhar_banner(self):
        if self.onda_fase == "mensagem":
            titulo = f"Onda {self.onda_atual} de {len(ONDAS)}"
            fala = "Nivaldo: " + MENSAGENS[self.onda_atual - 1]
        elif self.onda_fase == "pausa":
            titulo = f"Onda {self.onda_atual} eliminada!"
            fala = "Preparando a próxima leva..."
        else:
            return

        largura = 560
        altura = 72
        ret = pygame.Rect((LARGURA - largura) // 2, 78, largura, altura)
        superficie = pygame.Surface(ret.size, pygame.SRCALPHA)
        superficie.fill((12, 16, 44, 215))
        self.tela.blit(superficie, ret.topleft)
        pygame.draw.rect(self.tela, CORES["banner_borda"], ret, 2, border_radius=10)

        texto_titulo = self.fonte_media.render(titulo, True, CORES["amarelo"])
        texto_fala = self.fonte_pequena.render(fala, True, CORES["texto_claro"])
        self.tela.blit(texto_titulo, texto_titulo.get_rect(center=(LARGURA // 2, 98)))
        self.tela.blit(texto_fala, texto_fala.get_rect(center=(LARGURA // 2, 126)))

    def desenhar_fim(self):
        vitoria = self.estado == "vitoria"

        escurecer = pygame.Surface((LARGURA, ALTURA), pygame.SRCALPHA)
        escurecer.fill((0, 0, 0, 150))
        self.tela.blit(escurecer, (0, 0))

        titulo_cor = CORES["verde"] if vitoria else CORES["vermelho"]
        titulo = self.fonte_grande.render("VITÓRIA!" if vitoria else "DERROTA",
                                          True, titulo_cor)
        self.tela.blit(titulo, titulo.get_rect(center=(LARGURA // 2, 140)))

        if vitoria:
            linhas = [
                "Os alienígenas descobriram que a mensagem era só chiado.",
                "A antena de Serenópolis está salva.",
                "",
                f"Sinal recuperado: {self.pontos} pontos.",
            ]
        else:
            linhas = [
                "Os alienígenas levaram a antena.",
                "Agora a cidade só recebe sinal de outro planeta.",
            ]
        for i, linha in enumerate(linhas):
            if not linha:
                continue
            texto = self.fonte_media.render(linha, True, CORES["texto_claro"])
            self.tela.blit(texto, texto.get_rect(center=(LARGURA // 2, 205 + i * 34)))

        for botao in self.botoes_fim:
            botao.desenhar(self.tela, self.fonte_botao)


# ---------------------------------------------------------------------------
# Ponto de entrada
# ---------------------------------------------------------------------------
def _registrar(msg):
    """Log seguro: o exe em modo janela não possui console."""
    try:
        print(msg)
    except Exception:
        pass


def executar_selftest():
    """Modo de teste: roda a lógica sem abrir janela real (uso em desenvolvimento)."""
    os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
    os.environ.setdefault("SDL_AUDIODRIVER", "dummy")
    random.seed(12345)
    jogo = Jogo()

    # Exercita a tela de abertura por alguns frames
    jogo.estado = "splash"
    for _ in range(6):
        jogo.atualizar()
        jogo.desenhar()

    jogo.iniciar_partida()
    teclas = {
        pygame.K_LEFT: False, pygame.K_RIGHT: False,
        pygame.K_a: False, pygame.K_d: False,
        pygame.K_UP: False, pygame.K_DOWN: False,
        pygame.K_w: False, pygame.K_s: True,
        pygame.K_SPACE: False,
    }
    jogo.teclas = teclas
    frames = 0
    ondas_vistas = 0
    while frames < 6000:
        frames += 1

        # Artilheiro defensivo: mira horizontalmente no drone mais próximo da
        # antena e atira sempre (o desvio fica por conta do jogador humano)
        teclas[pygame.K_a] = teclas[pygame.K_d] = False
        centro_nave = jogo.nave.x + jogo.nave.largura / 2
        if jogo.drones:
            alvo = max(jogo.drones, key=lambda d: d.y)
            # Mira no centro da oscilação do drone para melhorar a precisão
            if alvo.x_base > centro_nave + 15:
                teclas[pygame.K_d] = True
            elif alvo.x_base < centro_nave - 15:
                teclas[pygame.K_a] = True
        teclas[pygame.K_SPACE] = True

        # Testa também a pausa do jogador por alguns frames
        if frames == 200:
            jogo.pausado = True
        elif frames == 210:
            jogo.pausado = False

        jogo.atualizar()
        jogo.desenhar()
        if jogo.onda_atual != ondas_vistas:
            ondas_vistas = jogo.onda_atual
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
    jogo = Jogo()
    jogo.executar()


if __name__ == "__main__":
    main()