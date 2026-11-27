"""EducaJogo Fiscal - Prefeito por 5 Meses.

Execute com:  python main.py
"""
import pygame

from config import LARGURA, ALTURA, FPS, TITULO
from modelo import Cidade
from som import Sons
import cenas


class Jogo:
    def __init__(self):
        pygame.mixer.pre_init(22050, -16, 1, 512)
        pygame.init()
        self.tela = pygame.display.set_mode((LARGURA, ALTURA), pygame.SCALED | pygame.RESIZABLE)
        pygame.display.set_caption(TITULO)
        self.relogio = pygame.time.Clock()
        self.sons = Sons()
        self.cidade = None
        self.ind_exibido = {}
        self.rodando = True
        self.cena = cenas.MenuCena(self)

    def trocar(self, cena):
        self.cena = cena

    def novo_jogo(self, semente=None):
        self.cidade = Cidade(semente)
        self.ind_exibido = {k: float(v) for k, v in self.cidade.ind.items()}
        self.trocar(cenas.ArrecadacaoCena(self))

    def passo(self, dt):
        """Um quadro do jogo: eventos, atualização e desenho."""
        for e in pygame.event.get():
            if e.type == pygame.QUIT:
                self.rodando = False
            elif e.type == pygame.KEYDOWN and e.key == pygame.K_F11:
                pygame.display.toggle_fullscreen()
            elif e.type == pygame.KEYDOWN and e.key == pygame.K_m:
                self.sons.alternar()
            else:
                self.cena.evento(e)
        self.cena.atualizar(dt)
        if self.cidade:   # anima as barras dos indicadores até o valor real
            for k, v in self.cidade.ind.items():
                atual = self.ind_exibido.get(k, v)
                self.ind_exibido[k] = atual + (v - atual) * min(1.0, dt * 4)
        self.cena.desenhar(self.tela)
        pygame.display.flip()

    def executar(self):
        while self.rodando:
            self.passo(self.relogio.tick(FPS) / 1000)
        pygame.quit()


if __name__ == "__main__":
    Jogo().executar()
