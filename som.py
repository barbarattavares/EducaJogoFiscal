"""Efeitos sonoros sintetizados em tempo de execução (sem arquivos de áudio externos)."""
import array
import math

import pygame


class Sons:
    def __init__(self):
        self.ativo = True
        self.sons = {}
        try:
            if not pygame.mixer.get_init():
                pygame.mixer.init(22050, -16, 1, 512)
            freq, formato, canais = pygame.mixer.get_init()
            if formato != -16:
                return
            self.sons = {
                "clique": self._tom([700], 0.05, freq, canais, 0.18),
                "moeda": self._tom([988, 1319], 0.08, freq, canais, 0.20),
                "bom": self._tom([523, 659, 784], 0.10, freq, canais, 0.22),
                "ruim": self._tom([392, 294], 0.16, freq, canais, 0.22),
            }
        except Exception:
            self.sons = {}

    @staticmethod
    def _tom(notas, dur, freq, canais, vol):
        amostras = array.array("h")
        total = int(freq * dur)
        ataque = max(1, int(freq * 0.005))
        for n in notas:
            for i in range(total):
                env = min(1.0, i / ataque) * (1 - i / total)
                v = int(32767 * vol * env * math.sin(2 * math.pi * n * i / freq))
                for _ in range(canais):
                    amostras.append(v)
        return pygame.mixer.Sound(buffer=amostras.tobytes())

    def alternar(self):
        self.ativo = not self.ativo

    def tocar(self, nome):
        if self.ativo and nome in self.sons:
            self.sons[nome].play()
