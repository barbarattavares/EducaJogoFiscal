# GDD: EducaJogo Fiscal, Prefeito(a) por 5 Meses

## 1. Identificação
- **Projeto:** EducaJogo Fiscal: Prefeito(a) por 5 Meses
- **Integrante:** Bárbara de Abreu Tavares (matrícula 25.1.000509)

## 2. Problema educativo
Muitos jovens não relacionam os tributos que pagam no dia a dia (embutidos no preço) com os
serviços públicos que usam. Também não percebem o efeito coletivo de pequenas escolhas, como
comprar sem nota fiscal, nem conhecem os instrumentos de controle social (transparência,
ouvidoria, audiências públicas).

## 3. Público-alvo
Estudantes do Ensino Médio (15 a 18 anos). Linguagem direta, situações do cotidiano jovem (tênis,
fone de ouvido, conserto da moto, trabalho da escola) e textos curtos. Não exige conhecimento prévio.

## 4. Objetivos de aprendizagem
Ao final, espera-se que o estudante:
1. Identifique IPTU, ISS, ICMS e IPVA: o que são, quem paga e como chegam ao município.
2. Perceba que sonegação e compras sem nota reduzem a arrecadação e, portanto, os serviços.
3. Compreenda que o orçamento é limitado e exige prioridades, com pisos legais em Saúde e Educação.
4. Conheça formas de controle social: denúncia, Portal da Transparência e audiência pública.

## 5. Conceito do jogo
Simulação de gestão municipal em 5 rodadas. O diferencial é unir dois papéis: o jogador é
**prefeito(a)** no orçamento e **cidadão(ã)** nos eventos. Assim, ele sente no caixa da cidade a
consequência das próprias escolhas de consumo.

## 6. Gênero e plataforma
Gestão/simulação com tomada de decisão. Desktop (Windows, Linux e macOS), offline.

## 7. Tecnologia e justificativa
Python 3 + pygame 2. Motivos: linguagem conhecida pela autora, código aberto e gratuito, roda
offline em computadores modestos de laboratório escolar, não exige conta nem licença, e o
código-fonte é legível para avaliação. **Limitações:** exige Python instalado (ou um executável
gerado com PyInstaller), não roda no navegador nem em celular, e a interface tem resolução lógica
fixa de 1280x720 (escalonada automaticamente).

## 8. Core gameplay
Repetido 5 vezes: **receber arrecadação → decidir um evento → distribuir o orçamento → observar as consequências.**

## 9. Mecânicas principais
| Mecânica | Regra implementada |
|---|---|
| Arrecadação | Base: IPTU 320, ISS 420, ICMS 560, IPVA 200 (R$ mil), +2% ao mês, multiplicada por efeitos das decisões |
| Eventos | 10 eventos em 4 categorias. Cada partida sorteia 5, com pelo menos 1 de nota fiscal, 1 de controle social e 1 emergência |
| Efeitos de evento | custo imediato, receita recuperada, despesa no mês seguinte, variação de indicadores, alteração da arrecadação seguinte (`prox`) ou duradoura (`perm`) |
| Orçamento | Disponível = arrecadação + reserva + recuperado - emergências. Distribuição por barras deslizantes ou +/- (passo R$ 10 mil) |
| Necessidade | Cada área tem um custo de manutenção (Saúde 22%, Educação 27%, Segurança 16%, Infra 20%, Lazer 8% de R$ 1.450 mil, +2% ao mês) |
| Indicadores | Variação conforme razão investido/necessário: corte grave até -20, adequado +1, investimento até +10 (retorno decrescente). Satisfação = 60% média das áreas + 40% Lazer |
| Mínimos legais | Educação ≥ 25% e Saúde ≥ 15% da receita de impostos. Descumprir: -4 de satisfação e aviso do Tribunal de Contas |
| Reserva | O que não é gasto vai para a reserva. Guardar mais de 30% enquanto faltam serviços gera reclamação |
| Economia | Infraestrutura forte → ISS +3%. Infraestrutura ou segurança em colapso → ISS cai |

## 10. Objetivos e condições
- **Encerramento normal:** após o 5º mês, com relatório final.
- **Derrota:** satisfação ≤ 15 encerra o mandato antes (-1 ponto na nota).
- **Nota de Cidadania Fiscal (0 a 10):** 50% pontos de cidadania nos eventos, 30% média final dos
  indicadores e 20% proporção de meses com os mínimos legais cumpridos.
