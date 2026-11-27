"""Regras do jogo (sem nenhuma dependência do pygame).

A classe Cidade guarda todo o estado de uma partida e aplica as regras de
arrecadação, eventos, orçamento, consequências e nota final. Por não usar
pygame, pode ser testada isoladamente (ver testes/teste_modelo.py).
"""
import random

from config import TOTAL_MESES
from dados import (TRIBUTOS, ORDEM_TRIBUTOS, AREAS, ORDEM_AREAS, EVENTOS,
                   INDICADORES, MENSAGENS_AREA)

CUSTO_BASE = 1450        # custo mensal para manter todos os serviços (R$ mil)
CRESCIMENTO = 0.02       # receitas e custos crescem 2% ao mês
RESERVA_INICIAL = 200    # dinheiro em caixa no início do mandato
LIMITE_DERROTA = 15      # satisfação nesse nível ou abaixo encerra o mandato
INDICADORES_INICIAIS = {"satisfacao": 60, "saude": 55, "educacao": 55,
                        "seguranca": 55, "infraestrutura": 55}


def limitar(v, minimo=0, maximo=100):
    return max(minimo, min(maximo, v))


def dinheiro(v):
    """1500 -> 'R$ 1.500 mil'"""
    return "R$ " + f"{int(round(v)):,}".replace(",", ".") + " mil"


def pct(fator):
    """0.88 -> '-12%'"""
    return f"{(fator - 1) * 100:+.0f}%"


def faixa_por_razao(r):
    """r = valor investido / valor necessário."""
    if r < 0.5:
        return "grave"
    if r < 0.95:
        return "corte"
    if r < 1.25:
        return "adequado"
    return "investimento"


def delta_por_razao(r):
    """Quanto o indicador sobe/desce conforme o investimento na área."""
    if r < 0.95:
        return -round(3 + 17 * (0.95 - r) / 0.95)        # até -20
    if r < 1.05:
        return 1
    return min(10, round(2 + 8 * (r - 1.05) / 0.55))   # retorno decrescente, até +10


