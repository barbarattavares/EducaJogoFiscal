"""Telas (cenas) do jogo. Cada cena trata eventos, atualiza e desenha a si mesma.

Fluxo:  Menu -> [Arrecadação -> Evento -> Orçamento -> Consequências] x5 -> Relatório
"""
import random

import pygame

from config import LARGURA, ALTURA, C, NOME_CIDADE, TOTAL_MESES, LARGURA_LATERAL, EQUIPE
from dados import (TRIBUTOS, ORDEM_TRIBUTOS, AREAS, ORDEM_AREAS, INDICADORES,
                   ORDEM_INDICADORES, CATEGORIAS)
from modelo import dinheiro, pct
from ui import (fonte, desenhar_texto, altura_texto, quebrar_texto, Botao, Modal, painel,
                desenhar_icone, barra, cor_indicador, cor_delta, desenhar_check, chip)

X0 = 20
LARG_CONT = LARGURA - LARGURA_LATERAL - 40      # largura da área de conteúdo
TOPO = 70
ETAPAS = ["Arrecadação", "Evento", "Orçamento", "Consequências"]


def modal_ajuda():
    return Modal("Como jogar", [
        ("Objetivo", f"Governar a {NOME_CIDADE} por {TOTAL_MESES} meses, mantendo os serviços "
                     "funcionando e fazendo boas escolhas de cidadania fiscal."),
        ("Cada mês tem 4 etapas", "1. Arrecadação: veja quanto entrou de cada tributo (clique nos "
                                  "cards para aprender sobre eles).\n2. Evento: uma situação do dia a "
                                  "dia pede sua decisão.\n3. Orçamento: distribua o dinheiro entre as "
                                  "áreas.\n4. Consequências: veja o que mudou na cidade."),
        ("Dica", "Nos eventos você decide como cidadão(ã): sua escolha representa o comportamento de "
                 "muitos moradores e afeta a arrecadação dos meses seguintes."),
        ("Atalhos", "ESC: pausa   |   F11: tela cheia   |   M: liga/desliga o som"),
    ])


# ======================================================================= BASE
class Cena:
    def __init__(self, jogo):
        self.jogo = jogo
        self.modal = None

    def som(self, nome):
        self.jogo.sons.tocar(nome)

    def evento(self, e):
        if self.modal:
            r = self.modal.evento(e)
            if r is not None:
                self.som("clique")
                self.modal = None
                self.ao_fechar_modal(r)
            return
        self.evento_cena(e)

    def evento_cena(self, e):
        pass

    def ao_fechar_modal(self, resposta):
        pass

    def atualizar(self, dt):
        pass

    def desenhar(self, tela):
        self.desenhar_cena(tela)
        if self.modal:
            self.modal.desenhar(tela)

    def desenhar_cena(self, tela):
        pass


class CenaJogo(Cena):
    """Base das telas da partida: barra superior + painel lateral de indicadores."""
    etapa = 0

    def __init__(self, jogo):
        super().__init__(jogo)
        self.cidade = jogo.cidade
        self.btn_ajuda = Botao((LARGURA - 64, 15, 44, 40), "?", cor=C["azul2"], tam=22)

    def evento(self, e):
        if not self.modal:
            if e.type == pygame.KEYDOWN and e.key == pygame.K_ESCAPE:
                self.modal = Modal("Jogo pausado", [(None, "O que deseja fazer?")],
                                   botoes=(("Continuar", "ok"), ("Menu principal", "menu")), largura=560)
                return
            if self.btn_ajuda.clicado(e):
                self.som("clique")
                self.modal = modal_ajuda()
                return
        super().evento(e)

    def ao_fechar_modal(self, resposta):
        if resposta == "menu":
            self.jogo.trocar(MenuCena(self.jogo))

    def desenhar(self, tela):
        tela.fill(C["fundo"])
        self.desenhar_topo(tela)
        self.desenhar_lateral(tela)
        self.desenhar_cena(tela)
        if self.modal:
            self.modal.desenhar(tela)

    def titulo(self, tela, texto, sub=None):
        desenhar_texto(tela, texto, fonte(30, True), C["azul"], X0, TOPO + 12)
        if sub:
            desenhar_texto(tela, sub, fonte(18), C["suave"], X0, TOPO + 54, LARG_CONT)

    def desenhar_topo(self, tela):
        pygame.draw.rect(tela, C["azul"], (0, 0, LARGURA, TOPO))
        desenhar_texto(tela, NOME_CIDADE, fonte(24, True), C["branco"], 22, 8)
        desenhar_texto(tela, f"Mês {self.cidade.mes} de {TOTAL_MESES}", fonte(17), C["amarelo"], 22, 40)
        x = 300
        f = fonte(16, True)
        for i, nome in enumerate(ETAPAS):
            r = pygame.Rect(x, 18, 160, 34)
            if i == self.etapa:
                pygame.draw.rect(tela, C["amarelo"], r, border_radius=17)
                cor_t = C["azul"]
            elif i < self.etapa:
                pygame.draw.rect(tela, C["azul2"], r, border_radius=17)
                cor_t = C["branco"]
            else:
                pygame.draw.rect(tela, C["azul2"], r, 2, border_radius=17)
                cor_t = (170, 190, 215)
            img = f.render(f"{i + 1}. {nome}", True, cor_t)
            tela.blit(img, img.get_rect(center=r.center))
            x += 172
        self.btn_ajuda.desenhar(tela)

    def desenhar_lateral(self, tela):
        x = LARGURA - LARGURA_LATERAL
        pygame.draw.rect(tela, C["lateral"], (x, TOPO, LARGURA_LATERAL, ALTURA - TOPO))
        desenhar_texto(tela, "Indicadores da cidade", fonte(19, True), C["azul"], x + 20, TOPO + 14)
        y = TOPO + 50
        for k in ORDEM_INDICADORES:
            v = self.jogo.ind_exibido.get(k, self.cidade.ind[k])
            desenhar_icone(tela, k, (x + 36, y + 22), 18)
            desenhar_texto(tela, INDICADORES[k], fonte(17, True), C["texto"], x + 64, y + 2)
            img = fonte(17, True).render(str(int(round(v))), True, cor_indicador(v))
            tela.blit(img, img.get_rect(topright=(x + LARGURA_LATERAL - 20, y + 2)))
            barra(tela, (x + 64, y + 30, LARGURA_LATERAL - 84, 10), v / 100, cor_indicador(v))
            y += 62
        y += 6
        pygame.draw.line(tela, C["sombra"], (x + 20, y), (LARGURA - 20, y), 1)
        y += 12
        desenhar_texto(tela, "Reserva em caixa", fonte(16), C["suave"], x + 20, y)
        desenhar_texto(tela, dinheiro(self.cidade.reserva), fonte(22, True), C["azul"], x + 20, y + 20)
        y += 62
        desenhar_texto(tela, "Cidadania Fiscal", fonte(16), C["suave"], x + 20, y)
        desenhar_texto(tela, f"{self.cidade.pontos} de {self.cidade.pontos_max} pontos possíveis",
                       fonte(19, True), C["verde"], x + 20, y + 20)
        y += 62
        desenhar_texto(tela, "Mandato", fonte(16), C["suave"], x + 20, y)
        for i in range(TOTAL_MESES):
            cx = x + 32 + i * 34
            cor = C["verde"] if i + 1 < self.cidade.mes else (C["amarelo"] if i + 1 == self.cidade.mes
                                                            else C["trilho"])
            pygame.draw.circle(tela, cor, (cx, y + 36), 11)
            img = fonte(13, True).render(str(i + 1), True, C["azul"])
            tela.blit(img, img.get_rect(center=(cx, y + 36)))


