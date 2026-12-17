import pygame
import random
import math
import array

# 1. Inicialização do Pygame e Áudio
pygame.mixer.pre_init(44100, -16, 1, 512)
pygame.init()

LARGURA = 900
ALTURA = 650
tela = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption("BAT HUNTER // Y2K GOTH PIXEL EDITION")
relogio = pygame.time.Clock()
pygame.mouse.set_visible(False)

# 2. Sintetizador de Áudio
def gerar_som(freq_inicial, freq_final, duracao, volume=0.22, ruido=False):
    sample_rate = 44100
    n_samples = int(sample_rate * duracao)
    buf = array.array('h', [0] * n_samples)
    for i in range(n_samples):
        t = float(i) / sample_rate
        progresso = i / n_samples
        freq = freq_inicial + (freq_final - freq_inicial) * progresso
        envelope = (1.0 - progresso) ** 1.5
        val = random.uniform(-1, 1) if ruido else math.sin(2.0 * math.pi * freq * t)
        buf[i] = int(val * envelope * 32767 * volume)
    return pygame.mixer.Sound(buffer=buf)

SOM_TIRO = gerar_som(650, 140, 0.11, 0.22, ruido=True)
SOM_ACERTO = gerar_som(380, 920, 0.14, 0.22)
SOM_OURO = gerar_som(580, 1450, 0.25, 0.28)
SOM_EXPLOSAO = gerar_som(180, 35, 0.45, 0.38, ruido=True)
SOM_RECARGA = gerar_som(450, 780, 0.10, 0.18)
SOM_VAZIO = gerar_som(150, 140, 0.06, 0.18)
SOM_CLIQUE = gerar_som(500, 750, 0.07, 0.16)

# 3. Paleta de Cores (Y2K / Goth-Chic)
COR_CEU_TOPO = (32, 12, 26)
COR_CEU_BASE = (64, 24, 46)
COR_GRADE = (84, 32, 58)
COR_LUA = (255, 230, 236)
COR_ROSA_NEON = (255, 105, 165)
COR_VINHO_ESCURO = (20, 8, 16)
COR_OURO = (255, 215, 90)
COR_BRANCO = (255, 245, 248)
COR_VERDE = (100, 245, 170)

fonte_titulo = pygame.font.SysFont("consolas", 54, bold=True)
fonte_sub = pygame.font.SysFont("consolas", 24, bold=True)
fonte_hud = pygame.font.SysFont("consolas", 22, bold=True)
fonte_peq = pygame.font.SysFont("consolas", 18, bold=True)

# 4. Sprites em Matriz de Pixels
CORACAO_MATRIZ = [
    ".KK.KK.",
    "KRRKRRK",
    "KRRRRRK",
    ".KRRRK.",
    "..KRK..",
    "...K..."
]

AVATAR_NORMAL = [
    "....KKKKKKK....",
    "...KHHHHHHHK...",
    "..KHHHHHHHHHK..",
    "..KHSSSSSSSHK..",
    ".KHSSDDDDDSSHK.",
    ".KHSKKSSSKKSHK.",
    ".KHSKWSSSKWSHK.",
    ".WHSDSDSDSDSHW.",
    ".WHSSSDDDSSSHW.",
    "..KHSSLLLSSHK..",
    "..KHHSSSSSHHK..",
    "...KHHKKKHHK...",
    "..KSSKBBBKSSK..",
    ".KSSSKBBBKSSSK.",
    ".KSSSKBBBKSSSK."
]

AVATAR_FELIZ = [
    "....KKKKKKK....",
    "...KHHHHHHHK...",
    "..KHHHHHHHHHK..",
    "..KHSSSSSSSHK..",
    ".KHSSDDDDDSSHK.",
    ".KHSK.SSSK.SHK.",
    ".KHS.KSSS.KSHK.",
    ".WHSDSDSDSDSHW.",
    ".WHSSSWWWSSSHW.",
    "..KHSSLLLSSHK..",
    "..KHHSSSSSHHK..",
    "...KHHKKKHHK...",
    "..KSSKBBBKSSK..",
    ".KSSSKBBBKSSSK.",
    ".KSSSKBBBKSSSK."
]

