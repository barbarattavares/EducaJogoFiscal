"""Conteúdo educativo do jogo: tributos, áreas do orçamento, eventos e mensagens.

Todo o texto pedagógico fica aqui, separado da lógica (modelo.py) e da
interface (cenas.py), para facilitar a revisão do conteúdo fiscal e a
adaptação por mediadores do NAF.
"""

# ---------------------------------------------------------------- TRIBUTOS
# "base" = arrecadação prevista no 1º mês, em R$ mil.
ORDEM_TRIBUTOS = ["IPTU", "ISS", "ICMS", "IPVA"]

TRIBUTOS = {
    "IPTU": {
        "nome": "Imposto Predial e Territorial Urbano",
        "curto": "Imposto Predial e Territorial Urbano",
        "esfera": "Municipal",
        "base": 320,
        "cor": (46, 125, 160),
        "o_que": "Imposto cobrado todo ano sobre casas, apartamentos, lojas e "
                 "terrenos da área urbana. O valor depende do valor venal do imóvel.",
        "quem": "O proprietário do imóvel (ou quem tem a posse). Em contratos de "
                "aluguel, o pagamento pode ser repassado ao inquilino.",
        "destino": "100% fica no município. Como todo imposto, não tem destino "
                   "\"carimbado\": entra no caixa geral da prefeitura e o orçamento "
                   "decide se vai para saúde, educação, ruas, praças etc.",
    },
    "ISS": {
        "nome": "Imposto Sobre Serviços",
        "curto": "Imposto Sobre Serviços",
        "esfera": "Municipal",
        "base": 420,
        "cor": (120, 90, 170),
        "o_que": "Imposto sobre a prestação de serviços: cabeleireiro, oficina, "
                 "academia, escola particular, conserto, festas, aplicativos...",
        "quem": "A empresa ou o profissional que presta o serviço recolhe, mas o "
                "valor vem embutido no preço pago pelo cliente. A nota fiscal de "
                "serviço comprova a operação.",
        "destino": "Fica com o município (em regra, onde o serviço é prestado). Com a "
                   "Reforma Tributária (EC 132/2023), o ISS será substituído aos "
                   "poucos pelo IBS até 2033.",
    },
    "ICMS": {
        "nome": "Imposto sobre Circulação de Mercadorias e Serviços",
        "curto": "ICMS - cota-parte do município",
        "esfera": "Estadual (repasse)",
        "base": 560,
        "cor": (39, 135, 82),
        "o_que": "Imposto sobre Circulação de Mercadorias e Serviços de transporte e "
                 "comunicação. Está no preço de quase tudo: roupas, comida, "
                 "eletrônicos, energia, internet.",
        "quem": "O consumidor final paga embutido no preço; a loja recolhe ao Estado. "
                "Em vendas sem nota fiscal, o imposto costuma não chegar aos cofres "
                "públicos.",
        "destino": "É do Estado, mas a Constituição (art. 158) manda repassar 25% aos "
                   "municípios: a cota-parte. Também será substituído pelo IBS na "
                   "Reforma Tributária.",
    },
    "IPVA": {
        "nome": "Imposto sobre a Propriedade de Veículos Automotores",
        "curto": "Imposto sobre Propriedade de Veículos",
        "esfera": "Estadual (repasse)",
        "base": 200,
        "cor": (200, 110, 40),
        "o_que": "Imposto anual sobre carros, motos, caminhões e outros veículos.",
        "quem": "O proprietário do veículo.",
        "destino": "Arrecadado pelo Estado; 50% vai para o município onde o veículo "
                   "está licenciado (Constituição, art. 158).",
    },
}

# ---------------------------------------------------------- ORÇAMENTO
# "necessidade" = fração do custo de manutenção da cidade que a área precisa.
# "minimo" = piso legal sobre a receita de impostos (CF art. 212 e LC 141/2012).
ORDEM_AREAS = ["saude", "educacao", "seguranca", "infraestrutura", "lazer"]

