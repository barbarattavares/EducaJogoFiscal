"""Componentes de interface reutilizáveis: fontes, texto, botões, modais e ícones."""
import math

import pygame

from config import C, LARGURA, ALTURA

_fontes = {}


def fonte(tam, negrito=False):
    chave = (tam, negrito)
    f = _fontes.get(chave)
    if f is None:
        for nome in ("segoeui", "calibri", "arial", "dejavusans", "liberationsans"):
            regular = pygame.font.match_font(nome)
            if regular:
                caminho = pygame.font.match_font(nome, bold=negrito) or regular
                f = pygame.font.Font(caminho, tam)
                if negrito and caminho == regular:
                    f.set_bold(True)
                break
        if f is None:
            f = pygame.font.Font(None, int(tam * 1.35))
            f.set_bold(negrito)
        _fontes[chave] = f
    return f


def clarear(cor, n=25):
    return tuple(max(0, min(255, c + n)) for c in cor[:3])


def quebrar_texto(texto, f, largura):
    linhas = []
    for paragrafo in texto.split("\n"):
        atual = ""
        for palavra in paragrafo.split(" "):
            teste = palavra if not atual else atual + " " + palavra
            if f.size(teste)[0] <= largura:
                atual = teste
            else:
                if atual:
                    linhas.append(atual)
                atual = palavra
        linhas.append(atual)
    return linhas


def altura_texto(texto, f, largura, entre=3):
    return len(quebrar_texto(texto, f, largura)) * (f.get_height() + entre)


def desenhar_texto(surf, texto, f, cor, x, y, largura=None, centro=False, entre=3):
    """Desenha texto (com quebra automática se largura for dada). Retorna o y final."""
    linhas = quebrar_texto(texto, f, largura) if largura else texto.split("\n")
    for linha in linhas:
        if linha:
            img = f.render(linha, True, cor)
            r = img.get_rect(midtop=(x, y)) if centro else img.get_rect(topleft=(x, y))
            surf.blit(img, r)
        y += f.get_height() + entre
    return y


def painel(surf, rect, cor=None, raio=14, sombra=True, borda=None):
    rect = pygame.Rect(rect)
    if sombra:
        pygame.draw.rect(surf, C["sombra"], rect.move(0, 4), border_radius=raio)
    pygame.draw.rect(surf, cor or C["card"], rect, border_radius=raio)
    if borda:
        pygame.draw.rect(surf, borda, rect, 2, border_radius=raio)