AVATAR_BRAVA = [
    "....KKKKKKK....",
    "...KHHHHHHHK...",
    "..KHHHHHHHHHK..",
    "..KHSSSSSSSHK..",
    ".KHSKKDDDKKSKK.",
    ".KHSSKSSSKSSHK.",
    ".KHSKWSSSKWSHK.",
    ".WHSDSDSDSDSHW.",
    ".WHSSSDDDSSSHW.",
    "..KHSSKKKSSHK..",
    "..KHHSSSSSHHK..",
    "...KHHKKKHHK...",
    "..KSSKBBBKSSK..",
    ".KSSSKBBBKSSSK.",
    ".KSSSKBBBKSSSK."
]

PERSONAGENS = [
    {
        "nome": "LUNA",
        "desc": "Castanho Dark",
        "paleta": {
            'K': (20, 12, 18), 'H': (48, 25, 22), 'S': (218, 168, 132),
            'D': (184, 134, 102), 'W': (255, 255, 255), 'L': (168, 74, 96),
            'R': (235, 65, 115), 'B': (26, 22, 28)
        }
    },
    {
        "nome": "MIKA",
        "desc": "Loiro Y2K",
        "paleta": {
            'K': (20, 12, 18), 'H': (235, 200, 125), 'S': (238, 198, 170),
            'D': (204, 162, 134), 'W': (255, 255, 255), 'L': (235, 100, 145),
            'R': (255, 115, 175), 'B': (195, 55, 115)
        }
    },
    {
        "nome": "RAVEN",
        "desc": "Roxo Goth",
        "paleta": {
            'K': (18, 10, 22), 'H': (95, 42, 125), 'S': (198, 152, 128),
            'D': (162, 118, 96), 'W': (255, 255, 255), 'L': (120, 35, 75),
            'R': (190, 75, 255), 'B': (38, 20, 52)
        }
    }
]

DIFICULDADES = {
    "FACIL":   {"nome": "FÁCIL",   "vidas": 6, "vel": 0.78, "chance_bomba": 0.09, "balas": 8, "cor": COR_VERDE},
    "MEDIO":   {"nome": "MÉDIO",   "vidas": 5, "vel": 1.00, "chance_bomba": 0.15, "balas": 6, "cor": COR_OURO},
    "DIFICIL": {"nome": "DIFÍCIL", "vidas": 3, "vel": 1.38, "chance_bomba": 0.24, "balas": 5, "cor": COR_ROSA_NEON},
}

CORES_MIRA = [
    ("BRANCA", COR_BRANCO),
    ("ROSA", COR_ROSA_NEON),
    ("OURO", COR_OURO),
]

def desenhar_matriz(sup, matriz, x, y, escala, paleta):
    for lin_idx, linha in enumerate(matriz):
        for col_idx, char in enumerate(linha):
            if char in paleta:
                pygame.draw.rect(
                    sup,
                    paleta[char],
                    (x + col_idx * escala, y + lin_idx * escala, escala, escala)
                )

def desenhar_sparkle(sup, x, y, tam, cor):
    pygame.draw.line(sup, cor, (x - tam, y), (x + tam, y), 2)
    pygame.draw.line(sup, cor, (x, y - tam), (x, y + tam), 2)

