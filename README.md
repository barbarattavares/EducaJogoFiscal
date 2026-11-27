# EducaJogo Fiscal: Prefeito(a) por 5 Meses

Protótipo de jogo de gestão/simulação para o projeto de extensão **EducaJogo Fiscal** (NP2 2026.2).
O jogador governa a cidade fictícia **Vila Tributária** por 5 rodadas ("meses"). Em cada mês, ele
recebe os tributos, resolve uma situação do dia a dia, distribui o orçamento e vê as consequências.
No final, recebe uma **nota de Cidadania Fiscal** e um relatório que liga cada decisão a um conceito real.

## Capturas de tela

| | |
|---|---|
| ![Menu](capturas/01_menu.png) | ![Card de tributo](capturas/02_card_tributo.png) |
| Menu principal | Card de tributo: O que é? Quem paga? Para onde vai? |
| ![Arrecadação](capturas/03_arrecadacao.png) | ![Evento](capturas/04_evento.png) |
| 1. Arrecadação | 2. Evento |
| ![Resultado do evento](capturas/05_resultado_evento.png) | ![Orçamento](capturas/06_orcamento.png) |
| Resultado do evento e o quadro "Na vida real" | 3. Orçamento |
| ![Consequências](capturas/07_consequencias.png) | ![Relatório final](capturas/08_relatorio_final.png) |
| 4. Consequências | Relatório final |

O GDD completo está em [GDD_EducaJogo_Fiscal.pdf](GDD_EducaJogo_Fiscal.pdf) e [GDD_EducaJogo_Fiscal.docx](GDD_EducaJogo_Fiscal.docx).

## Como executar

Requisitos: Python 3.10+ e pygame. Não precisa de internet depois de instalado.

```powershell
pip install -r requirements.txt
```

```powershell
python main.py
```

Testes das regras (não abrem janela):

```powershell
python testes/teste_modelo.py
```

Controles: mouse. `ESC` pausa, `F11` alterna tela cheia, `M` liga/desliga o som.

## Ciclo de cada mês

| Etapa | O que o jogador faz | Conceito fiscal trabalhado |
|---|---|---|
| 1. Arrecadação | Vê quanto entrou de IPTU, ISS, ICMS (cota-parte) e IPVA. Clica nos cards: *O que é? Quem paga? Para onde vai?* | Tributos e repartição de receitas (CF art. 158) |
| 2. Evento | Decide numa situação real (tênis sem nota, sonegação de ISS, ponte caiu...) | Cidadania fiscal, controle social, sonegação |
| 3. Orçamento | Distribui o dinheiro entre Saúde, Educação, Segurança, Infraestrutura e Lazer | Orçamento público, mínimos constitucionais (25% Educação, 15% Saúde) |
| 4. Consequências | Vê indicadores subirem/descerem, com mensagens explicativas | Impacto social do uso dos recursos |

Escolhas como comprar sem nota ou ignorar a sonegação **reduzem a arrecadação do mês seguinte**, e
a tela de Arrecadação mostra o motivo ("Por que a arrecadação mudou?").

**Nota final (0 a 10):** 50% escolhas de cidadania, 30% média dos indicadores e 20% meses com os
mínimos legais cumpridos. Se a satisfação chegar a 15 ou menos, o mandato termina antes.

## Estrutura do código

| Arquivo | Responsabilidade |
|---|---|
| `main.py` | Laço principal, janela, troca de cenas |
| `config.py` | Tela, cores, nome da cidade e autoria |
| `dados.py` | Todo o conteúdo educativo: tributos, eventos, mensagens (fácil de revisar e ampliar) |
| `modelo.py` | Regras do jogo (classe `Cidade`), sem dependência do pygame |
| `cenas.py` | Telas: Menu, Arrecadação, Evento, Orçamento, Consequências, Relatório |
| `ui.py` | Botões, modais, texto com quebra de linha, ícones desenhados por código |
| `som.py` | Efeitos sonoros sintetizados (sem arquivos de áudio) |
| `testes/teste_modelo.py` | Testes automáticos das regras, incluindo 200 partidas aleatórias |

### Como adicionar um evento
Acrescente um dicionário na lista `EVENTOS` de `dados.py` com `categoria`, `titulo`, `texto` e
`opcoes`. Cada opção tem `rotulo`, `resultado`, `conceito`, `cidadania` (pontos) e `efeitos`
(`custo`, `receita`, `custo_prox`, `ind`, `prox`, `perm`). Os comentários em `dados.py` explicam cada campo.

## Assets e créditos
Não há imagens, fontes ou sons externos: ícones e cenário são desenhados com primitivas do pygame,
os sons são gerados por código e a fonte é a do sistema (Segoe UI/Arial). O código e os textos foram
produzidos com apoio de IA generativa (Claude, da Anthropic) e revisados pela autora (detalhes na seção 19 do GDD).

**Autoria:** Bárbara de Abreu Tavares, matrícula 25.1.000509.
