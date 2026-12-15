# Handoff — AC-THREADS-SKILL-REVIEW-001 — 2026-12-01

## Contexto

Revisão incremental da skill `agent-content-threads` (v0.1.0, salva no Claude em 01/12) a partir da auditoria do ChatGPT (`STEIN-THREADS-SKILL-AUDITORIA`, achados F01–F07). Base comparada: `main` em `9e6a59f` e as branches `docs/golden-lion-skills` (PR #1), `docs/err-2026-11-30` (PR #2), `docs/stein-business-radar-001` e `docs/whatsapp-vendas-2026-12-01`.

## O que mudou (v0.1.0 → v0.2.0)

| Achado | Mudança |
|---|---|
| F01 EXP-HORA | Vira piloto de triagem; programado × válido; sorteio dos textos; registro de dia da semana, posição, distância do âncora, atraso e eventos; 13h marcado como vizinho do âncora; regra forte/fraca/inconclusivo com n ≥ 3 |
| F02 Denominador | Tabela de fórmulas; NA obrigatório; × típico só legível e na mesma idade; métrica principal = views brutas em 24 h; sem extrapolação |
| F03 Atribuição | Métricas por post separadas da conta; venda só com UTM, palavra-chave ou origem declarada no CRM |
| F04 Fontes | Tabela de fonte canônica por tipo de informação; regra de conflito; saída PARCIAL; sem gravação não bloqueia |
| F05 IDs | `post_id = TH-AAAAMMDD-HHMM`; status com adiado/cancelado; chave `post_id` + `checkpoint`; `aprovacao_ref` |
| F06 Carga | Prioridade conversa > âncora > teste; regra de parada (reduz para 4 slots); uma variável por experimento |
| F07 Radar | Tipo de fonte (norma, regulamento, proposta, notícia, interpretação), publicação × vigência, atemporal × novidade |
| Árvore real | Pasta do dia alinhada a `content/AAAA/MM/DD/` (Golden Lion); handoffs com as skills irmãs; métricas privadas fora do repo |

## Preservado sem mudança

Calendário e pilares da linha editorial, série "Dia X de 31", âncora às 12:15, bio e funil de 30/11, preços, comandos A/B/C, desenho A/B de horas pares e ímpares, regra de não publicar nem enviar nada.

## Correção feita na própria skill

A v0.1.0 dizia "~4 amostras por hora" no piloto de 8 dias. Separando fim de semana, o máximo é **3 dias úteis + 1 de fim de semana** por hora (02 a 09/12). Com 10 dias (02 a 11/12), cada hora tem 4 dias úteis, todos em dias da semana diferentes.

## Decisões pendentes (Denis)

- D1 — Pasta do roteiro: `content/AAAA/MM/DD/roteiro-threads.md` (alinha com o Golden Lion) ou `roteiro/AAAA-MM-DD.md`.
- D2 — Duração do piloto de horários: 8 ou 10 dias.
- D3 — Publicar esta branch e abrir PR (exige permissão de escrita no repo).

## Não feito

Nenhum teste executado contra a v0.2.0. Nenhum commit, push, PR, publicação, agendamento ou DM. Os documentos privados do projeto Claude não foram copiados para o repo.

## Próximo gate

Denis decide D1–D3 → atualiza a skill salva no Claude → roda T07, T13 e T16 no primeiro uso real → piloto de horários começa só com data aprovada.