AREAS = {
    "saude": {"nome": "Saúde", "indicador": "saude", "necessidade": 0.22, "minimo": 0.15},
    "educacao": {"nome": "Educação", "indicador": "educacao", "necessidade": 0.27, "minimo": 0.25},
    "seguranca": {"nome": "Segurança", "indicador": "seguranca", "necessidade": 0.16},
    "infraestrutura": {"nome": "Infraestrutura", "indicador": "infraestrutura", "necessidade": 0.20},
    "lazer": {"nome": "Lazer e Cultura", "indicador": "satisfacao", "necessidade": 0.08},
}

ORDEM_INDICADORES = ["satisfacao", "saude", "educacao", "seguranca", "infraestrutura"]
INDICADORES = {
    "satisfacao": "Satisfação",
    "saude": "Saúde",
    "educacao": "Educação",
    "seguranca": "Segurança",
    "infraestrutura": "Infraestrutura",
}

# faixas: grave (<50% do necessário), corte (<95%), adequado (<125%), investimento
MENSAGENS_AREA = {
    "saude": {
        "grave": "Você cortou a Saúde: 2 postos de saúde fecharam e faltaram remédios na farmácia municipal.",
        "corte": "A Saúde recebeu menos do que precisava: as filas nos postos aumentaram.",
        "adequado": "A Saúde funcionou normalmente: postos abertos e vacinação em dia.",
        "investimento": "Investimento em Saúde: um novo posto abriu no bairro Esperança e chegaram mais médicos.",
    },
    "educacao": {
        "grave": "Você cortou a Educação: 2 escolas fecharam e faltou merenda.",
        "corte": "A Educação recebeu menos do que precisava: faltaram professores e material escolar.",
        "adequado": "A Educação funcionou normalmente: aulas, merenda e transporte escolar garantidos.",
        "investimento": "Investimento em Educação: 3 escolas ganharam laboratório de informática.",
    },
    "seguranca": {
        "grave": "Você cortou a Segurança: a iluminação pública apagou em vários bairros e a Guarda Municipal reduziu as rondas.",
        "corte": "A Segurança recebeu pouco: algumas praças ficaram sem iluminação.",
        "adequado": "Segurança em dia: Guarda Municipal nas ruas e iluminação pública funcionando.",
        "investimento": "Investimento em Segurança: câmeras e iluminação LED nas praças.",
    },
    "infraestrutura": {
        "grave": "Você cortou a Infraestrutura: buracos se espalharam e a coleta de lixo atrasou.",
        "corte": "A Infraestrutura recebeu pouco: obras pararam e ruas ficaram sem reparo.",
        "adequado": "Infraestrutura em dia: ruas conservadas e coleta de lixo regular.",
        "investimento": "Investimento em Infraestrutura: ruas asfaltadas e uma nova ciclovia.",
    },
    "lazer": {
        "grave": "Sem verba para Lazer e Cultura: a biblioteca e o centro cultural fecharam as portas.",
        "corte": "O Lazer recebeu pouco: eventos culturais do fim de semana foram cancelados.",
        "adequado": "Lazer em dia: praças cuidadas e eventos culturais no fim de semana.",
        "investimento": "Investimento em Lazer: a cidade ganhou um festival de música e uma quadra nova.",
    },
}

# ------------------------------------------------------------- EVENTOS
CATEGORIAS = {
    "nota": ("Cidadania Fiscal", (39, 135, 82)),
    "controle": ("Controle Social", (52, 90, 140)),
    "emergencia": ("Emergência", (192, 57, 43)),
    "gestao": ("Gestão Pública", (110, 80, 160)),
}