- **Classificações:** Exemplar (≥9), Gestor(a) Consciente (≥7), Aprendiz (≥5), Precisa rever (<5).

## 11. Feedback ao jogador
Valores animados, variação "% em relação ao previsto" em cada tributo, caixa "Por que a arrecadação
mudou?", resultado do evento com lista de efeitos e caixa "Na vida real", mensagens por área
("Você cortou Educação: 2 escolas fecharam"), indicadores animados na lateral, sons de acerto e erro,
e um relatório final que liga cada decisão a um conceito real.

## 12. Fluxo de telas
```
Menu ─┬─ Como jogar
      ├─ Sobre o projeto
      └─ Jogar → [Arrecadação → Evento → Orçamento → Consequências] ×5 → Relatório final
                                                    (satisfação ≤ 15) ─┘
ESC em qualquer tela da partida → Pausa (continuar / menu)
```

## 13. Interface
Barra superior com a cidade, o mês e as 4 etapas destacadas. Painel lateral fixo com os 5
indicadores, a reserva, os pontos de cidadania e o progresso do mandato. Área central com a etapa
atual.

**Figura 1: Menu principal**

![Menu principal](capturas/01_menu.png)

**Figura 2: Card de tributo: O que é? Quem paga? Para onde vai?**

![Card de tributo: O que é? Quem paga? Para onde vai?](capturas/02_card_tributo.png)

**Figura 3: Etapa 1: Arrecadação do mês**

![Etapa 1: Arrecadação do mês](capturas/03_arrecadacao.png)

**Figura 4: Etapa 2: Evento com escolhas**

![Etapa 2: Evento com escolhas](capturas/04_evento.png)

**Figura 5: Resultado do evento com o quadro "Na vida real"**

![Resultado do evento com o quadro "Na vida real"](capturas/05_resultado_evento.png)

**Figura 6: Etapa 3: Orçamento, com Educação abaixo do mínimo legal (linha vermelha)**

![Etapa 3: Orçamento, com Educação abaixo do mínimo legal (linha vermelha)](capturas/06_orcamento.png)

**Figura 7: Etapa 4: Consequências e avisos do Tribunal de Contas**

![Etapa 4: Consequências e avisos do Tribunal de Contas](capturas/07_consequencias.png)

**Figura 8: Relatório final com a nota de Cidadania Fiscal**

![Relatório final com a nota de Cidadania Fiscal](capturas/08_relatorio_final.png)

## 14. Identidade visual e sonora
Paleta institucional (azul-marinho, verde e amarelo), cards brancos com sombra e ícones vetoriais
simples desenhados por código. Sons curtos sintetizados (moeda, clique, acerto e erro). Nenhum asset externo.

## 15. Relação gameplay × Educação Fiscal
| Elemento do edital | Onde aparece no jogo |
|---|---|
| Tributos | Etapa de Arrecadação e cards "O que é? Quem paga? Para onde vai?" |
| Cidadania fiscal | Eventos de nota fiscal, pirataria, IPTU em dia e sonegação, que alteram a arrecadação seguinte |
| Uso dos recursos públicos | Orçamento com recursos limitados, necessidades e mínimos constitucionais |
| Consequências para a sociedade | Indicadores e mensagens de impacto. Emergências mostram a importância da reserva e do planejamento |
| Controle social | Denúncia, Portal da Transparência e audiência pública da LOA |

## 16. Referências pesquisadas
- Receita Federal: Programa Nacional de Educação Fiscal; Materiais Pedagógicos de Cidadania Fiscal; Metodologias Ativas (A Ilha, O Bairro, Pago ou Não?).
- Constituição Federal: arts. 156 (IPTU, ISS), 155 (ICMS, IPVA), 158 (repartição) e 212 (educação).
- LC 141/2012 (saúde); LC 101/2000 (LRF); LC 131/2009 (Transparência); Lei 12.527/2011 (LAI); Lei 8.137/1990 (crimes contra a ordem tributária); EC 132/2023 (Reforma Tributária: IBS/CBS).

## 17. Escopo da NP2 (implementado)
Ciclo completo de 5 meses, 4 tributos, 10 eventos, 5 áreas de orçamento, 5 indicadores, derrota
antecipada, relatório final com nota e lições, telas de ajuda/sobre e testes automáticos das regras.
**Fora do escopo:** salvar partida, níveis de dificuldade, ranking, versão web/mobile e acessibilidade avançada.

