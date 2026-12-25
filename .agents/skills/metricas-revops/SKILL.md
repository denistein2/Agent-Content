---
name: metricas-revops
description: "Métricas e RevOps leve da Stein: conversão por estágio do funil da aba Leads, aging, motivo de perda, win/loss simples, placar mínimo e revisão semanal de 30 minutos — só com número real do Space e dos registros do Denis. Usa quando o Denis pedir números do funil, onde está vazando, revisão da semana ou placar comercial. Nunca inventa métrica: sem dado é —, não zero."
argument-hint: "[período: semana|mês] [frente: vitrine|agent-content|funilmaker|todas]"
license: MIT
metadata:
  author: Stein Technology
  version: "1.0.1"
  created: "2026-12-12"
  updated: "2026-12-15"
---

# Métricas e RevOps Leve — Stein Technology

A função analytics/RevOps de empresa grande, em versão de 30 minutos por
semana para uma pessoa: saber onde o funil vaza, quanto tempo cada lead
fica parado e por que se perde — para decidir onde pôr a próxima hora do
Denis. Sem dashboard inventado: a fonte é o Space e o que foi registrado.

## Princípios (não negociáveis)

- **Só número real.** Métrica que não foi registrada não existe: campo
  vazio mostra "—", nunca zero, nunca estimativa disfarçada de dado.
- **Registrar antes de medir.** Conversão sem registro de toque, data e
  motivo é chute. Esta skill depende só do contrato de registro em
  `.agents/skills/PRECEDENCIA-CADENCIA.md`; não chama outras skills.
- **Benchmark é referência, não meta.** Taxas públicas de SMB (abaixo) são
  de funil majoritariamente inbound; lead frio de lista converte menos.
  O número que importa é o da Stein, medido semana a semana.
- Nada aqui envia, publica ou altera lead sozinho: medir e recomendar é
  autônomo; mudar estágio, fila ou processo é decisão do Denis.

## Fontes de verdade

- Funil e leads: Space `agent-content-deniss-tech`, `getState` (leads,
  estágios, notas, datas) via `artifact.invoke_action`.
- Registro de toque/resposta/motivo: `updateLead` (notas datadas).
- Cobranças e receita: aba Financeiro do Space (`createCharge`/`updateCharge`
  só registram valor que o Denis combinou).
- Lotes e triagem: `~/workspace/leads/`. Benchmark de referência:
  `~/workspace/auditoria-skills-2026-12-12/02-benchmark-marketing-comercial.md`.

Funil atual da aba Leads: Novo → Comentou → Chamado no PV → Respondeu →
Em conversa → Demonstração → Proposta → Cliente. Estoque em 2026-12-12:
11.594 leads, geração de 300/dia — topo superdimensionado; o gargalo é
abordagem/qualificação, e é isso que a medição tem que provar ou refutar.

## O placar mínimo (semanal e mensal)

Uma tabela, sempre no mesmo formato, por frente e total:

| Métrica | Semana | Mês | Fonte |
|---------|--------|-----|-------|
| Abordagens enviadas (toque 1) | | | registro de toque |
| Toques de follow-up | | | registro de toque |
| Respostas | | | estágio Respondeu |
| Conversas ativas | | | estágio Em conversa |
| Demonstrações realizadas | | | estágio Demonstração |
| Propostas enviadas | | | estágio Proposta |
| Fechamentos | | | estágio Cliente |
| Receita registrada | | | Financeiro |

Sem registro no período, a célula é "—" com a nota "sem registro", nunca 0.
Zero só quando houve registro e o resultado foi zero de verdade.

## Conversão por estágio

Calcular sobre coorte do período (leads que entraram no estágio no período),
não sobre o estoque total — estoque de 11.594 distorce qualquer taxa:

- **Abordado → Respondeu**: a taxa que a cadência move. Separar por canal
  do toque que gerou a resposta e por frente.
- **Respondeu → Em conversa**: qualidade da abertura e da qualificação.
- **Em conversa → Demonstração**: força da dor e da oferta de baixo atrito.
- **Demonstração → Proposta** e **Proposta → Cliente** (win rate).
- **Tempo médio por estágio** e **aging**: leads parados há 7/14/30 dias
  em cada estágio. Lead parado 30 dias em "Em conversa" é lead morto
  disfarçado — volta para revisita ou sai com motivo.

Referência SMB (First Page Sage/Salesforce, funil inbound): Lead→MQL
30–40%, MQL→SQL 13–20% (maior vazamento), SQL→Oportunidade ~42%,
Oportunidade→fechamento 28–35%. Usar só como sanity check de ordem de
grandeza, com a ressalva escrita ao lado: frio converte menos.

## Conversas vindas de conteúdo