# 5. Componentes de Interface (Botões)
class Botao:
    def __init__(self, x, y, w, h, texto, cor_borda=COR_ROSA_NEON, cor_texto=COR_BRANCO):
        self.rect = pygame.Rect(x, y, w, h)
        self.texto = texto
        self.cor_borda = cor_borda
        self.cor_texto = cor_texto

    def desenhar(self, sup, mx, my, selecionado=False):
        hover = self.rect.collidepoint(mx, my)
        cor_fundo = (78, 28, 56) if (hover or selecionado) else (36, 14, 30)
        cor_b = COR_OURO if selecionado else (COR_BRANCO if hover else self.cor_borda)

        pygame.draw.rect(sup, cor_fundo, self.rect, border_radius=8)
        pygame.draw.rect(sup, cor_b, self.rect, 3, border_radius=8)
        render = fonte_sub.render(self.texto, True, COR_OURO if selecionado else self.cor_texto)
        sup.blit(render, (self.rect.centerx - render.get_width() // 2, self.rect.centery - render.get_height() // 2))

    def clicado(self, mx, my):
        return self.rect.collidepoint(mx, my)

# 6. Classes de Jogo
class Particula:
    def __init__(self, x, y, cor):
        self.x, self.y = x, y
        ang = random.uniform(0, math.pi * 2)
        vel = random.uniform(2, 7)
        self.vx, self.vy = math.cos(ang) * vel, math.sin(ang) * vel
        self.vida = random.randint(20, 38)
        self.vida_max = self.vida
        self.cor = cor
        self.tam = random.randint(4, 8)

    def atualizar(self):
        self.x += self.vx
        self.y += self.vy
        self.vy += 0.18
        self.vida -= 1

    def desenhar(self, sup, ox, oy):
        if self.vida > 0:
            t = max(2, int(self.tam * (self.vida / self.vida_max)))
            pygame.draw.rect(sup, self.cor, (int(self.x + ox), int(self.y + oy), t, t))


class TextoFlutuante:
    def __init__(self, x, y, texto, cor):
        self.x, self.y, self.texto, self.cor = x, y, texto, cor
        self.vida = 45

    def atualizar(self):
        self.y -= 1.2
        self.vida -= 1

    def desenhar(self, sup, ox, oy):
        if self.vida > 0:
            sombra = fonte_peq.render(self.texto, True, COR_VINHO_ESCURO)
            render = fonte_peq.render(self.texto, True, self.cor)
            px = int(self.x - render.get_width() // 2 + ox)
            py = int(self.y + oy)
            sup.blit(sombra, (px + 2, py + 2))
            sup.blit(render, (px, py))


class Alvo:
    def __init__(self, onda, dif_key):
        dif = DIFICULDADES[dif_key]
        sorteio = random.random()
        if sorteio < dif["chance_bomba"]:
            self.tipo, self.hp, self.pontos, self.raio = "bomba", 1, 0, 24
        elif sorteio < dif["chance_bomba"] + 0.16:
            self.tipo, self.hp, self.pontos, self.raio = "ouro", 1, 50, 22
        elif sorteio < dif["chance_bomba"] + 0.36 and onda >= 2:
            self.tipo, self.hp, self.pontos, self.raio = "blindado", 2, 30, 32
        else:
            self.tipo, self.hp, self.pontos, self.raio = "normal", 1, 10, 28

        lado = random.choice(["esq", "dir"])
        self.y = random.randint(90, ALTURA - 140)
        vel = (random.uniform(3.0, 5.2) + onda * 0.4) * dif["vel"]
        if self.tipo == "ouro":
            vel *= 1.35

        self.x = -50 if lado == "esq" else LARGURA + 50
        self.vx = vel if lado == "esq" else -vel
        self.fase = random.uniform(0, math.pi * 2)
        self.amp = random.uniform(1.5, 3.2)
        self.flash = 0

    def atualizar(self):
        self.x += self.vx
        self.fase += 0.08
        self.y = max(75, min(ALTURA - 110, self.y + math.sin(self.fase) * self.amp))
        if self.flash > 0:
            self.flash -= 1

    def desenhar(self, sup, frame, ox, oy):
        x, y = int(self.x + ox), int(self.y + oy)
        asa_aberta = (frame // 8) % 2 == 0
        desloc = -18 if asa_aberta else 14

        if self.tipo == "bomba":
            pygame.draw.circle(sup, COR_VINHO_ESCURO, (x, y), 20)
            pygame.draw.circle(sup, COR_ROSA_NEON, (x, y), 20, 3)
            pygame.draw.line(sup, COR_BRANCO, (x + 10, y - 15), (x + 20, y - 26), 3)
            desenhar_sparkle(sup, x + 20, y - 26, 7, COR_OURO if asa_aberta else COR_ROSA_NEON)
            return

        if self.flash > 0:
            cc, ca = COR_BRANCO, COR_ROSA_NEON
        elif self.tipo == "ouro":
            cc, ca = COR_OURO, (230, 165, 45)
        elif self.tipo == "blindado":
            cc, ca = (145, 115, 165), (105, 80, 125)
        else:
            cc, ca = (38, 22, 36), (26, 14, 24)

        asa_e = [(x - 10, y), (x - 52, y + desloc), (x - 24, y + 16)]
        asa_d = [(x + 10, y), (x + 52, y + desloc), (x + 24, y + 16)]
        pygame.draw.polygon(sup, ca, asa_e)
        pygame.draw.polygon(sup, ca, asa_d)
        pygame.draw.polygon(sup, COR_VINHO_ESCURO, asa_e, 2)
        pygame.draw.polygon(sup, COR_VINHO_ESCURO, asa_d, 2)

        pygame.draw.circle(sup, cc, (x, y), 18)
        pygame.draw.circle(sup, COR_VINHO_ESCURO, (x, y), 18, 2)
        pygame.draw.polygon(sup, cc, [(x - 14, y - 10), (x - 8, y - 28), (x - 2, y - 14)])
        pygame.draw.polygon(sup, cc, [(x + 14, y - 10), (x + 8, y - 28), (x + 2, y - 14)])

        cor_olho = (120, 245, 255) if self.tipo == "blindado" else COR_ROSA_NEON
        pygame.draw.rect(sup, cor_olho, (x - 8, y - 5, 5, 5))
        pygame.draw.rect(sup, cor_olho, (x + 4, y - 5, 5, 5))

# 7. Cenário e Mira
sparkles = [
    (random.randint(30, LARGURA - 30), random.randint(60, ALTURA - 120), random.randint(4, 8), random.randint(0, 60))
    for _ in range(28)
]

def desenhar_cenario(sup, frame, ox=0, oy=0):
    sup.fill(COR_CEU_TOPO)
    pygame.draw.rect(sup, COR_CEU_BASE, (0, ALTURA // 2, LARGURA, ALTURA // 2))
    for gx in range(0, LARGURA, 45):
        pygame.draw.line(sup, COR_GRADE, (gx, 0), (gx, ALTURA), 1)
    for gy in range(0, ALTURA, 45):
        pygame.draw.line(sup, COR_GRADE, (0, gy), (LARGURA, gy), 1)

    lx, ly = int(750 + ox * 0.4), int(115 + oy * 0.4)
    pygame.draw.circle(sup, (95, 38, 68), (lx, ly), 64)
    pygame.draw.circle(sup, COR_LUA, (lx, ly), 48)

    for sx, sy, stam, fase in sparkles:
        pulso = int(math.sin((frame + fase) * 0.08) * 3)
        desenhar_sparkle(sup, int(sx + ox * 0.2), int(sy + oy * 0.2), max(2, stam + pulso), COR_ROSA_NEON)

def desenhar_mira(sup, mx, my, cor, alerta=False):
    c = (255, 70, 90) if alerta else cor
    pygame.draw.circle(sup, COR_VINHO_ESCURO, (mx, my), 20, 4)
    pygame.draw.circle(sup, c, (mx, my), 20, 2)
    pygame.draw.rect(sup, COR_ROSA_NEON, (mx - 3, my - 3, 6, 6))
    pygame.draw.line(sup, c, (mx - 28, my), (mx - 10, my), 2)
    pygame.draw.line(sup, c, (mx + 10, my), (mx + 28, my), 2)
    pygame.draw.line(sup, c, (mx, my - 28), (mx, my - 10), 2)
    pygame.draw.line(sup, c, (mx, my + 10), (mx, my + 28), 2)

# 8. Configurações e Estado Global
config = {
    "som": True,
    "shake": True,
    "cor_mira_idx": 0,
    "dificuldade": "MEDIO",
    "personagem_idx": 0,
}

def tocar(som):
    if config["som"]:
        som.play()

def criar_partida():
    dif = DIFICULDADES[config["dificuldade"]]
    return {
        "pontos": 0,
        "vidas": dif["vidas"],
        "onda": 1,
        "abates_onda": 0,
        "meta_onda": 10,
        "combo": 0,
        "balas": dif["balas"],
        "max_balas": dif["balas"],
        "recarregando": False,
        "tempo_recarga": 0,
        "alvos": [Alvo(1, config["dificuldade"]) for _ in range(5)],
        "particulas": [],
        "textos": [],
        "rastro_tiro": None,
        "shake": 0,
        "expressao": "normal",
        "tempo_expressao": 0,
        "game_over": False
    }

tela_atual = "MENU"  # MENU, PERSONAGENS, CONFIG, JOGO
estado = criar_partida()
frame = 0

# Botões do Menu Principal
btn_jogar = Botao(310, 260, 280, 56, "JOGAR")
btn_pers = Botao(310, 330, 280, 56, "PERSONAGENS")
btn_cfg = Botao(310, 400, 280, 56, "CONFIGURAÇÕES")
btn_sair = Botao(310, 470, 280, 56, "SAIR")

# Botões de Dificuldade no Menu
btn_facil = Botao(235, 190, 130, 44, "FÁCIL", COR_VERDE)
btn_medio = Botao(385, 190, 130, 44, "MÉDIO", COR_OURO)
btn_dificil = Botao(535, 190, 130, 44, "DIFÍCIL", COR_ROSA_NEON)

# Botões de Configurações / Voltar
btn_voltar = Botao(330, 520, 240, 52, "VOLTAR AO MENU")
btn_som = Botao(280, 210, 340, 54, "SOM: LIGADO")
btn_shake = Botao(280, 285, 340, 54, "TREMOR DE TELA: LIGADO")
btn_mira = Botao(280, 360, 340, 54, "COR DA MIRA: BRANCA")

# 9. Loop Principal
rodando = True
while rodando:
    frame += 1
    mx, my = pygame.mouse.get_pos()

    ox, oy = 0, 0
    if tela_atual == "JOGO" and estado["shake"] > 0:
        if config["shake"]:
            ox = random.randint(-estado["shake"], estado["shake"])
            oy = random.randint(-estado["shake"], estado["shake"])
        estado["shake"] -= 1

    desenhar_cenario(tela, frame, ox, oy)

    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            rodando = False

        if evento.type == pygame.KEYDOWN:
            if evento.key == pygame.K_ESCAPE:
                tela_atual = "MENU"
                tocar(SOM_CLIQUE)
            if evento.key == pygame.K_r and tela_atual == "JOGO" and not estado["game_over"]:
                if estado["balas"] < estado["max_balas"] and not estado["recarregando"]:
                    estado["recarregando"] = True
                    estado["tempo_recarga"] = 32
                    tocar(SOM_RECARGA)

        if evento.type == pygame.MOUSEBUTTONDOWN:
            # --- MENU PRINCIPAL ---
            if tela_atual == "MENU" and evento.button == 1:
                if btn_facil.clicado(mx, my):
                    config["dificuldade"] = "FACIL"
                    tocar(SOM_CLIQUE)
                elif btn_medio.clicado(mx, my):
                    config["dificuldade"] = "MEDIO"
                    tocar(SOM_CLIQUE)
                elif btn_dificil.clicado(mx, my):
                    config["dificuldade"] = "DIFICIL"
                    tocar(SOM_CLIQUE)
                elif btn_jogar.clicado(mx, my):
                    estado = criar_partida()
                    tela_atual = "JOGO"
                    tocar(SOM_CLIQUE)
                elif btn_pers.clicado(mx, my):
                    tela_atual = "PERSONAGENS"
                    tocar(SOM_CLIQUE)
                elif btn_cfg.clicado(mx, my):
                    tela_atual = "CONFIG"
                    tocar(SOM_CLIQUE)
                elif btn_sair.clicado(mx, my):
                    rodando = False

            # --- SELEÇÃO DE PERSONAGEM ---
            elif tela_atual == "PERSONAGENS" and evento.button == 1:
                for idx in range(len(PERSONAGENS)):
                    card = pygame.Rect(145 + idx * 215, 190, 180, 260)
                    if card.collidepoint(mx, my):
                        config["personagem_idx"] = idx
                        tocar(SOM_OURO)
                if btn_voltar.clicado(mx, my):
                    tela_atual = "MENU"
                    tocar(SOM_CLIQUE)

            # --- CONFIGURAÇÕES ---
            elif tela_atual == "CONFIG" and evento.button == 1:
                if btn_som.clicado(mx, my):
                    config["som"] = not config["som"]
                    btn_som.texto = f"SOM: {'LIGADO' if config['som'] else 'DESLIGADO'}"
                    tocar(SOM_CLIQUE)
                elif btn_shake.clicado(mx, my):
                    config["shake"] = not config["shake"]
                    btn_shake.texto = f"TREMOR DE TELA: {'LIGADO' if config['shake'] else 'DESLIGADO'}"
                    tocar(SOM_CLIQUE)
                elif btn_mira.clicado(mx, my):
                    config["cor_mira_idx"] = (config["cor_mira_idx"] + 1) % len(CORES_MIRA)
                    btn_mira.texto = f"COR DA MIRA: {CORES_MIRA[config['cor_mira_idx']][0]}"
                    tocar(SOM_CLIQUE)
                elif btn_voltar.clicado(mx, my):
                    tela_atual = "MENU"
                    tocar(SOM_CLIQUE)

            # --- JOGO ---
            elif tela_atual == "JOGO":
                if estado["game_over"] and evento.button == 1:
                    if btn_voltar.clicado(mx, my):
                        tela_atual = "MENU"
                    else:
                        estado = criar_partida()
                    tocar(SOM_CLIQUE)

                elif not estado["game_over"]:
                    if evento.button == 3 and estado["balas"] < estado["max_balas"] and not estado["recarregando"]:
                        estado["recarregando"] = True
                        estado["tempo_recarga"] = 32
                        tocar(SOM_RECARGA)

                    elif evento.button == 1:
                        if estado["recarregando"] or estado["balas"] <= 0:
                            tocar(SOM_VAZIO)
                            estado["textos"].append(TextoFlutuante(mx, my - 20, "RECARREGAR [R]", COR_ROSA_NEON))
                        else:
                            estado["balas"] -= 1
                            estado["shake"] = 3
                            estado["rastro_tiro"] = [(115, ALTURA - 80), (mx, my), 6]
                            tocar(SOM_TIRO)

                            acertou = False
                            for alvo in reversed(estado["alvos"]):
                                if math.hypot(mx - alvo.x, my - alvo.y) <= alvo.raio + 10:
                                    acertou = True
                                    if alvo.tipo == "bomba":
                                        tocar(SOM_EXPLOSAO)
                                        estado["vidas"] -= 1
                                        estado["combo"] = 0
                                        estado["shake"] = 16
                                        estado["expressao"] = "brava"
                                        estado["tempo_expressao"] = 50
                                        for _ in range(28):
                                            estado["particulas"].append(Particula(alvo.x, alvo.y, COR_ROSA_NEON))
                                        estado["textos"].append(TextoFlutuante(alvo.x, alvo.y, "-1 CORAÇÃO!", (255, 80, 110)))
                                        estado["alvos"].remove(alvo)
                                        if estado["vidas"] <= 0:
                                            estado["game_over"] = True
                                    else:
                                        alvo.hp -= 1
                                        alvo.flash = 6
                                        if alvo.hp <= 0:
                                            estado["combo"] += 1
                                            estado["expressao"] = "feliz"
                                            estado["tempo_expressao"] = 40
                                            ganho = alvo.pontos * max(1, estado["combo"] // 3)
                                            estado["pontos"] += ganho
                                            estado["abates_onda"] += 1
                                            cor_p = COR_OURO if alvo.tipo == "ouro" else COR_ROSA_NEON
                                            tocar(SOM_OURO if alvo.tipo == "ouro" else SOM_ACERTO)
                                            for _ in range(18):
                                                estado["particulas"].append(Particula(alvo.x, alvo.y, cor_p))
                                            txt = f"+{ganho}" + (f" x{estado['combo']//3}" if estado["combo"] >= 6 else "")
                                            estado["textos"].append(TextoFlutuante(alvo.x, alvo.y, txt, cor_p))
                                            estado["alvos"].remove(alvo)
                                        else:
                                            tocar(SOM_ACERTO)
                                            estado["textos"].append(TextoFlutuante(alvo.x, alvo.y, "ARMADURA!", (140, 240, 255)))
                                    break

                            if not acertou:
                                estado["combo"] = 0
                                estado["expressao"] = "brava"
                                estado["tempo_expressao"] = 25
                            if estado["balas"] == 0:
                                estado["recarregando"] = True
                                estado["tempo_recarga"] = 40

    # --- DESENHO DAS TELAS ---
    cor_mira_atual = CORES_MIRA[config["cor_mira_idx"]][1]
    paleta_atual = PERSONAGENS[config["personagem_idx"]]["paleta"]

    if tela_atual == "MENU":
        t = fonte_titulo.render("BAT HUNTER", True, COR_ROSA_NEON)
        s = fonte_peq.render("Y2K GOTH PIXEL EDITION  •  Escolha a dificuldade e jogue", True, COR_LUA)
        tela.blit(t, (LARGURA // 2 - t.get_width() // 2, 75))
        tela.blit(s, (LARGURA // 2 - s.get_width() // 2, 138))

        btn_facil.desenhar(tela, mx, my, config["dificuldade"] == "FACIL")
        btn_medio.desenhar(tela, mx, my, config["dificuldade"] == "MEDIO")
        btn_dificil.desenhar(tela, mx, my, config["dificuldade"] == "DIFICIL")

        btn_jogar.desenhar(tela, mx, my)
        btn_pers.desenhar(tela, mx, my)
        btn_cfg.desenhar(tela, mx, my)
        btn_sair.desenhar(tela, mx, my)

        # Mini preview da personagem escolhida no canto inferior direito
        desenhar_matriz(tela, AVATAR_NORMAL, LARGURA - 135, ALTURA - 130, 6, paleta_atual)
        nome_p = fonte_peq.render(PERSONAGENS[config["personagem_idx"]]["nome"], True, COR_OURO)
        tela.blit(nome_p, (LARGURA - 90 - nome_p.get_width() // 2, ALTURA - 32))

        desenhar_mira(tela, mx, my, cor_mira_atual)

    elif tela_atual == "PERSONAGENS":
        t = fonte_titulo.render("PERSONAGENS", True, COR_ROSA_NEON)
        tela.blit(t, (LARGURA // 2 - t.get_width() // 2, 70))

        for idx, pers in enumerate(PERSONAGENS):
            card = pygame.Rect(145 + idx * 215, 190, 180, 260)
            selecionado = (idx == config["personagem_idx"])
            cor_borda = COR_OURO if selecionado else (COR_BRANCO if card.collidepoint(mx, my) else COR_ROSA_NEON)
            pygame.draw.rect(tela, (46, 18, 36), card, border_radius=12)
            pygame.draw.rect(tela, cor_borda, card, 4 if selecionado else 2, border_radius=12)

            desenhar_matriz(tela, AVATAR_FELIZ if selecionado else AVATAR_NORMAL, card.x + 30, card.y + 35, 8, pers["paleta"])
            n = fonte_sub.render(pers["nome"], True, COR_OURO if selecionado else COR_BRANCO)
            d = fonte_peq.render(pers["desc"], True, COR_LUA)
            tela.blit(n, (card.centerx - n.get_width() // 2, card.y + 180))
            tela.blit(d, (card.centerx - d.get_width() // 2, card.y + 215))

        btn_voltar.desenhar(tela, mx, my)
        desenhar_mira(tela, mx, my, cor_mira_atual)

    elif tela_atual == "CONFIG":
        t = fonte_titulo.render("CONFIGURAÇÕES", True, COR_ROSA_NEON)
        tela.blit(t, (LARGURA // 2 - t.get_width() // 2, 95))

        btn_som.desenhar(tela, mx, my)
        btn_shake.desenhar(tela, mx, my)
        btn_mira.desenhar(tela, mx, my)

        dica = fonte_peq.render("Dica: durante o jogo, aperte ESC para voltar ao menu ou R para recarregar.", True, COR_LUA)
        tela.blit(dica, (LARGURA // 2 - dica.get_width() // 2, 450))

        btn_voltar.desenhar(tela, mx, my)
        desenhar_mira(tela, mx, my, cor_mira_atual)

    elif tela_atual == "JOGO":
        if not estado["game_over"]:
            if estado["tempo_expressao"] > 0:
                estado["tempo_expressao"] -= 1
            else:
                estado["expressao"] = "normal"

            if estado["recarregando"]:
                estado["tempo_recarga"] -= 1
                if estado["tempo_recarga"] <= 0:
                    estado["balas"] = estado["max_balas"]
                    estado["recarregando"] = False
                    tocar(SOM_RECARGA)

            if estado["abates_onda"] >= estado["meta_onda"]:
                estado["onda"] += 1
                estado["abates_onda"] = 0
                estado["meta_onda"] += 5
                tocar(SOM_OURO)
                estado["textos"].append(TextoFlutuante(LARGURA // 2, ALTURA // 2, f"★ ONDA {estado['onda']} ★", COR_OURO))

            qtd = min(10, 4 + estado["onda"])
            while len(estado["alvos"]) < qtd:
                estado["alvos"].append(Alvo(estado["onda"], config["dificuldade"]))

            for alvo in estado["alvos"][:]:
                alvo.atualizar()
                if alvo.x < -90 or alvo.x > LARGURA + 90:
                    estado["alvos"].remove(alvo)
                else:
                    alvo.desenhar(tela, frame, ox, oy)

        if estado["rastro_tiro"]:
            ini, fim, vr = estado["rastro_tiro"]
            pygame.draw.line(tela, COR_ROSA_NEON, ini, fim, vr)
            pygame.draw.line(tela, COR_BRANCO, ini, fim, max(1, vr // 2))
            estado["rastro_tiro"][2] -= 1
            if estado["rastro_tiro"][2] <= 0:
                estado["rastro_tiro"] = None

        for p in estado["particulas"][:]:
            p.atualizar()
            p.desenhar(tela, ox, oy)
            if p.vida <= 0:
                estado["particulas"].remove(p)

        for tx in estado["textos"][:]:
            tx.atualizar()
            tx.desenhar(tela, ox, oy)
            if tx.vida <= 0:
                estado["textos"].remove(tx)

        # HUD
        for v in range(estado["vidas"]):
            desenhar_matriz(tela, CORACAO_MATRIZ, 22 + v * 34, 18, 4, paleta_atual)

        dif_nome = DIFICULDADES[config["dificuldade"]]["nome"]
        txt_onda = fonte_hud.render(f"{dif_nome} • ONDA {estado['onda']} [{estado['abates_onda']}/{estado['meta_onda']}]", True, COR_OURO)
        txt_pts = fonte_hud.render(f"PTS: {estado['pontos']}", True, COR_BRANCO)
        tela.blit(txt_onda, (LARGURA // 2 - txt_onda.get_width() // 2, 18))
        tela.blit(txt_pts, (LARGURA - txt_pts.get_width() - 25, 18))

        # Retrato da personagem escolhida
        pygame.draw.rect(tela, COR_VINHO_ESCURO, (18, ALTURA - 125, 108, 108), border_radius=8)
        pygame.draw.rect(tela, COR_ROSA_NEON, (18, ALTURA - 125, 108, 108), 3, border_radius=8)
        sprite = AVATAR_NORMAL
        if estado["expressao"] == "feliz":
            sprite = AVATAR_FELIZ
        elif estado["expressao"] == "brava":
            sprite = AVATAR_BRAVA
        desenhar_matriz(tela, sprite, 27, ALTURA - 116, 6, paleta_atual)

        # Munição
        for i in range(estado["max_balas"]):
            cor_b = COR_ROSA_NEON if i < estado["balas"] else (75, 35, 58)
            pygame.draw.rect(tela, cor_b, (142 + i * 22, ALTURA - 52, 14, 28), border_radius=3)
            pygame.draw.rect(tela, COR_VINHO_ESCURO, (142 + i * 22, ALTURA - 52, 14, 28), 2, border_radius=3)

        if estado["recarregando"]:
            txt_rec = fonte_hud.render("RECARREGANDO...", True, COR_OURO)
            tela.blit(txt_rec, (142, ALTURA - 85))

        if estado["game_over"]:
            overlay = pygame.Surface((LARGURA, ALTURA), pygame.SRCALPHA)
            overlay.fill((18, 6, 14, 195))
            tela.blit(overlay, (0, 0))
            t1 = fonte_titulo.render("GAME OVER", True, COR_ROSA_NEON)
            t2 = fonte_sub.render(f"Pontuação: {estado['pontos']}  |  Onda: {estado['onda']}", True, COR_BRANCO)
            t3 = fonte_peq.render("Clique fora do botão para reiniciar", True, COR_OURO)
            tela.blit(t1, (LARGURA // 2 - t1.get_width() // 2, 220))
            tela.blit(t2, (LARGURA // 2 - t2.get_width() // 2, 295))
            tela.blit(t3, (LARGURA // 2 - t3.get_width() // 2, 345))
            btn_voltar.desenhar(tela, mx, my)

        desenhar_mira(tela, mx, my, cor_mira_atual, estado["balas"] == 0 or estado["recarregando"])

    pygame.display.flip()
    relogio.tick(60)

pygame.quit()