## 18. Divisão de atividades
Trabalho individual: Bárbara de Abreu Tavares (matrícula 25.1.000509) foi responsável por todas as etapas: concepção, conteúdo, desenvolvimento, testes e documentação.

## 19. Uso de IA generativa
| Item | Descrição |
|---|---|
| Ferramenta | Claude (Anthropic), assistente de IA generativa usado no ambiente Claude Code |
| Finalidade | Gerar a estrutura inicial do código em Python/pygame (telas, regras e interface), redigir os textos dos eventos e dos cards de tributos, e montar o rascunho deste GDD a partir da ideia do jogo e do edital da NP2 |
| O que foi definido pela autora | O conceito do jogo (cidade fictícia por 5 meses, arrecadação → evento → orçamento → consequências), os exemplos de eventos (tênis sem nota, denúncia de sonegação de ISS, ponte caída), os indicadores e o relatório final com nota de Cidadania Fiscal |

**Como o resultado foi validado e adaptado:**
1. **Testes automáticos das regras:** o arquivo `testes/teste_modelo.py` verifica, entre outros pontos, que comprar sem nota reduz o ICMS do mês seguinte, que a denúncia aumenta o ISS, que a emergência reduz o orçamento disponível, que os mínimos constitucionais são checados e que 200 partidas aleatórias terminam sem erro, com indicadores entre 0 e 100 e nota entre 0 e 10. Todos os testes passaram.
2. **Teste das telas:** o jogo foi executado do início ao fim com diferentes sorteios de eventos, e cada tela foi conferida. Os problemas encontrados foram corrigidos: textos desalinhados, título do IPVA sobrepondo a etiqueta, botões com quebra de linha e título duplicado no card do ICMS.
3. **Conferência do conteúdo fiscal:** a legislação citada no jogo foi conferida nas fontes oficiais (Constituição Federal, arts. 155, 156, 158 e 212; LC 141/2012; LC 101/2000; LC 131/2009; Lei 12.527/2011; Lei 8.137/1990; EC 132/2023) e nos materiais de Cidadania Fiscal da Receita Federal.
4. **Adaptação ao público:** os textos foram revisados para usar linguagem simples e situações do cotidiano de estudantes do Ensino Médio. Os valores em reais são fictícios e isso é informado na tela "Sobre o projeto".
5. **Domínio do código:** a autora estudou a organização do projeto (`modelo.py` para as regras, `dados.py` para o conteúdo, `cenas.py` para as telas) para poder explicar e modificar o funcionamento na apresentação.

**Limitações reconhecidas:** a IA pode cometer erros de conteúdo ou de código. Por isso, nenhum texto foi usado sem revisão, e a responsabilidade pelo conteúdo final é da autora.
---

## Ficha de Aplicação Extensionista
| Item | Descrição |
|---|---|
| Público e faixa etária | Estudantes do Ensino Médio, 15 a 18 anos |
| Objetivo educativo | Relacionar tributos, escolhas de consumo e controle social à qualidade dos serviços públicos |
| Duração | 15 a 20 min por partida + 15 min de debate (cabe numa aula de 50 min) |
| Equipamentos | Computadores (1 por estudante ou dupla) ou 1 computador + projetor para jogar em grupo, votando nas decisões |
| Internet | Não é necessária |
| Dependências | Python 3.10+ e pygame (ou executável gerado com PyInstaller). Sem contas nem licenças pagas |
| Instruções ao mediador | 1) Abrir `main.py`. 2) Ler a tela de boas-vindas com a turma. 3) Pedir que explorem os 4 cards de tributos no 1º mês. 4) Nos eventos, pedir que justifiquem a escolha antes de clicar. 5) Ao final, comparar as notas e os relatórios |
| Questões para debate | Por que a arrecadação caiu quando muitos compraram sem nota? Quem perde com a sonegação? Por que a lei fixa mínimos para Saúde e Educação? Que área vocês priorizariam na sua cidade? Como consultar o Portal da Transparência do seu município? |
| Limitações e cuidados | Valores e efeitos são simplificados e fictícios. O orçamento real é anual e aprovado pela Câmara. O ICMS e o ISS estão em transição para o IBS (EC 132/2023). O mediador deve reforçar essas diferenças |
