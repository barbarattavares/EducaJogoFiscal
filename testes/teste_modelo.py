"""Testes das regras do jogo (não precisam de janela).

Execute na pasta do projeto:  python testes/teste_modelo.py
"""
import os
import random
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from config import TOTAL_MESES  # noqa: E402
from dados import EVENTOS, ORDEM_AREAS, ORDEM_TRIBUTOS  # noqa: E402
from modelo import Cidade, delta_por_razao, faixa_por_razao  # noqa: E402


def orcamento_equilibrado(cidade):
    return {a: int(cidade.necessidade(a)) for a in ORDEM_AREAS}


class TesteModelo(unittest.TestCase):
    def test_eventos_sorteados_cobrem_categorias(self):
        for semente in range(30):
            c = Cidade(semente)
            cats = {e["categoria"] for e in c.eventos}
            self.assertEqual(len(c.eventos), TOTAL_MESES)
            self.assertEqual(len({e["id"] for e in c.eventos}), TOTAL_MESES)
            self.assertTrue({"nota", "controle", "emergencia"} <= cats)

    def test_sem_nota_reduz_icms_no_mes_seguinte(self):
        c = Cidade(1)
        c.eventos[0] = next(e for e in EVENTOS if e["id"] == "tenis")
        c.arrecadar()
        c.escolher(0)  # aceitar sem nota
        c.aplicar_orcamento(orcamento_equilibrado(c))
        c.avancar_mes()
        valores = c.arrecadar()
        self.assertLess(valores["ICMS"], c.previsto("ICMS"))
        self.assertTrue(any(t == "ICMS" for t, _, _ in c.motivos))

    def test_denuncia_aumenta_iss(self):
        c = Cidade(1)
        c.eventos[0] = next(e for e in EVENTOS if e["id"] == "sonegacao")
        c.arrecadar()
        c.escolher(0)
        c.aplicar_orcamento(orcamento_equilibrado(c))
        c.avancar_mes()
        self.assertGreater(c.arrecadar()["ISS"], c.previsto("ISS"))

    def test_emergencia_reduz_disponivel(self):
        c = Cidade(1)
        c.eventos[0] = next(e for e in EVENTOS if e["id"] == "ponte")
        c.arrecadar()
        antes = c.disponivel()
        c.escolher(0)
        self.assertEqual(c.disponivel(), antes - 300)

    def test_minimo_constitucional(self):
        c = Cidade(1)
        c.arrecadar()
        aloc = orcamento_equilibrado(c)
        aloc["educacao"] = 0
        res = c.aplicar_orcamento(aloc)
        self.assertEqual(c.minimos_ok, 0)
        self.assertTrue(any(not ok for _, ok in res["avisos"]))

    def test_corte_reduz_indicador(self):
        self.assertEqual(faixa_por_razao(0.2), "grave")
        self.assertLess(delta_por_razao(0.2), 0)
        self.assertGreater(delta_por_razao(1.3), 0)

    def test_partidas_aleatorias_completas(self):
        rng = random.Random(42)
        for semente in range(200):
            c = Cidade(semente)
            while True:
                c.arrecadar()
                c.escolher(rng.randrange(len(c.evento_atual()["opcoes"])))
                disp = c.disponivel()
                pesos = [rng.random() for _ in ORDEM_AREAS]
                gasto = disp * rng.uniform(0, 1)
                aloc = {a: int(gasto * p / sum(pesos)) for a, p in zip(ORDEM_AREAS, pesos)}
                c.aplicar_orcamento(aloc)
                for v in c.ind.values():
                    self.assertTrue(0 <= v <= 100)
                self.assertGreaterEqual(c.reserva, 0)
                if c.terminou:
                    break
                c.avancar_mes()
            nota = c.nota_final()
            self.assertTrue(0 <= nota <= 10)
            self.assertTrue(len(c.licoes()) >= 3)

    def test_jogador_exemplar_tira_nota_alta(self):
        c = Cidade(3)
        while True:
            c.arrecadar()
            ev = c.evento_atual()
            melhor = max(range(len(ev["opcoes"])),
                         key=lambda i: (ev["opcoes"][i].get("cidadania", 0),
                                        ev["opcoes"][i].get("positivo", False)))
            c.escolher(melhor)
            disp = c.disponivel()
            nec = orcamento_equilibrado(c)
            fator = min(1.0, disp / sum(nec.values()))
            c.aplicar_orcamento({a: int(v * fator) for a, v in nec.items()})
            if c.terminou:
                break
            c.avancar_mes()
        self.assertFalse(c.derrota)
        self.assertGreaterEqual(c.nota_final(), 7)
        self.assertEqual(set(c.arrecadacao), set(ORDEM_TRIBUTOS))


if __name__ == "__main__":
    unittest.main()