class Cidade:
    def __init__(self, semente=None):
        self.rng = random.Random(semente)
        self.mes = 1
        self.ind = dict(INDICADORES_INICIAIS)
        self.reserva = RESERVA_INICIAL
        self.mod_perm = {t: 1.0 for t in ORDEM_TRIBUTOS}   # efeitos duradouros
        self.mod_prox = {}                                 # efeitos só no mês seguinte
        self.motivos_pendentes = []
        self.arrecadacao = {}
        self.motivos = []
        self.custo_mes = 0
        self.custo_prox = 0
        self.receita_extra = 0
        self.total_acumulado = 0
        self.pontos = 0
        self.pontos_max = 0
        self.historico = []          # decisões nos eventos
        self.historico_orc = []      # orçamentos de cada mês
        self.meses_orcados = 0
        self.minimos_ok = 0
        self.violacoes = []
        self.ultima_alocacao = None
        self.derrota = False
        self.eventos = self._sortear_eventos()

    # ------------------------------------------------------------ eventos
    def _sortear_eventos(self):
        """Garante 1 evento de nota fiscal, 1 de controle social e 1 emergência."""
        por_cat = {}
        for ev in EVENTOS:
            por_cat.setdefault(ev["categoria"], []).append(ev)
        escolhidos = [self.rng.choice(por_cat["nota"]),
                      self.rng.choice(por_cat["controle"]),
                      self.rng.choice(por_cat["emergencia"])]
        resto = [e for e in EVENTOS if e not in escolhidos]
        escolhidos += self.rng.sample(resto, TOTAL_MESES - len(escolhidos))
        self.rng.shuffle(escolhidos)
        return escolhidos

    def evento_atual(self):
        return self.eventos[self.mes - 1]

    # --------------------------------------------------------- arrecadação
    @property
    def fator_mes(self):
        return 1 + CRESCIMENTO * (self.mes - 1)

    def previsto(self, tributo):
        return TRIBUTOS[tributo]["base"] * self.fator_mes

    def arrecadar(self):
        self.motivos = list(self.motivos_pendentes)
        self.motivos_pendentes = []
        valores = {}
        for t in ORDEM_TRIBUTOS:
            v = self.previsto(t) * self.mod_perm[t]
            for fator, motivo in self.mod_prox.get(t, []):
                v *= fator
                self.motivos.append((t, fator, motivo))
            valores[t] = int(round(v))
        self.mod_prox = {}
        self.arrecadacao = valores
        self.total_acumulado += sum(valores.values())
        return valores

    @property
    def total_arrecadado(self):
        return sum(self.arrecadacao.values())

    def disponivel(self):
        return max(0, self.total_arrecadado + self.reserva + self.receita_extra - self.custo_mes)

    # ------------------------------------------------------------- escolha
    def escolher(self, indice):
        """Aplica a opção escolhida no evento do mês e devolve linhas (texto, positivo)."""
        ev = self.evento_atual()
        op = ev["opcoes"][indice]
        ef = op.get("efeitos", {})
        linhas = []
        motivo = op.get("motivo", op["rotulo"])

        if ef.get("custo"):
            self.custo_mes += ef["custo"]
            linhas.append((f"Custo imediato: -{dinheiro(ef['custo'])} no orçamento deste mês", False))
        if ef.get("receita"):
            self.receita_extra += ef["receita"]
            linhas.append((f"Dinheiro recuperado: +{dinheiro(ef['receita'])} no orçamento deste mês", True))
        for k, d in ef.get("ind", {}).items():
            self.ind[k] = limitar(self.ind[k] + d)
            linhas.append((f"{INDICADORES[k]} {d:+d}", d > 0))
        for t, f in ef.get("prox", {}).items():
            self.mod_prox.setdefault(t, []).append((f, motivo))
            linhas.append((f"{t} na arrecadação do próximo mês: {pct(f)}", f > 1))
        for t, f in ef.get("perm", {}).items():
            self.mod_perm[t] *= f
            self.motivos_pendentes.append((t, f, motivo + " (efeito duradouro)"))
            linhas.append((f"{t} nos meses seguintes: {pct(f)}", f > 1))
        if ef.get("custo_prox"):
            self.custo_prox += ef["custo_prox"]
            linhas.append((f"Despesa extra no próximo mês: {dinheiro(ef['custo_prox'])}", False))
        if "cidadania" in op:
            self.pontos += op["cidadania"]
            self.pontos_max += max(o.get("cidadania", 0) for o in ev["opcoes"])
            if op["cidadania"] > 0:
                linhas.append((f"Cidadania Fiscal: +{op['cidadania']} ponto(s)", True))
            else:
                linhas.append(("Cidadania Fiscal: nenhum ponto", False))

        self.historico.append({
            "mes": self.mes, "titulo": ev["titulo"], "categoria": ev["categoria"],
            "decisao": op["rotulo"], "conceito": op["conceito"],
            "positivo": op.get("positivo", True),
        })
        return linhas

    # ----------------------------------------------------------- orçamento
    def necessidade(self, area):
        return AREAS[area]["necessidade"] * CUSTO_BASE * self.fator_mes

    def minimo_legal(self, area):
        m = AREAS[area].get("minimo")
        return m * self.total_arrecadado if m else 0

    def aplicar_orcamento(self, aloc):
        """Recebe {área: valor} e calcula as consequências do mês."""
        disp = self.disponivel()
        antes = dict(self.ind)
        deltas = {k: 0 for k in self.ind}
        linhas, avisos, futuros, faixas = [], [], [], {}
        d_lazer = 0

        for area in ORDEM_AREAS:
            r = aloc[area] / self.necessidade(area)
            faixas[area] = faixa_por_razao(r)
            d = delta_por_razao(r)
            linhas.append((area, faixas[area], MENSAGENS_AREA[area][faixas[area]]))
            if area == "lazer":
                d_lazer = d
            else:
                deltas[AREAS[area]["indicador"]] = d

        media = sum(deltas[k] for k in ("saude", "educacao", "seguranca", "infraestrutura")) / 4
        sat = round(media * 0.6 + d_lazer * 0.4)

        # mínimos constitucionais (sobre a receita de impostos do mês)
        cumpriu = True
        for area in ORDEM_AREAS:
            m = AREAS[area].get("minimo")
            if m and aloc[area] < self.minimo_legal(area) - 0.5:
                cumpriu = False
                sat -= 4
                self.violacoes.append((self.mes, area))
                avisos.append((f"{AREAS[area]['nome']} abaixo do mínimo legal de {int(m * 100)}% da "
                               "receita de impostos: o Tribunal de Contas apontou irregularidade.", False))
        self.meses_orcados += 1
        if cumpriu:
            self.minimos_ok += 1
            avisos.append(("Mínimos legais de Saúde (15%) e Educação (25%) cumpridos: contas "
                           "aprovadas pelo Tribunal de Contas.", True))

        sobra = disp - sum(aloc.values())
        faltou = any(faixas[a] in ("grave", "corte") for a in ORDEM_AREAS)
        if disp > 0 and sobra > 0.3 * disp and faltou:
            sat -= 3
            avisos.append(("Muito dinheiro ficou parado no caixa enquanto faltavam serviços: a "
                           "população reclamou.", False))
        elif sobra > 0:
            avisos.append((f"Sobraram {dinheiro(sobra)}, guardados na reserva para emergências.", True))

        deltas["satisfacao"] = sat
        for k, d in deltas.items():
            self.ind[k] = limitar(self.ind[k] + d)

        # efeitos na economia (arrecadação futura)
        if faixas["infraestrutura"] == "investimento":
            self._efeito_futuro("ISS", 1.03, "Boa infraestrutura atraiu novos negócios.", futuros)
        elif faixas["infraestrutura"] == "grave":
            self._efeito_futuro("ISS", 0.97, "Ruas esburacadas afastaram clientes e empresas.", futuros)
        if faixas["seguranca"] == "grave":
            self._efeito_futuro("ISS", 0.98, "Com ruas escuras e inseguras, o comércio fecha mais cedo.",
                                futuros)
        if faixas["educacao"] == "investimento":
            futuros.append(("Educação forte forma cidadãos e trabalhadores mais qualificados: um "
                            "investimento de longo prazo.", True))

        self.historico_orc.append({"mes": self.mes, "aloc": dict(aloc), "disp": disp,
                                   "faixas": dict(faixas)})
        self.reserva = max(0, sobra)
        self.custo_mes = self.custo_prox
        self.custo_prox = 0
        self.receita_extra = 0
        self.ultima_alocacao = dict(aloc)
        if self.ind["satisfacao"] <= LIMITE_DERROTA:
            self.derrota = True
        return {"antes": antes, "depois": dict(self.ind), "deltas": deltas, "linhas": linhas,
                "avisos": avisos, "futuros": futuros, "faixas": faixas}

    def _efeito_futuro(self, tributo, fator, motivo, futuros):
        self.mod_perm[tributo] *= fator
        self.motivos_pendentes.append((tributo, fator, motivo))
        futuros.append((f"{tributo} {pct(fator)} nos próximos meses: {motivo}", fator > 1))

    # --------------------------------------------------------- progressão
    @property
    def terminou(self):
        return self.derrota or self.mes >= TOTAL_MESES

    def avancar_mes(self):
        self.mes += 1

    # ---------------------------------------------------------- avaliação
    def componentes(self):
        cid = self.pontos / self.pontos_max if self.pontos_max else 0.5
        serv = sum(self.ind.values()) / len(self.ind) / 100
        resp = self.minimos_ok / self.meses_orcados if self.meses_orcados else 0
        return cid, serv, resp

    def nota_final(self):
        cid, serv, resp = self.componentes()
        nota = 10 * (0.5 * cid + 0.3 * serv + 0.2 * resp)
        if self.derrota:
            nota -= 1
        return round(limitar(nota, 0, 10), 1)

    @staticmethod
    def classificacao(nota):
        if nota >= 9:
            return "Cidadão(ã) Fiscal Exemplar"
        if nota >= 7:
            return "Gestor(a) Consciente"
        if nota >= 5:
            return "Aprendiz de Cidadania Fiscal"
        return "Precisa rever suas escolhas"

    def licoes(self):
        """Resumo do que o jogador aprendeu, ligando cada decisão a um conceito real."""
        itens = [dict(h) for h in self.historico]
        if self.violacoes:
            areas = sorted({AREAS[a]["nome"] for _, a in self.violacoes})
            itens.append({"mes": None, "titulo": "Mínimos constitucionais", "positivo": False,
                          "decisao": f"Em {len(self.violacoes)} ocasião(ões) você aplicou menos que o "
                                     f"mínimo legal em: {', '.join(areas)}.",
                          "conceito": "A Constituição (art. 212) obriga os municípios a aplicar ao menos "
                                      "25% da receita de impostos em Educação, e a LC 141/2012 exige 15% "
                                      "em Saúde. O Tribunal de Contas fiscaliza."})
        else:
            itens.append({"mes": None, "titulo": "Mínimos constitucionais", "positivo": True,
                          "decisao": "Você respeitou os pisos de Saúde e Educação em todos os meses.",
                          "conceito": "A Constituição (art. 212) exige ao menos 25% da receita de "
                                      "impostos em Educação, e a LC 141/2012 exige 15% em Saúde."})
        itens.append({"mes": None, "titulo": "Tributos viram serviços", "positivo": True,
                      "decisao": f"A cidade arrecadou {dinheiro(self.total_acumulado)} e você decidiu "
                                 "como gastar.",
                      "conceito": "Impostos não têm destino \"carimbado\": entram no caixa público e o "
                                  "orçamento aprovado pela Câmara decide seu uso. Por isso acompanhar o "
                                  "orçamento é tão importante."})
        itens.append({"mes": None, "titulo": "Sonegação afeta todos", "positivo": True,
                      "decisao": "Cada compra sem nota ou sonegação tolerada diminuiu a arrecadação "
                                 "do mês seguinte.",
                      "conceito": "Menos arrecadação significa menos dinheiro para escolas, postos de "
                                  "saúde e ruas. A cidadania fiscal começa nas escolhas do dia a dia."})
        return itens