def chip(surf, texto, x, y, cor, cor_texto=None, tam=15):
    f = fonte(tam, True)
    img = f.render(texto, True, cor_texto or C["branco"])
    r = pygame.Rect(x, y, img.get_width() + 20, img.get_height() + 6)
    pygame.draw.rect(surf, cor, r, border_radius=r.h // 2)
    surf.blit(img, img.get_rect(center=r.center))
    return r


def barra(surf, rect, fracao, cor, fundo=None):
    rect = pygame.Rect(rect)
    pygame.draw.rect(surf, fundo or C["trilho"], rect, border_radius=rect.h // 2)
    w = int(rect.w * max(0.0, min(1.0, fracao)))
    if w > 0:
        pygame.draw.rect(surf, cor, (rect.x, rect.y, max(w, rect.h), rect.h), border_radius=rect.h // 2)


def cor_indicador(v):
    if v >= 65:
        return C["verde"]
    if v >= 40:
        return C["amarelo"]
    return C["vermelho"]


def cor_delta(d):
    return C["verde"] if d > 0 else (C["vermelho"] if d < 0 else C["suave"])


def desenhar_check(surf, centro, r, cor):
    x, y = centro
    pygame.draw.circle(surf, cor, centro, r)
    pts = [(x - r * 0.45, y), (x - r * 0.1, y + r * 0.4), (x + r * 0.5, y - r * 0.35)]
    pygame.draw.lines(surf, C["branco"], False, pts, max(2, r // 4))


def desenhar_icone(surf, chave, centro, r):
    """Ícones desenhados com primitivas (dispensa imagens/emoji externos)."""
    x, y = centro
    esp = max(2, r // 7)
    if chave == "satisfacao":
        pygame.draw.circle(surf, (242, 201, 76), centro, r)
        pygame.draw.circle(surf, (150, 110, 20), centro, r, 2)
        pygame.draw.circle(surf, (60, 40, 10), (x - r // 3, y - r // 4), esp)
        pygame.draw.circle(surf, (60, 40, 10), (x + r // 3, y - r // 4), esp)
        pygame.draw.arc(surf, (60, 40, 10), pygame.Rect(x - r * 0.5, y - r * 0.25, r, r * 0.75),
                        math.pi * 1.1, math.pi * 1.9, esp)
    elif chave == "saude":
        pygame.draw.circle(surf, C["branco"], centro, r)
        pygame.draw.circle(surf, C["vermelho"], centro, r, 2)
        a, b = int(r * 1.1), int(r * 0.36)
        pygame.draw.rect(surf, C["vermelho"], (x - a // 2, y - b // 2, a, b))
        pygame.draw.rect(surf, C["vermelho"], (x - b // 2, y - a // 2, b, a))
    elif chave == "educacao":
        pygame.draw.circle(surf, (52, 90, 140), centro, r)
        w, h = int(r * 0.55), int(r * 0.8)
        pygame.draw.rect(surf, C["branco"], (x - w - 1, y - h // 2, w, h), border_radius=2)
        pygame.draw.rect(surf, C["branco"], (x + 1, y - h // 2, w, h), border_radius=2)
        for i in range(1, 3):
            yy = y - h // 2 + i * h // 3
            pygame.draw.line(surf, (52, 90, 140), (x - w + 3, yy), (x - 4, yy), 1)
            pygame.draw.line(surf, (52, 90, 140), (x + 4, yy), (x + w - 3, yy), 1)
    elif chave == "seguranca":
        pts = [(x, y - r), (x + r * 0.85, y - r * 0.6), (x + r * 0.7, y + r * 0.35),
               (x, y + r), (x - r * 0.7, y + r * 0.35), (x - r * 0.85, y - r * 0.6)]
        pygame.draw.polygon(surf, (110, 80, 160), pts)
        pygame.draw.polygon(surf, (70, 50, 110), pts, 2)
        estrela = []
        for i in range(10):
            ang = -math.pi / 2 + i * math.pi / 5
            rr = r * 0.42 if i % 2 == 0 else r * 0.18
            estrela.append((x + rr * math.cos(ang), y - r * 0.05 + rr * math.sin(ang)))
        pygame.draw.polygon(surf, (242, 201, 76), estrela)
    elif chave == "infraestrutura":
        pygame.draw.circle(surf, (120, 160, 110), centro, r)
        pts = [(x - r * 0.25, y - r * 0.85), (x + r * 0.25, y - r * 0.85),
               (x + r * 0.75, y + r * 0.7), (x - r * 0.75, y + r * 0.7)]
        pygame.draw.polygon(surf, (70, 70, 70), pts)
        for i in range(3):
            y0 = y - r * 0.7 + i * r * 0.5
            pygame.draw.line(surf, (242, 201, 76), (x, y0), (x, y0 + r * 0.25), max(2, r // 9))
    elif chave == "lazer":
        pygame.draw.circle(surf, (190, 225, 190), centro, r)
        pygame.draw.rect(surf, (120, 80, 40), (x - r * 0.12, y, r * 0.24, r * 0.7))
        pygame.draw.circle(surf, (39, 135, 82), (x, int(y - r * 0.15)), int(r * 0.55))
    else:
        pygame.draw.circle(surf, C["azul2"], centro, r)


class Botao:
    def __init__(self, rect, texto, cor=None, cor_texto=None, tam=22, habilitado=True,
                 alinhar="centro", negrito=True):
        self.rect = pygame.Rect(rect)
        self.texto = texto
        self.cor = cor or C["azul"]
        self.cor_texto = cor_texto or C["branco"]
        self.tam = tam
        self.habilitado = habilitado
        self.alinhar = alinhar
        self.negrito = negrito
        self.chave = None

    def hover(self):
        return self.habilitado and self.rect.collidepoint(pygame.mouse.get_pos())

    def clicado(self, e):
        return (self.habilitado and e.type == pygame.MOUSEBUTTONDOWN and e.button == 1
                and self.rect.collidepoint(e.pos))

    def desenhar(self, surf):
        cor = self.cor if self.habilitado else C["desab"]
        r = self.rect.copy()
        if self.hover():
            cor = clarear(cor, 22)
            r.move_ip(0, -1)
        pygame.draw.rect(surf, clarear(cor, -45), r.move(0, 4), border_radius=10)
        pygame.draw.rect(surf, cor, r, border_radius=10)
        f = fonte(self.tam, self.negrito)
        linhas = quebrar_texto(self.texto, f, r.w - 32)
        y = r.centery - len(linhas) * f.get_height() // 2
        for linha in linhas:
            img = f.render(linha, True, self.cor_texto)
            if self.alinhar == "centro":
                surf.blit(img, img.get_rect(midtop=(r.centerx, y)))
            else:
                surf.blit(img, (r.x + 18, y))
            y += f.get_height()


class Modal:
    """Janela sobreposta com título, seções de texto e botões."""

    def __init__(self, titulo, secoes, botoes=(("Entendi", "ok"),), largura=780, cor_titulo=None):
        self.titulo = titulo
        self.secoes = secoes
        self.cor_titulo = cor_titulo or C["azul"]
        self.f_t, self.f_s, self.f_c = fonte(28, True), fonte(19, True), fonte(18)
        self.larg_txt = largura - 60
        h = 28 + altura_texto(titulo, self.f_t, self.larg_txt) + 14
        for sub, txt in secoes:
            if sub:
                h += self.f_s.get_height() + 2
            h += altura_texto(txt, self.f_c, self.larg_txt) + 12
        h += 76
        self.rect = pygame.Rect(0, 0, largura, min(h, ALTURA - 30))
        self.rect.center = (LARGURA // 2, ALTURA // 2)
        self.botoes = []
        bx = self.rect.right - 30
        for texto, chave in reversed(botoes):
            w = max(150, fonte(20, True).size(texto)[0] + 44)
            b = Botao((bx - w, self.rect.bottom - 64, w, 46), texto, tam=20)
            b.chave = chave
            self.botoes.insert(0, b)
            bx -= w + 12
        if len(self.botoes) > 1:
            self.botoes[0].cor = C["verde"]
        self.veu = pygame.Surface((LARGURA, ALTURA), pygame.SRCALPHA)
        self.veu.fill((10, 20, 35, 160))

    def evento(self, e):
        if e.type == pygame.KEYDOWN and e.key in (pygame.K_ESCAPE, pygame.K_RETURN, pygame.K_SPACE):
            return self.botoes[0].chave
        for b in self.botoes:
            if b.clicado(e):
                return b.chave
        return None

    def desenhar(self, surf):
        surf.blit(self.veu, (0, 0))
        painel(surf, self.rect, raio=18)
        pygame.draw.rect(surf, self.cor_titulo, (self.rect.x, self.rect.y, self.rect.w, 10),
                         border_top_left_radius=18, border_top_right_radius=18)
        x = self.rect.x + 30
        y = desenhar_texto(surf, self.titulo, self.f_t, self.cor_titulo, x, self.rect.y + 26, self.larg_txt) + 8
        limite = self.rect.bottom - 76
        for sub, txt in self.secoes:
            if y > limite:
                break
            if sub:
                y = desenhar_texto(surf, sub, self.f_s, C["azul2"], x, y) - 1
            y = desenhar_texto(surf, txt, self.f_c, C["texto"], x, y, self.larg_txt) + 9
        for b in self.botoes:
            b.desenhar(surf)