- Sinal de conteúdo (salvamento, compartilhamento, comentário) não é estágio:
  só "Comentou" conta como entrada no funil, e só com o comentário registrado.
- Conversa qualificada atribuída a um post exige evidência (palavra-chave no
  comentário ou no direct, origem declarada ou UTM). Sem evidência, não há
  atribuição; seguidor novo não é comprador.
- Métrica proposta para comparar métodos de conteúdo: conversas qualificadas
  por 1.000 visualizadores (ou alcance), com o mesmo denominador por canal e
  coorte. Denominador ausente, zero ou de escopo diferente = "—", nunca zero.
- Até existir campo próprio no Space, a origem (post e data) vai no texto da
  nota do lead; o formato do contrato de registro não muda sem decisão do Denis.

## Motivo de perda e win/loss

Todo lead que sai do funil sem fechar recebe **um** motivo, registrado na
nota com data. Taxonomia curta e fechada:

- `sem-resposta` — cadência completa sem nenhum sinal.
- `sem-orcamento` — dor real, sem verba agora.
- `ja-tem-sistema` — já usa concorrente/planilha e está satisfeito.
- `timing` — "agora não" com porta aberta (vai para revisita mensal).
- `decisor` — quem respondeu não decide e não apresentou quem decide.
- `preco` — proposta vista e recusada pelo valor.
- `concorrente` — fechou com outro (registrar qual, se dito).
- `outro` — com uma linha explicando; "outro" repetido vira categoria nova.

Win/loss simples: para cada fechamento e cada perda em Proposta, uma linha
— frente, dor, o que decidiu. Uma vez por mês, reler as linhas e dizer o
padrão em voz alta para o Denis. Sem motivo registrado, não há aprendizado;
"perdemos" sem porquê é só estoque diminuindo.

## Revisão semanal (30 minutos, mesmo roteiro)

1. **Placar**: preencher a tabela da semana; comparar com a anterior só
   onde há registro dos dois lados.
2. **Onde vazou**: estágio com pior conversão ou maior aging; nomear a
   causa provável com evidência (canal morto, ângulo fraco, fila maior que
   a capacidade, diagnóstico raso) — hipótese marcada como hipótese.
3. **Fila**: quantos toques vencem na próxima semana vs capacidade real
   (~20 abordagens/dia). Fila maior que a capacidade = cortar entrada nova,
   nunca follow-up.
4. **Uma decisão**: um único ajuste para a semana seguinte (ângulo, canal,
   priorização, tamanho da fila, pausar geração) com dono e data de revisão.
   Cinco ajustes de uma vez não ensinam nada.
5. Registrar a revisão em nota datada (arquivo em `~/workspace/leads/` ou
   nota do Space) para a próxima comparar com fato, não com memória.

## Higiene do funil (o RevOps do dia a dia)

- Estágio só muda com fato registrado (envio confirmado, resposta, demo,
  proposta, fechamento, perda com motivo). Nunca mover para "organizar".
- Nota de toque sempre com data, canal, nº do toque e próximo vencimento —
  sem isso não há aging nem conversão por toque.
- Lead duplicado, descartado ou opt-out sai das contagens de estoque ativo
  e fica registrado como tal; estoque ativo é o número que se reporta.
- Frente registrada em cada lead abordado: sem frente, não há conversão
  por frente — e frentes nunca se misturam na leitura (vitrine/ERP,
  Agent Content, FunilMaker têm dores e ciclos diferentes).

## O que pedir de mudança no Space (proposta, não existe ainda)

Não prometer nem fingir que existe. Quando o Denis aprovar editar o Space,
pedir nesta ordem:

1. Estágio **Qualificado** entre Novo e Chamado no PV (separa frio de lista
   de quente de comentário/diagnóstico forte — é o MQL→SQL da Stein).
2. Estágio **Perdido** com campo de motivo (taxonomia acima) e data.
3. Data de entrada por estágio (habilita aging e velocidade de funil).
4. Pós-venda depois de Cliente: Onboarding → Ativo → Expansão (hoje
   "Cliente" é beco sem saída e retenção não é medida).
5. Contador de toques por lead e próximo vencimento visível na fila.

Até lá, tudo isso vive nas notas datadas do lead — e a medição declara
essa limitação em vez de escondê-la.

## O que esta skill nunca faz

- Inventar métrica, conversão, receita ou benchmark como se fosse da Stein;
  preencher vazio com zero ou estimativa sem rótulo.
- Calcular taxa sobre o estoque total para inflar ou esconder resultado.
- Mudar estágio, fila, cadência ou processo sem decisão do Denis.
- Prometer que estágio/campo novo do Space já existe.
- Virar relatório bonito sem decisão: toda revisão termina com um ajuste
  datado ou com "manter, porque o número X sustenta".