# ======================================================================= MENU
_fundo_cidade = None


def fundo_cidade():
    """Gera uma vez um horizonte de cidade procedural para o menu."""
    global _fundo_cidade
    if _fundo_cidade is None:
        s = pygame.Surface((LARGURA, ALTURA))
        for y in range(ALTURA):
            t = y / ALTURA
            pygame.draw.line(s, (int(190 + 50 * t), int(215 + 25 * t), int(240 - 5 * t)), (0, y), (LARGURA, y))
        rng = random.Random(7)
        x = -10
        while x < LARGURA:
            w, h = rng.randint(55, 120), rng.randint(110, 280)
            cor = rng.choice([(52, 90, 140), (31, 58, 95), (70, 110, 160), (85, 115, 150)])
            r = pygame.Rect(x, ALTURA - 40 - h, w, h)
            pygame.draw.rect(s, cor, r)
            for wy in range(r.y + 12, r.bottom - 14, 24):
                for wx in range(r.x + 9, r.right - 14, 18):
                    if rng.random() < 0.6:
                        jan = (242, 201, 76) if rng.random() < 0.45 else (200, 215, 235)
                        pygame.draw.rect(s, jan, (wx, wy, 8, 12))
            x += w + rng.randint(0, 8)
        pygame.draw.rect(s, (60, 60, 64), (0, ALTURA - 40, LARGURA, 40))
        for xx in range(0, LARGURA, 60):
            pygame.draw.rect(s, (242, 201, 76), (xx, ALTURA - 22, 30, 4))
        _fundo_cidade = s
    return _fundo_cidade