# Efeitos possíveis de uma opção:
#   custo / receita  -> tira / põe dinheiro no orçamento deste mês (R$ mil)
#   custo_prox       -> despesa que aparece no orçamento do mês seguinte
#   ind              -> variação imediata de indicadores
#   prox             -> multiplicador de um tributo só na próxima arrecadação
#   perm             -> multiplicador duradouro de um tributo
# "cidadania" = pontos de Cidadania Fiscal (emergências não valem pontos).
EVENTOS = [
    {
        "id": "tenis", "categoria": "nota", "titulo": "O tênis com desconto",
        "texto": "Você foi comprar um tênis de R$ 300. No caixa, o vendedor cochicha: "
                 "\"Se for sem nota fiscal, faço por R$ 270.\" O que você faz?",
        "opcoes": [
            {"rotulo": "Aceitar o desconto sem nota fiscal", "cidadania": 0, "positivo": False,
             "efeitos": {"prox": {"ICMS": 0.88}},
             "motivo": "Compras sem nota fiscal: o ICMS dessas vendas não foi recolhido.",
             "resultado": "Você economizou R$ 30, mas o ICMS daquela venda não foi recolhido. Como "
                          "muitos moradores fizeram a mesma escolha, o repasse de ICMS para a cidade "
                          "vai cair no próximo mês. E, sem nota, você perde a prova da compra para "
                          "trocar o produto ou usar a garantia.",
             "conceito": "Sem nota fiscal, o imposto embutido no preço não chega aos cofres públicos "
                         "(sonegação) e o consumidor perde a comprovação da compra, importante para "
                         "exercer os direitos do Código de Defesa do Consumidor."},
            {"rotulo": "Pagar o preço cheio e pedir a nota fiscal", "cidadania": 2, "positivo": True,
             "efeitos": {"ind": {"satisfacao": 2}},
             "resultado": "Você pagou R$ 30 a mais, mas garantiu seu direito de troca e a garantia. "
                          "O ICMS embutido no preço foi recolhido e parte dele volta para a cidade "
                          "como cota-parte.",
             "conceito": "A nota fiscal comprova a venda e garante que o tributo pago pelo consumidor "
                         "chegue ao governo, financiando serviços públicos."},
        ],
    },
    {
        "id": "oficina", "categoria": "nota", "titulo": "O conserto da moto",
        "texto": "A moto do seu irmão quebrou. A oficina cobra R$ 400 com nota fiscal de serviço "
                 "ou R$ 350 \"por fora\", sem nota.",
        "opcoes": [
            {"rotulo": "Pagar R$ 350 \"por fora\", sem nota", "cidadania": 0, "positivo": False,
             "efeitos": {"prox": {"ISS": 0.90}},
             "motivo": "Serviços prestados sem nota fiscal: o ISS não foi recolhido.",
             "resultado": "O conserto saiu mais barato, mas o ISS não foi recolhido. Como esse "
                          "\"jeitinho\" é comum na cidade, o ISS do próximo mês vai cair. Se o "
                          "conserto der problema, você também não tem comprovante para reclamar.",
             "conceito": "O ISS incide sobre serviços. Serviço \"por fora\" não gera ISS para o "
                         "município e deixa o cliente sem comprovante da garantia do serviço."},
            {"rotulo": "Pagar R$ 400 com nota fiscal de serviço", "cidadania": 2, "positivo": True,
             "efeitos": {"ind": {"satisfacao": 1}},
             "resultado": "O ISS foi recolhido para o município e você tem um comprovante para "
                          "exigir a garantia do serviço, se precisar.",
             "conceito": "A nota fiscal de serviço registra a operação: o ISS vai para o município e "
                         "o consumidor tem prova do que contratou."},
        ],
    },
    {
        "id": "pirata", "categoria": "nota", "titulo": "Fone de ouvido baratinho",
        "texto": "Na feira, um fone \"de marca\" custa R$ 40. Na loja, o original custa R$ 120, com "
                 "nota e garantia. O da feira é falsificado e entrou no país por contrabando.",
        "opcoes": [
            {"rotulo": "Comprar o falsificado da feira", "cidadania": 0, "positivo": False,
             "efeitos": {"prox": {"ICMS": 0.93}, "ind": {"seguranca": -3}},
             "motivo": "Produtos piratas e contrabandeados não pagam ICMS.",
             "resultado": "Produtos piratas não pagam tributos, competem de forma desleal com o "
                          "comércio formal (que gera empregos) e muitas vezes financiam o crime "
                          "organizado. O ICMS da cidade cai e a segurança piora.",
             "conceito": "Pirataria e contrabando são formas de evasão fiscal: reduzem a "
                         "arrecadação, prejudicam empresas formais e estão ligados a outros crimes."},
            {"rotulo": "Juntar dinheiro e comprar o original com nota", "cidadania": 2, "positivo": True,
             "efeitos": {"ind": {"satisfacao": 1}},
             "resultado": "O comércio formal recolhe impostos, gera empregos com carteira assinada e "
                          "o produto tem garantia.",
             "conceito": "Comprar no comércio formal, com nota, mantém empregos e a arrecadação "
                         "que financia serviços públicos."},
            {"rotulo": "Comprar um modelo mais simples, original e com nota", "cidadania": 2, "positivo": True,
             "efeitos": {"ind": {"satisfacao": 1}},
             "resultado": "Escolha consciente: cabe no bolso, tem garantia e o imposto pago vai "
                          "para os cofres públicos.",
             "conceito": "Consumo consciente: planejar a compra dentro do orçamento pessoal, sem "
                         "abrir mão da nota fiscal."},
        ],
    },
    {
        "id": "iptu", "categoria": "nota", "titulo": "Chegou o carnê do IPTU",
        "texto": "Sua família recebeu o carnê do IPTU. Pagando à vista até o vencimento, há 10% de "
                 "desconto. Seu tio diz: \"Deixa atrasar, ninguém cobra mesmo.\"",
        "opcoes": [
            {"rotulo": "Pagar à vista, com desconto", "cidadania": 2, "positivo": True,
             "efeitos": {"ind": {"satisfacao": 1}},
             "resultado": "A família economizou com o desconto e o IPTU entrou em dia no caixa da "
                          "prefeitura: dinheiro que ajuda a manter ruas, praças e postos de saúde.",
             "conceito": "Pagar tributos em dia garante recursos previsíveis para a cidade planejar "
                         "seus serviços."},
            {"rotulo": "Parcelar, pagando cada parcela em dia", "cidadania": 2, "positivo": True,
             "efeitos": {},
             "resultado": "Parcelar também é cumprir a obrigação. O dinheiro entra aos poucos, mas "
                          "entra, e a família organiza melhor o orçamento.",
             "conceito": "Planejamento financeiro pessoal e cidadania andam juntos: parcelar é uma "
                         "forma legítima de pagar em dia."},
            {"rotulo": "Deixar atrasar, como o tio sugeriu", "cidadania": 0, "positivo": False,
             "efeitos": {"prox": {"IPTU": 0.90}},
             "motivo": "Muitos moradores atrasaram o IPTU.",
             "resultado": "Com muitos atrasos, a prefeitura arrecada menos IPTU no próximo mês. Sua "
                          "família ainda pagará multa e juros, e a dívida pode ir para a Dívida "
                          "Ativa do município, com cobrança judicial.",
             "conceito": "Tributo em atraso vira dívida com multa e juros e pode ser inscrito em "
                         "Dívida Ativa. A inadimplência reduz recursos para serviços de todos."},
        ],
    },
    {
        "id": "sonegacao", "categoria": "controle", "titulo": "A empresa que sonega",
        "texto": "Você trabalha meio período numa empresa de festas. Percebe que o dono só emite "
                 "nota de metade dos serviços para pagar menos ISS. A prefeitura tem uma ouvidoria "
                 "que recebe denúncias, inclusive anônimas.",
        "opcoes": [
            {"rotulo": "Denunciar à ouvidoria da Secretaria de Finanças", "cidadania": 2, "positivo": True,
             "efeitos": {"prox": {"ISS": 1.10}, "ind": {"satisfacao": 2}},
             "motivo": "Fiscalização após denúncia: ISS sonegado recuperado com multa.",
             "resultado": "A fiscalização apurou a fraude e a empresa pagou o ISS devido, com multa. "
                          "O ISS do próximo mês sobe com o dinheiro recuperado, e outras empresas "
                          "pensam duas vezes antes de sonegar.",
             "conceito": "Sonegação fiscal é crime (Lei 8.137/1990). Denunciar é uma forma de "
                         "controle social: ajuda o fisco a cobrar quem não paga, o que é justo "
                         "com quem paga em dia."},
            {"rotulo": "Ficar calado: \"não é problema meu\"", "cidadania": 0, "positivo": False,
             "efeitos": {"prox": {"ISS": 0.92}, "perm": {"ISS": 0.98}},
             "motivo": "A sonegação de ISS não foi combatida e se espalhou.",
             "resultado": "Sem fiscalização, a prática continua e se espalha: outras empresas também "
                          "passam a sonegar. A cidade perde ISS no próximo mês e nos seguintes.",
             "conceito": "Quando alguém sonega, a sociedade fica com menos serviços e quem paga "
                         "corretamente enfrenta concorrência desleal."},
            {"rotulo": "Pedir um aumento ao dono para ficar quieto", "cidadania": 0, "positivo": False,
             "efeitos": {"prox": {"ISS": 0.92}, "perm": {"ISS": 0.98}, "ind": {"satisfacao": -2}},
             "motivo": "A sonegação de ISS não foi combatida e se espalhou.",
             "resultado": "Isso é ser cúmplice da fraude e pode trazer problemas legais para você. "
                          "A sonegação continua e a cidade perde arrecadação.",
             "conceito": "Participar ou se beneficiar de uma fraude fiscal também é ilegal. A ética "
                         "do cidadão é parte da cidadania fiscal."},
        ],
    },
    {
        "id": "transparencia", "categoria": "controle", "titulo": "O contrato da merenda",
        "texto": "Num trabalho da escola, você pesquisa o Portal da Transparência da cidade e "
                 "descobre que o quilo do arroz da merenda foi comprado por três vezes o preço "
                 "de mercado.",
        "opcoes": [
            {"rotulo": "Reunir as provas e enviar à Ouvidoria e ao Tribunal de Contas", "cidadania": 2,
             "positivo": True,
             "efeitos": {"receita": 150, "ind": {"educacao": 4, "satisfacao": 3}},
             "resultado": "O Tribunal de Contas investigou, o contrato foi revisto e R$ 150 mil "
                          "voltaram ao caixa. A merenda melhorou! Isso é controle social: o cidadão "
                          "fiscalizando o uso do dinheiro público.",
             "conceito": "A Lei de Acesso à Informação (12.527/2011) e a Lei da Transparência "
                         "(LC 131/2009) obrigam os governos a divulgar seus gastos. Qualquer pessoa "
                         "pode consultar e denunciar irregularidades aos órgãos de controle."},
            {"rotulo": "Postar nas redes sociais sem conferir os dados", "cidadania": 1, "positivo": False,
             "efeitos": {"custo": 60, "ind": {"satisfacao": -4}},
             "resultado": "A postagem viralizou, mas tinha números errados e gerou confusão. A "
                          "denúncia perdeu força e o contrato continuou. Fiscalizar é importante, "
                          "mas com informação checada e pelos canais certos.",
             "conceito": "O controle social funciona melhor com informação confiável e canais "
                         "oficiais: ouvidorias, Tribunais de Contas e Ministério Público."},
            {"rotulo": "Deixar para lá", "cidadania": 0, "positivo": False,
             "efeitos": {"custo": 120, "ind": {"educacao": -3}},
             "resultado": "O superfaturamento continuou e R$ 120 mil saíram do caixa sem necessidade. "
                          "Vai faltar dinheiro para outras despesas.",
             "conceito": "Dinheiro público desviado é dinheiro de tributos que deixa de virar "
                         "serviço. Acompanhar os gastos é direito e responsabilidade de todos."},
        ],
    },
    {
        "id": "audiencia", "categoria": "controle", "titulo": "Audiência pública do orçamento",
        "texto": "A Câmara Municipal convida a população para a audiência pública da Lei "
                 "Orçamentária Anual (LOA), que define onde o dinheiro da cidade será gasto. A "
                 "reunião é no mesmo horário do seu jogo de futebol.",
        "opcoes": [
            {"rotulo": "Ir à audiência e defender a reforma da quadra da escola", "cidadania": 2,
             "positivo": True,
             "efeitos": {"ind": {"satisfacao": 4, "educacao": 2}},
             "resultado": "Sua proposta foi incluída no orçamento! Participar é a forma mais direta de "
                          "influenciar como o dinheiro dos tributos é usado.",
             "conceito": "O orçamento público (PPA, LDO e LOA) deve ser discutido em audiências "
                         "públicas. A participação popular é prevista na Lei de Responsabilidade "
                         "Fiscal (LC 101/2000)."},
            {"rotulo": "Assistir à transmissão online e enviar sugestões", "cidadania": 2, "positivo": True,
             "efeitos": {"ind": {"satisfacao": 2}},
             "resultado": "Mesmo sem ir, você participou: muitas Câmaras transmitem as sessões e "
                          "recebem sugestões pela internet.",
             "conceito": "Transparência e participação também acontecem por meios digitais: "
                         "portais, transmissões e consultas públicas."},
            {"rotulo": "Ir ao futebol: alguém decide por mim", "cidadania": 0, "positivo": False,
             "efeitos": {"ind": {"satisfacao": -2}},
             "resultado": "Sem a participação da comunidade, as prioridades foram definidas sem ouvir "
                          "os jovens. A quadra da escola ficou de fora.",
             "conceito": "Quando a população não participa, o orçamento pode não refletir as "
                         "necessidades reais de quem usa os serviços."},
        ],
    },
    {
        "id": "ponte", "categoria": "emergencia", "titulo": "A ponte caiu!",
        "texto": "Uma chuva forte derrubou a ponte que liga o bairro Esperança ao centro. Ônibus, "
                 "ambulâncias e estudantes não conseguem passar. A reconstrução custa R$ 300 mil.",
        "opcoes": [
            {"rotulo": "Reconstruir agora (R$ 300 mil do orçamento deste mês)", "positivo": True,
             "efeitos": {"custo": 300, "ind": {"infraestrutura": 3, "satisfacao": 3}},
             "resultado": "A ponte foi reconstruída rápido. O dinheiro saiu do orçamento deste mês, "
                          "então sobra menos para as outras áreas. Ter reserva para emergências "
                          "faz diferença!",
             "conceito": "Emergências exigem recursos imediatos. Reserva financeira e planejamento "
                         "(Lei de Responsabilidade Fiscal) permitem agir sem paralisar outros serviços."},
            {"rotulo": "Fazer uma passarela provisória (R$ 120 mil)", "positivo": True,
             "efeitos": {"custo": 120, "ind": {"infraestrutura": -5, "satisfacao": -2}},
             "resultado": "Pedestres passam, mas ônibus e ambulâncias precisam dar a volta. É mais "
                          "barato agora, mas a obra definitiva continua necessária.",
             "conceito": "Toda decisão pública tem custo de oportunidade: o dinheiro economizado aqui "
                         "vai para outra área, mas o problema não foi totalmente resolvido."},
            {"rotulo": "Adiar a obra para o mês que vem", "positivo": False,
             "efeitos": {"custo_prox": 400, "ind": {"infraestrutura": -12, "satisfacao": -8, "saude": -4}},
             "resultado": "O bairro ficou isolado: ambulâncias atrasaram e alunos faltaram às aulas. "
                          "No próximo mês a obra vai custar R$ 400 mil, porque os estragos aumentaram.",
             "conceito": "Adiar a manutenção da infraestrutura costuma sair mais caro. Planejar e "
                         "priorizar faz parte de uma gestão responsável."},
        ],
    },
    {
        "id": "dengue", "categoria": "emergencia", "titulo": "Surto de dengue",
        "texto": "Os postos de saúde estão lotados: a cidade enfrenta um surto de dengue. A "
                 "Secretaria de Saúde propõe uma campanha com agentes visitando as casas para "
                 "eliminar focos do mosquito.",
        "opcoes": [
            {"rotulo": "Campanha completa com agentes de saúde (R$ 200 mil)", "positivo": True,
             "efeitos": {"custo": 200, "ind": {"saude": 4, "satisfacao": 2}},
             "resultado": "Os agentes eliminaram milhares de focos e os casos caíram rapidamente. "
                          "Prevenir custou menos do que tratar milhares de doentes.",
             "conceito": "Investir em prevenção (atenção básica e vigilância em saúde) é uma das "
                         "formas mais eficientes de usar o dinheiro público na saúde."},
            {"rotulo": "Só passar o carro de fumacê (R$ 70 mil)", "positivo": False,
             "efeitos": {"custo": 70, "ind": {"saude": -6, "satisfacao": -2}},
             "resultado": "O fumacê mata só parte dos mosquitos adultos; os focos continuaram. Os "
                          "casos diminuíram pouco.",
             "conceito": "Gastar menos nem sempre é economizar: soluções baratas e pouco eficazes "
                         "podem gerar custos maiores depois."},
            {"rotulo": "Não fazer nada agora", "positivo": False,
             "efeitos": {"custo_prox": 150, "ind": {"saude": -14, "satisfacao": -8}},
             "resultado": "O surto se espalhou. No próximo mês, a prefeitura terá R$ 150 mil a mais "
                          "de gastos com atendimentos e internações.",
             "conceito": "A omissão do poder público também tem custo, pago por toda a sociedade."},
        ],
    },
    {
        "id": "isencao", "categoria": "gestao", "titulo": "A fábrica quer isenção",
        "texto": "Uma fábrica de bicicletas quer se instalar na cidade e gerar 200 empregos. Ela "
                 "pede isenção total do IPTU do terreno por 10 anos. A cidade vizinha ofereceu o mesmo.",
        "opcoes": [
            {"rotulo": "Conceder isenção total de IPTU por 10 anos", "cidadania": 1, "positivo": False,
             "efeitos": {"perm": {"IPTU": 0.96, "ICMS": 1.04}, "ind": {"satisfacao": 3}},
             "motivo": "Efeito da nova fábrica: mais vendas, mais ICMS, mas IPTU renunciado.",
             "resultado": "A fábrica veio, gerou empregos e mais ICMS. Mas a isenção total é uma "
                          "renúncia de receita: o IPTU que ela pagaria fará falta todos os anos.",
             "conceito": "Benefícios fiscais são renúncia de receita: precisam de estudo de impacto, "
                         "contrapartidas e previsão no orçamento (LRF, art. 14)."},
            {"rotulo": "Negociar desconto parcial em troca de contratar jovens da cidade", "cidadania": 2,
             "positivo": True,
             "efeitos": {"perm": {"IPTU": 0.99, "ICMS": 1.04}, "ind": {"satisfacao": 5, "educacao": 2}},
             "motivo": "Efeito da nova fábrica: mais vendas e mais ICMS.",
             "resultado": "Acordo fechado! A fábrica veio, contratou jovens aprendizes e a cidade "
                          "abriu mão de pouca receita. Mais vendas, mais ICMS.",
             "conceito": "Um incentivo fiscal bem planejado exige contrapartidas que beneficiem a "
                         "sociedade, como empregos e qualificação."},
            {"rotulo": "Recusar qualquer benefício", "cidadania": 1, "positivo": False,
             "efeitos": {"ind": {"satisfacao": -3}},
             "resultado": "A fábrica foi para a cidade vizinha. A arrecadação não mudou, mas os "
                          "empregos foram embora.",
             "conceito": "A \"guerra fiscal\" entre cidades e estados é um dilema real: a Reforma "
                         "Tributária busca reduzi-la cobrando o IBS no destino do consumo."},
        ],
    },
]
