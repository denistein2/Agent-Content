# Skills do Agent Content / Stein Technology — índice

Playbooks para agentes. Skill é método, não dado: lead, e-mail, telefone, preço
não confirmado e métrica de terceiro ficam no CRM privado (aba Leads do Space),
nunca aqui. O repositório é público.

**Regras que valem para todas:** nada envia, publica ou gasta sem aprovação do
Denis; postagem pausada desde 2026-12-10; uma frente por peça; ERP NOT READY
(sem piloto, integração ou data); vitrine é demo fictícia até o gate passar;
FunilMaker sem preço nem percentual; Agent Content sem preço até validação
validação comercial; sem automação não oficial de WhatsApp; nunca inventar métrica,
depoimento, cliente, preço, prazo ou garantia.

**Runtime:** as skills de marketing/comercial foram escritas para o Muse.
Caminhos `~/workspace/...`, `/opt/hatch/...` e ações do Space
(`artifact.invoke_action`) só existem lá. Em outro agente, os passos que
dependem disso viram checklist manual.

Auditoria de entrada: `docs/auditorias/AUDITORIA-SKILLS-MARKETING-COMERCIAL-2026-12-12.md`.

## Funil comercial

| Skill | Frente | Quando usar | Depende de |
|---|---|---|---|
| `posicionamento-icp` | todas (Loophoto fora) | Definir para quem cada frente existe antes de abordar | — |
| `geracao-de-leads` | todas (food service primeiro) | Gerar lote nicho × cidade, limpar, deduplicar e importar | posicionamento-icp |
| `qualificacao-diagnostico` | todas | Transformar diagnóstico em dor + tier + frente + prioridade; triagem de comentário/DM inbound | geracao-de-leads |
| `abordagem-whatsapp` | vitrine, Agent Content, FunilMaker | Montar a fila do dia e o primeiro toque para aprovação | qualificacao-diagnostico |
| `cadencia-outbound` | idem | Sequência multicanal de toques datados | abordagem-whatsapp (toque 0); escreve o registro de `PRECEDENCIA-CADENCIA.md` |
| `email-marketing` | idem | Proposta e follow-up por e-mail, um a um | qualificacao-diagnostico |
| `demonstracao` | idem (ERP sem data) | Amostra personalizada e roteiro de demo pela dor | qualificacao-diagnostico, landing-pages |
| `proposta-comercial` | idem | Proposta curta em PDF, só páginas do cliente | demonstracao |
| `negociacao-fechamento` | idem | Objeções, aceite e registro do fechamento | proposta-comercial |
| `pos-venda-retencao` | idem + Service Desk (MVP) | Onboarding, relatório mensal, risco de churn, expansão | negociacao-fechamento |
| `parcerias-indicacao` | todas | Parceiros (agência, contador, fornecedor) e pedido de indicação | posicionamento-icp |
| `metricas-revops` | todas | Placar semanal, conversão por estágio, motivo de perda, conversas vindas de conteúdo | só o contrato de registro (`PRECEDENCIA-CADENCIA.md` §2) |

## Conteúdo e mídia

| Skill | Frente | Quando usar | Depende de |
|---|---|---|---|
| `conteudo-social` | todas + bastidores | Post Threads/Instagram, avaliador, roteiro do dia, Insights, EXP-HORA, peça de conversão (opcional) | `analisador.md` (spec) |
| `../../skills/carrossel-com-imagens` | todas | Carrossel: foto real × personagem × animado (GIF/MP4) | conteudo-social, agent-content-carousel-studio |
| `agent-content-carousel-studio` | Agent Content | Carrossel com personagem recorrente (fonte do método) | — |
| `video-curto` | todas | Roteiro e geração de Reels/Shorts com verificação de frames | conteudo-social |
| `videos-verticais-com-arte-2d` | todas | Vídeo vertical 9:16 local com arte oficial 2D, sem 3D nem créditos: prévia, render, áudio, QA e entrega | video-curto |
| `economia-de-tokens-em-video` | todas | Economizar contexto, reaproveitar quadros por cena e retomar produção de vídeo 2D pelo estado | videos-verticais-com-arte-2d |
| `distribuicao-organica` | Agent Content | Estudar referências e comparar fotos com ilustrações em pares de carrosséis | engenharia-reversa-resultados, conteudo-social, agent-content-carousel-studio, carrossel-com-imagens, metricas-revops |
| `edicao-video` | todas + Loophoto (incubação) | Cortar, juntar, reenquadrar, legendar, tratar áudio | video-curto |
| `landing-pages` | uma por página | Bio, página de pilotos, vitrine demo, amostra de lead | posicionamento-icp |
| `trafego-pago` | uma por campanha | Só quando o orgânico já provou; teto combinado antes | landing-pages, abordagem-whatsapp |
| `seo-presenca-local` | Stein + diagnóstico de lead | Perfil no Google, avaliações reais, dor de presença | qualificacao-diagnostico |
| `domain-check` | Stein, leads, clientes | Disponibilidade e custo de domínio em 3 anos, estado do site do lead | — |

## Pipeline

```
posicionamento-icp → geracao-de-leads → qualificacao-diagnostico
  → abordagem-whatsapp / cadencia-outbound / email-marketing
  → demonstracao → proposta-comercial → negociacao-fechamento → pos-venda-retencao
conteudo-social → (comentário com palavra-chave) → triagem em qualificacao-diagnostico → abordagem no PV
metricas-revops lê tudo e devolve um ajuste por semana
```