class MenuCena(Cena):
    def __init__(self, jogo):
        super().__init__(jogo)
        cx = LARGURA // 2 - 160
        self.botoes = [
            Botao((cx, 300, 320, 56), "Jogar", cor=C["verde"], tam=24),
            Botao((cx, 368, 320, 52), "Como jogar"),
            Botao((cx, 432, 320, 52), "Sobre o projeto"),
            Botao((cx, 496, 320, 52), "Sair", cor=C["vermelho"]),
        ]
        self.painel = pygame.Surface((560, 470), pygame.SRCALPHA)
        pygame.draw.rect(self.painel, (255, 255, 255, 215), self.painel.get_rect(), border_radius=24)

    def evento_cena(self, e):
        for i, b in enumerate(self.botoes):
            if b.clicado(e):
                self.som("clique")
                if i == 0:
                    self.jogo.novo_jogo()
                elif i == 1:
                    self.jogo.trocar(TextoCena(self.jogo, "Como jogar", texto_como_jogar()))
                elif i == 2:
                    self.jogo.trocar(TextoCena(self.jogo, "Sobre o projeto", texto_sobre()))
                else:
                    self.jogo.rodando = False

    def desenhar_cena(self, tela):
        tela.blit(fundo_cidade(), (0, 0))
        tela.blit(self.painel, (LARGURA // 2 - 280, 70))
        desenhar_texto(tela, "EducaJogo Fiscal", fonte(54, True), C["azul"], LARGURA // 2, 92, centro=True)
        desenhar_texto(tela, "Prefeito(a) por 5 meses", fonte(26, True), C["verde"], LARGURA // 2, 170,
                       centro=True)
        desenhar_texto(tela, f"Arrecade tributos, tome decisões e cuide da {NOME_CIDADE}.", fonte(18),
                       C["suave"], LARGURA // 2, 214, centro=True)
        desenhar_texto(tela, "Quanto vale uma nota fiscal? Descubra governando.", fonte(18), C["suave"],
                       LARGURA // 2, 240, centro=True)
        for b in self.botoes:
            b.desenhar(tela)
        desenhar_texto(tela, "Projeto de Extensão EducaJogo Fiscal  -  Protótipo acadêmico (NP2 2026.2)",
                       fonte(15), C["branco"], LARGURA // 2, ALTURA - 32, centro=True)


def texto_como_jogar():
    return [
        ("Objetivo", f"Você é o(a) prefeito(a) da {NOME_CIDADE} por {TOTAL_MESES} meses. Mantenha os "
                     "serviços funcionando, respeite a lei e faça boas escolhas de cidadania fiscal. "
                     "No fim, você recebe uma nota de Cidadania Fiscal."),
        ("1. Arrecadação", "Veja quanto entrou de IPTU, ISS, ICMS (repasse) e IPVA. Clique em cada card "
                           "para saber: o que é, quem paga e para onde vai."),
        ("2. Evento", "Uma situação do dia a dia pede sua decisão: nota fiscal, sonegação, "
                      "transparência ou emergências. Algumas escolhas mudam a arrecadação do mês seguinte."),
        ("3. Orçamento", "Distribua o dinheiro entre Saúde, Educação, Segurança, Infraestrutura e Lazer. "
                         "Arraste as barras ou use + e -. A linha preta indica o necessário; a linha "
                         "vermelha, o mínimo exigido por lei (Saúde 15% e Educação 25% da receita). O que "
                         "sobrar vira reserva para emergências."),
        ("4. Consequências", "Os indicadores sobem ou descem e mensagens explicam o porquê. Se a "
                             "satisfação chegar a 15 ou menos, o mandato termina antes."),
        ("Nota final", "50% escolhas de cidadania nos eventos, 30% qualidade dos serviços (média dos "
                       "indicadores) e 20% responsabilidade fiscal (mínimos legais cumpridos)."),
        ("Controles", "Mouse para tudo.  ESC: pausa  |  F11: tela cheia  |  M: liga/desliga o som"),
    ]


def texto_sobre():
    return [
        ("Proposta", "Protótipo do projeto de extensão EducaJogo Fiscal, voltado a estudantes do Ensino "
                     "Médio. Trabalha a função social dos tributos, o orçamento público, a cidadania "
                     "fiscal e o controle social, e as consequências da sonegação."),
        ("Referências", "Receita Federal - Programa Nacional de Educação Fiscal e materiais de Cidadania "
                        "Fiscal (metodologias ativas: A Ilha, O Bairro, Pago ou Não?). Constituição Federal "
                        "(arts. 156, 158 e 212); LC 141/2012; LC 101/2000 (LRF); LC 131/2009; Lei "
                        "12.527/2011 (LAI); Lei 8.137/1990; EC 132/2023 (Reforma Tributária)."),
        ("Simplificações", "Valores, prazos e efeitos são fictícios e simplificados para fins didáticos. "
                           "Na vida real, o orçamento é anual e a arrecadação depende de muitos fatores."),
        ("Tecnologia", "Python 3 + pygame. Ícones e sons gerados por código, sem assets externos. Roda "
                       "offline em qualquer computador com Python."),
        ("Autoria", ", ".join(EQUIPE)),
        ("Uso de IA", "Código e textos produzidos com apoio de IA generativa e revisados pela autora "
                      "(detalhes no GDD)."),
    ]


class TextoCena(Cena):
    def __init__(self, jogo, titulo, secoes):
        super().__init__(jogo)
        self.titulo, self.secoes = titulo, secoes
        self.btn = Botao((LARGURA // 2 - 110, ALTURA - 78, 220, 52), "Voltar")

    def evento_cena(self, e):
        if self.btn.clicado(e) or (e.type == pygame.KEYDOWN and e.key == pygame.K_ESCAPE):
            self.som("clique")
            self.jogo.trocar(MenuCena(self.jogo))

    def desenhar_cena(self, tela):
        tela.blit(fundo_cidade(), (0, 0))
        r = pygame.Rect(90, 30, LARGURA - 180, ALTURA - 120)
        painel(tela, r, raio=20)
        desenhar_texto(tela, self.titulo, fonte(32, True), C["azul"], r.x + 36, r.y + 20)
        y = r.y + 74
        for sub, txt in self.secoes:
            desenhar_texto(tela, sub, fonte(18, True), C["verde"], r.x + 36, y)
            y = desenhar_texto(tela, txt, fonte(17), C["texto"], r.x + 210, y, r.w - 250) + 8
        self.btn.desenhar(tela)


# ================================================================ ARRECADAÇÃO
class ArrecadacaoCena(CenaJogo):
    etapa = 0

    def __init__(self, jogo):
        super().__init__(jogo)
        self.valores = self.cidade.arrecadar()
        self.t = 0.0
        self.vistos = set()
        self.cards = {}
        for i, t in enumerate(ORDEM_TRIBUTOS):
            self.cards[t] = pygame.Rect(X0 + (i % 2) * 476, TOPO + 92 + (i // 2) * 158, 464, 146)
        self.btn = Botao((X0 + LARG_CONT - 250, ALTURA - 74, 250, 54), "Ir para o evento  »", tam=20,
                         cor=C["verde"])
        self.som("moeda")
        if self.cidade.mes == 1:
            self.modal = Modal(f"Bem-vindo(a) à {NOME_CIDADE}!", [
                (None, f"Você é o(a) novo(a) prefeito(a) e vai governar por {TOTAL_MESES} meses."),
                ("A cada mês", "1. Receba a arrecadação dos tributos.\n2. Resolva um evento do dia a "
                               "dia.\n3. Distribua o orçamento entre as áreas.\n4. Veja as "
                               "consequências nos indicadores."),
                ("Atenção", "Nos eventos, você decide como cidadão(ã): sua escolha representa a de "
                            "muitos moradores. Comprar sem nota ou tolerar sonegação reduz a "
                            "arrecadação dos meses seguintes!"),
                ("Comece por aqui", "Clique nos cards dos tributos para descobrir o que é cada um, "
                                    "quem paga e para onde vai o dinheiro."),
            ], botoes=(("Vamos lá!", "ok"),))

    def evento_cena(self, e):
        if self.btn.clicado(e):
            self.som("clique")
            self.jogo.trocar(EventoCena(self.jogo))
            return
        for t, r in self.cards.items():
            if e.type == pygame.MOUSEBUTTONDOWN and e.button == 1 and r.collidepoint(e.pos):
                self.som("clique")
                self.vistos.add(t)
                info = TRIBUTOS[t]
                self.modal = Modal(f"{t} - {info['nome']}", [
                    ("O que é?", info["o_que"]),
                    ("Quem paga?", info["quem"]),
                    ("Para onde vai?", info["destino"]),
                ], cor_titulo=info["cor"])

    def atualizar(self, dt):
        self.t += dt

    def desenhar_cena(self, tela):
        self.titulo(tela, "Arrecadação do mês",
                    "Veja quanto entrou no caixa e de onde veio. Clique em cada tributo para saber mais.")
        anim = min(1.0, self.t / 1.0)
        mouse = pygame.mouse.get_pos()
        for t, r in self.cards.items():
            info = TRIBUTOS[t]
            painel(tela, r, borda=info["cor"] if r.collidepoint(mouse) and not self.modal else None)
            pygame.draw.rect(tela, info["cor"], (r.x, r.y, 12, r.h), border_top_left_radius=14,
                             border_bottom_left_radius=14)
            pygame.draw.circle(tela, info["cor"], (r.x + 54, r.y + 50), 30)
            img = fonte(18 if len(t) <= 3 else 16, True).render(t, True, C["branco"])
            tela.blit(img, img.get_rect(center=(r.x + 54, r.y + 50)))
            desenhar_texto(tela, info["curto"], fonte(16, True), C["texto"], r.x + 96, r.y + 14, r.w - 140)
            chip(tela, info["esfera"], r.x + 96, r.y + 58, C["azul2"] if "Municipal" in info["esfera"]
                 else C["laranja"], tam=13)
            valor = self.valores[t] * anim
            desenhar_texto(tela, dinheiro(valor), fonte(26, True), C["azul"], r.x + 96, r.y + 86)
            prev = self.cidade.previsto(t)
            fator = self.valores[t] / prev if prev else 1
            if abs(fator - 1) >= 0.005:
                txt = f"{pct(fator)} em relação ao previsto"
                desenhar_texto(tela, txt, fonte(15, True), cor_delta(fator - 1), r.x + 96, r.y + 120)
            else:
                desenhar_texto(tela, "Dentro do previsto", fonte(15), C["suave"], r.x + 96, r.y + 120)
            if t in self.vistos:
                desenhar_check(tela, (r.right - 26, r.y + 24), 12, C["verde"])
            else:
                img = fonte(14, True).render("Saiba mais »", True, info["cor"])
                tela.blit(img, img.get_rect(bottomright=(r.right - 16, r.bottom - 12)))

        caixa = pygame.Rect(X0, TOPO + 412, LARG_CONT, 140)
        painel(tela, caixa, cor=C["azul_claro"], sombra=False)
        desenhar_texto(tela, "Por que a arrecadação mudou?", fonte(18, True), C["azul"], caixa.x + 18,
                       caixa.y + 12)
        y = caixa.y + 42
        if not self.cidade.motivos:
            msg = ("Primeiro mês: a arrecadação veio como previsto." if self.cidade.mes == 1 else
                   "Nenhuma mudança: os moradores pagaram seus tributos normalmente.")
            desenhar_texto(tela, msg, fonte(17), C["texto"], caixa.x + 18, y, caixa.w - 36)
        for t, fator, motivo in self.cidade.motivos[:4]:
            f = fonte(16, True)
            img = f.render(f"{t} {pct(fator)}", True, cor_delta(fator - 1))
            tela.blit(img, (caixa.x + 18, y))
            desenhar_texto(tela, motivo, fonte(16), C["texto"], caixa.x + 110, y, caixa.w - 130)
            y += 24

        total = self.cidade.total_arrecadado
        desenhar_texto(tela, f"Total arrecadado: {dinheiro(total * anim)}", fonte(22, True), C["azul"],
                       X0, ALTURA - 72)
        desenhar_texto(tela, f"+ reserva em caixa: {dinheiro(self.cidade.reserva)}", fonte(16),
                       C["suave"], X0, ALTURA - 40)
        if len(self.vistos) < len(ORDEM_TRIBUTOS) and self.cidade.mes == 1:
            desenhar_texto(tela, f"Tributos explorados: {len(self.vistos)}/4", fonte(16, True),
                           C["laranja"], X0 + 400, ALTURA - 58)
        self.btn.desenhar(tela)


# ===================================================================== EVENTO
class EventoCena(CenaJogo):
    etapa = 1

    def __init__(self, jogo):
        super().__init__(jogo)
        self.ev = self.cidade.evento_atual()
        self.fase = "escolha"
        self.painel_r = pygame.Rect(X0, TOPO + 14, LARG_CONT, ALTURA - TOPO - 30)
        larg = self.painel_r.w - 48
        f = fonte(20, True)
        y = self.painel_r.y + 96 + altura_texto(self.ev["texto"], fonte(21), larg, 5) + 22
        self.opcoes = []
        for op in self.ev["opcoes"]:
            h = max(60, len(quebrar_texto(op["rotulo"], f, larg - 32)) * f.get_height() + 26)
            b = Botao((self.painel_r.x + 24, y, larg, h), op["rotulo"], cor=C["azul2"], tam=20,
                      alinhar="esq")
            self.opcoes.append(b)
            y += h + 14
        self.btn = Botao((self.painel_r.right - 294, self.painel_r.bottom - 72, 270, 54),
                         "Ir para o orçamento  »", cor=C["verde"], tam=20)
        self.escolhida = None
        self.linhas = []

    def evento_cena(self, e):
        if self.fase == "escolha":
            for i, b in enumerate(self.opcoes):
                if b.clicado(e):
                    self.escolhida = self.ev["opcoes"][i]
                    self.linhas = self.cidade.escolher(i)
                    self.fase = "resultado"
                    self.som("bom" if self.escolhida.get("positivo") else "ruim")
        elif self.btn.clicado(e):
            self.som("clique")
            self.jogo.trocar(OrcamentoCena(self.jogo))

    def desenhar_cena(self, tela):
        p = self.painel_r
        painel(tela, p, raio=18)
        nome_cat, cor_cat = CATEGORIAS[self.ev["categoria"]]
        pygame.draw.rect(tela, cor_cat, (p.x, p.y, p.w, 8), border_top_left_radius=18,
                         border_top_right_radius=18)
        chip(tela, nome_cat, p.x + 24, p.y + 22, cor_cat)
        desenhar_texto(tela, self.ev["titulo"], fonte(30, True), C["azul"], p.x + 24, p.y + 50)
        larg = p.w - 48
        if self.fase == "escolha":
            desenhar_texto(tela, self.ev["texto"], fonte(21), C["texto"], p.x + 24, p.y + 96, larg, entre=5)
            for b in self.opcoes:
                b.desenhar(tela)
            return

        y = p.y + 94
        y = desenhar_texto(tela, "Sua escolha: " + self.escolhida["rotulo"], fonte(18, True),
                           C["verde"] if self.escolhida.get("positivo") else C["vermelho"],
                           p.x + 24, y, larg) + 6
        y = desenhar_texto(tela, self.escolhida["resultado"], fonte(19), C["texto"], p.x + 24, y,
                           larg, entre=4) + 10
        for texto, positivo in self.linhas:
            pygame.draw.circle(tela, C["verde"] if positivo else C["vermelho"], (p.x + 34, y + 11), 6)
            y = desenhar_texto(tela, texto, fonte(17, True), C["texto"], p.x + 50, y, larg - 30) + 2
        y += 10
        txt = self.escolhida["conceito"]
        h = altura_texto(txt, fonte(18), larg - 40, 4) + 50
        caixa = pygame.Rect(p.x + 24, y, larg, h)
        painel(tela, caixa, cor=C["conceito"], sombra=False, raio=12)
        desenhar_texto(tela, "Na vida real", fonte(17, True), C["laranja"], caixa.x + 20, caixa.y + 10)
        desenhar_texto(tela, txt, fonte(18), C["texto"], caixa.x + 20, caixa.y + 36, larg - 40, entre=4)
        self.btn.desenhar(tela)


# ================================================================== ORÇAMENTO
class OrcamentoCena(CenaJogo):
    etapa = 2
    PASSO = 10

    def __init__(self, jogo):
        super().__init__(jogo)
        self.disp = self.cidade.disponivel()
        self.aloc = {a: 0 for a in ORDEM_AREAS}
        self.linhas = {}
        self.mais, self.menos = {}, {}
        y = TOPO + 92
        for a in ORDEM_AREAS:
            self.linhas[a] = pygame.Rect(X0, y, LARG_CONT, 66)
            self.menos[a] = Botao((X0 + LARG_CONT - 104, y + 12, 42, 42), "-", tam=26)
            self.mais[a] = Botao((X0 + LARG_CONT - 54, y + 12, 42, 42), "+", tam=26)
            y += 74
        self.btn_ok = Botao((X0 + LARG_CONT - 270, ALTURA - 74, 270, 54), "Confirmar orçamento", tam=20,
                            cor=C["verde"])
        self.btn_zerar = Botao((X0, ALTURA - 70, 120, 46), "Zerar", cor=C["suave"], tam=18)
        self.btn_repetir = Botao((X0 + 132, ALTURA - 70, 250, 46), "Repetir mês anterior",
                                 cor=C["azul2"], tam=18, habilitado=self.cidade.ultima_alocacao is not None)
        self.arrastando = None
        self.segurando = None
        self.t_seg = 0.0

    # geometria do trilho (slider) de cada área
    def trilho(self, area):
        r = self.linhas[area]
        return pygame.Rect(r.x + 300, r.y + 34, 370, 14)

    @property
    def alocado(self):
        return sum(self.aloc.values())

    def definir(self, area, valor):
        maximo = self.disp - (self.alocado - self.aloc[area])
        valor = int(round(valor / self.PASSO) * self.PASSO)
        self.aloc[area] = max(0, min(int(maximo), valor))

    def valor_do_mouse(self, area, mx):
        t = self.trilho(area)
        return (mx - t.x) / t.w * self.disp

    def evento_cena(self, e):
        if e.type == pygame.MOUSEBUTTONDOWN and e.button == 1:
            for a in ORDEM_AREAS:
                if self.trilho(a).inflate(16, 22).collidepoint(e.pos):
                    self.arrastando = a
                    self.definir(a, self.valor_do_mouse(a, e.pos[0]))
                    return
                if self.mais[a].clicado(e) or self.menos[a].clicado(e):
                    sinal = 1 if self.mais[a].clicado(e) else -1
                    self.definir(a, self.aloc[a] + sinal * self.PASSO)
                    self.segurando, self.t_seg = (a, sinal), 0.0
                    self.som("clique")
                    return
            if self.btn_zerar.clicado(e):
                self.som("clique")
                self.aloc = {a: 0 for a in ORDEM_AREAS}
            elif self.btn_repetir.clicado(e):
                self.som("clique")
                self.aloc = {a: 0 for a in ORDEM_AREAS}
                for a in ORDEM_AREAS:
                    self.definir(a, self.cidade.ultima_alocacao[a])
            elif self.btn_ok.clicado(e):
                if self.alocado == 0:
                    self.modal = Modal("Orçamento vazio", [(None, "Você não destinou dinheiro a nenhuma "
                                       "área. Todos os serviços vão parar! Deseja confirmar mesmo assim?")],
                                       botoes=(("Voltar e ajustar", "ok"), ("Confirmar", "confirmar")),
                                       largura=620)
                else:
                    self.confirmar()
        elif e.type == pygame.MOUSEMOTION and self.arrastando:
            self.definir(self.arrastando, self.valor_do_mouse(self.arrastando, e.pos[0]))
        elif e.type == pygame.MOUSEBUTTONUP and e.button == 1:
            self.arrastando = None
            self.segurando = None

    def ao_fechar_modal(self, resposta):
        if resposta == "confirmar":
            self.confirmar()
        else:
            super().ao_fechar_modal(resposta)

    def confirmar(self):
        self.som("clique")
        resultado = self.cidade.aplicar_orcamento(dict(self.aloc))
        self.jogo.trocar(ConsequenciasCena(self.jogo, resultado))

    def atualizar(self, dt):
        if self.segurando and pygame.mouse.get_pressed()[0]:
            self.t_seg += dt
            if self.t_seg > 0.35:
                self.t_seg -= 0.04
                a, sinal = self.segurando
                self.definir(a, self.aloc[a] + sinal * self.PASSO)

    def desenhar_cena(self, tela):
        cid = self.cidade
        self.titulo(tela, "Orçamento do mês")
        partes = f"Arrecadação {dinheiro(cid.total_arrecadado)}  +  Reserva {dinheiro(cid.reserva)}"
        if cid.receita_extra:
            partes += f"  +  Recuperado {dinheiro(cid.receita_extra)}"
        if cid.custo_mes:
            partes += f"  -  Emergências {dinheiro(cid.custo_mes)}"
        desenhar_texto(tela, partes, fonte(17), C["suave"], X0, TOPO + 54)
        img = fonte(22, True).render(f"Disponível: {dinheiro(self.disp)}", True, C["azul"])
        tela.blit(img, img.get_rect(topright=(X0 + LARG_CONT, TOPO + 18)))

        receita = cid.total_arrecadado
        for a in ORDEM_AREAS:
            r = self.linhas[a]
            info = AREAS[a]
            painel(tela, r, raio=12)
            icone = "lazer" if a == "lazer" else info["indicador"]
            desenhar_icone(tela, icone, (r.x + 34, r.centery), 20)
            desenhar_texto(tela, info["nome"], fonte(19, True), C["texto"], r.x + 66, r.y + 8)
            nec = cid.necessidade(a)
            desenhar_texto(tela, f"Necessário: {dinheiro(nec)}", fonte(14), C["suave"], r.x + 66, r.y + 31)
            minimo = cid.minimo_legal(a)
            if minimo:
                cor_m = C["vermelho"] if self.aloc[a] < minimo - 0.5 else C["verde"]
                desenhar_texto(tela, f"Mínimo legal {int(info['minimo'] * 100)}%: {dinheiro(minimo)}",
                               fonte(14, True), cor_m, r.x + 66, r.y + 46)

            t = self.trilho(a)
            razao = self.aloc[a] / nec if nec else 1
            cor = C["vermelho"] if razao < 0.5 else (C["amarelo"] if razao < 0.95 else C["verde"])
            frac = self.aloc[a] / self.disp if self.disp else 0
            barra(tela, t, frac, cor)
            pygame.draw.circle(tela, C["branco"], (int(t.x + t.w * frac), t.centery), 11)
            pygame.draw.circle(tela, C["azul"], (int(t.x + t.w * frac), t.centery), 11, 3)
            if self.disp:
                xn = t.x + t.w * min(1, nec / self.disp)
                pygame.draw.line(tela, C["texto"], (xn, t.y - 8), (xn, t.bottom + 6), 2)
                if minimo:
                    xm = t.x + t.w * min(1, minimo / self.disp)
                    pygame.draw.line(tela, C["vermelho"], (xm, t.y - 8), (xm, t.bottom + 6), 2)
            desenhar_texto(tela, dinheiro(self.aloc[a]), fonte(19, True), C["azul"], t.x, r.y + 6)
            pc = self.aloc[a] / receita * 100 if receita else 0
            img = fonte(14).render(f"{pc:.0f}% da receita de impostos", True, C["suave"])
            tela.blit(img, img.get_rect(topright=(t.right, r.y + 10)))
            self.menos[a].desenhar(tela)
            self.mais[a].desenhar(tela)

        y = TOPO + 92 + 74 * 5 + 4
        sobra = self.disp - self.alocado
        barra(tela, (X0, y, LARG_CONT, 14), self.alocado / self.disp if self.disp else 0, C["azul2"])
        y += 22
        desenhar_texto(tela, f"Distribuído: {dinheiro(self.alocado)}", fonte(17, True), C["texto"], X0, y)
        img = fonte(17, True).render(f"Não distribuído (vai para a reserva): {dinheiro(sobra)}", True,
                                     C["verde"] if sobra >= 0 else C["vermelho"])
        tela.blit(img, img.get_rect(topright=(X0 + LARG_CONT, y)))
        y += 26
        legenda = "Linha preta = necessário para manter o serviço  |  Linha vermelha = mínimo exigido por lei"
        desenhar_texto(tela, legenda, fonte(14), C["suave"], X0, y)

        self.btn_zerar.desenhar(tela)
        self.btn_repetir.desenhar(tela)
        self.btn_ok.desenhar(tela)


# ============================================================= CONSEQUÊNCIAS
class ConsequenciasCena(CenaJogo):
    etapa = 3

    def __init__(self, jogo, resultado):
        super().__init__(jogo)
        self.res = resultado
        texto = "Ver relatório final  »" if self.cidade.terminou else "Próximo mês  »"
        self.btn = Botao((X0 + LARG_CONT - 260, ALTURA - 74, 260, 54), texto, cor=C["verde"], tam=20)
        sat = resultado["deltas"]["satisfacao"]
        self.som("bom" if sat >= 0 else "ruim")
        if self.cidade.derrota:
            self.modal = Modal("Mandato encerrado!", [
                (None, "A satisfação da população chegou a um nível crítico. Com serviços parando, "
                       "a cidade perdeu a confiança na gestão e o mandato terminou antes do previsto."),
                ("Reflita", "Serviços públicos dependem de arrecadação e de boas escolhas no orçamento. "
                            "Veja no relatório o que poderia ter sido diferente."),
            ], botoes=(("Ver relatório", "ok"),), cor_titulo=C["vermelho"])

    def evento_cena(self, e):
        if self.btn.clicado(e):
            self.som("clique")
            if self.cidade.terminou:
                self.jogo.trocar(RelatorioCena(self.jogo))
            else:
                self.cidade.avancar_mes()
                self.jogo.trocar(ArrecadacaoCena(self.jogo))

    def desenhar_cena(self, tela):
        self.titulo(tela, f"Consequências do mês {self.cidade.mes}")
        p = pygame.Rect(X0, TOPO + 56, LARG_CONT, 250)
        painel(tela, p)
        desenhar_texto(tela, "O que aconteceu na cidade", fonte(18, True), C["azul"], p.x + 18, p.y + 10)
        y = p.y + 40
        for area, faixa, msg in self.res["linhas"]:
            icone = "lazer" if area == "lazer" else AREAS[area]["indicador"]
            desenhar_icone(tela, icone, (p.x + 34, y + 14), 15)
            cor = {"grave": C["vermelho"], "corte": C["laranja"], "adequado": C["texto"],
                   "investimento": C["verde"]}[faixa]
            yy = desenhar_texto(tela, msg, fonte(17, faixa != "adequado"), cor, p.x + 60, y + 2, p.w - 80)
            y = max(y + 41, yy + 6)

        q = pygame.Rect(X0, p.bottom + 12, 360, ALTURA - 90 - p.bottom - 12)
        painel(tela, q)
        desenhar_texto(tela, "Indicadores", fonte(18, True), C["azul"], q.x + 18, q.y + 10)
        y = q.y + 42
        for k in ORDEM_INDICADORES:
            a, d = self.res["antes"][k], self.res["depois"][k]
            desenhar_icone(tela, k, (q.x + 30, y + 11), 12)
            desenhar_texto(tela, INDICADORES[k], fonte(16), C["texto"], q.x + 50, y)
            desenhar_texto(tela, f"{a} > {d}", fonte(16), C["suave"], q.x + 200, y)
            delta = d - a
            img = fonte(16, True).render(f"{delta:+d}" if delta else "=", True, cor_delta(delta))
            tela.blit(img, img.get_rect(topright=(q.right - 18, y)))
            y += 28

        s = pygame.Rect(q.right + 14, q.y, LARG_CONT - q.w - 14, q.h)
        painel(tela, s)
        desenhar_texto(tela, "Contas e efeitos futuros", fonte(18, True), C["azul"], s.x + 18, s.y + 10)
        y = s.y + 40
        for texto, positivo in self.res["avisos"] + self.res["futuros"]:
            if y > s.bottom - 24:
                break
            pygame.draw.circle(tela, C["verde"] if positivo else C["vermelho"], (s.x + 24, y + 10), 5)
            y = desenhar_texto(tela, texto, fonte(15), C["texto"], s.x + 38, y, s.w - 54) + 6
        self.btn.desenhar(tela)


# ================================================================= RELATÓRIO
class RelatorioCena(Cena):
    def __init__(self, jogo):
        super().__init__(jogo)
        self.cidade = jogo.cidade
        self.nota = self.cidade.nota_final()
        self.classe = self.cidade.classificacao(self.nota)
        self.btn_novo = Botao((30, ALTURA - 74, 200, 52), "Jogar novamente", cor=C["verde"], tam=19)
        self.btn_menu = Botao((244, ALTURA - 74, 170, 52), "Menu", tam=19)
        self.lista = pygame.Rect(450, 96, LARGURA - 480, ALTURA - 120)
        self.conteudo = self._montar_lista()
        self.rolagem = 0
        self.som("bom" if self.nota >= 6 else "ruim")

    def _montar_lista(self):
        larg = self.lista.w - 30
        f_t, f_c = fonte(17, True), fonte(16)
        itens = self.cidade.licoes()
        blocos = []
        for it in itens:
            titulo = (f"Mês {it['mes']} - " if it["mes"] else "") + it["titulo"]
            h = 14 + f_t.get_height() + 6 + altura_texto("Sua decisão: " + it["decisao"], f_c, larg - 40) \
                + altura_texto("Na vida real: " + it["conceito"], f_c, larg - 40) + 16
            blocos.append((titulo, it, h))
        total = sum(b[2] + 10 for b in blocos) + 10
        s = pygame.Surface((self.lista.w, max(total, self.lista.h)))
        s.fill(C["fundo"])
        y = 0
        for titulo, it, h in blocos:
            r = pygame.Rect(0, y, larg, h)
            pygame.draw.rect(s, C["card"], r, border_radius=12)
            cor = C["verde"] if it["positivo"] else C["vermelho"]
            pygame.draw.rect(s, cor, (0, y, 8, h), border_top_left_radius=12, border_bottom_left_radius=12)
            yy = desenhar_texto(s, titulo, f_t, cor, 24, y + 12) + 4
            yy = desenhar_texto(s, "Sua decisão: " + it["decisao"], f_c, C["texto"], 24, yy, larg - 40)
            desenhar_texto(s, "Na vida real: " + it["conceito"], f_c, C["azul2"], 24, yy, larg - 40)
            y += h + 10
        return s

    def evento_cena(self, e):
        if e.type == pygame.MOUSEWHEEL:
            maximo = max(0, self.conteudo.get_height() - self.lista.h)
            self.rolagem = max(0, min(maximo, self.rolagem - e.y * 40))
        elif self.btn_novo.clicado(e):
            self.som("clique")
            self.jogo.novo_jogo()
        elif self.btn_menu.clicado(e):
            self.som("clique")
            self.jogo.trocar(MenuCena(self.jogo))

    def desenhar_cena(self, tela):
        tela.fill(C["fundo"])
        pygame.draw.rect(tela, C["azul"], (0, 0, LARGURA, 70))
        desenhar_texto(tela, f"Relatório Final de Cidadania Fiscal - {NOME_CIDADE}", fonte(26, True),
                       C["branco"], 30, 18)

        p = pygame.Rect(30, 90, 390, ALTURA - 180)
        painel(tela, p, raio=18)
        cor = C["verde"] if self.nota >= 7 else (C["amarelo"] if self.nota >= 5 else C["vermelho"])
        pygame.draw.circle(tela, cor, (p.centerx, p.y + 82), 64)
        pygame.draw.circle(tela, C["branco"], (p.centerx, p.y + 82), 54)
        img = fonte(44, True).render(f"{self.nota:.1f}".replace(".", ","), True, C["azul"])
        tela.blit(img, img.get_rect(center=(p.centerx, p.y + 80)))
        desenhar_texto(tela, "Nota de Cidadania Fiscal", fonte(15), C["suave"], p.centerx, p.y + 152,
                       centro=True)
        desenhar_texto(tela, self.classe, fonte(20, True), cor if cor != C["amarelo"] else C["laranja"],
                       p.centerx, p.y + 174, centro=True)

        cid, serv, resp = self.cidade.componentes()
        y = p.y + 214
        for nome, v, peso in (("Escolhas de cidadania", cid, "50%"), ("Qualidade dos serviços", serv, "30%"),
                              ("Responsabilidade fiscal", resp, "20%")):
            desenhar_texto(tela, f"{nome} ({peso})", fonte(15, True), C["texto"], p.x + 24, y)
            img = fonte(15, True).render(f"{v * 100:.0f}%", True, C["azul"])
            tela.blit(img, img.get_rect(topright=(p.right - 24, y)))
            barra(tela, (p.x + 24, y + 24, p.w - 48, 10), v, C["azul2"])
            y += 46
        y += 4
        desenhar_texto(tela, "Indicadores finais", fonte(15, True), C["texto"], p.x + 24, y)
        y += 26
        for k in ORDEM_INDICADORES:
            v = self.cidade.ind[k]
            desenhar_icone(tela, k, (p.x + 34, y + 8), 10)
            barra(tela, (p.x + 54, y + 3, p.w - 130, 10), v / 100, cor_indicador(v))
            img = fonte(14, True).render(str(v), True, cor_indicador(v))
            tela.blit(img, img.get_rect(topright=(p.right - 24, y - 1)))
            y += 22
        if self.cidade.derrota:
            desenhar_texto(tela, "Mandato encerrado antes do fim (-1 ponto).", fonte(14, True),
                           C["vermelho"], p.x + 24, y + 4)

        desenhar_texto(tela, "O que você aprendeu (role com o mouse)", fonte(18, True), C["azul"],
                       self.lista.x, self.lista.y - 24 + 4)
        tela.set_clip(self.lista)
        tela.blit(self.conteudo, (self.lista.x, self.lista.y + 8), area=pygame.Rect(0, self.rolagem,
                                                                               self.lista.w, self.lista.h))
        tela.set_clip(None)
        excesso = self.conteudo.get_height() - self.lista.h
        if excesso > 0:
            trilho = pygame.Rect(self.lista.right - 8, self.lista.y + 8, 6, self.lista.h - 8)
            pygame.draw.rect(tela, C["trilho"], trilho, border_radius=3)
            h = max(30, trilho.h * self.lista.h / self.conteudo.get_height())
            yb = trilho.y + (trilho.h - h) * (self.rolagem / excesso)
            pygame.draw.rect(tela, C["azul2"], (trilho.x, yb, 6, h), border_radius=3)
        self.btn_novo.desenhar(tela)
        self.btn_menu.desenhar(tela)
