# AC-P0-RECOVERY-001 — decisões pendentes

## Precedência

Aprovação datada do responsável na fonte autorizada prevalece dentro do escopo que ela governa. A PR #5 identifica o projeto Claude AgentContent como fonte de linha, funil e protocolo do Threads, e o Drive como fonte para análises e Insights. A main de 07/12 é referência do rebuild comercial do aplicativo. Os drafts editoriais #1–#7 registram propostas e dependências. Uma proposta de funil, meta, preço ou piloto continua condicionada à fonte aprovada, mesmo quando sua PR é a mais recente.

| ID do gate | Evidência A | Evidência B | Impacto e estado | Responsável |
|---|---|---|---|---|
| `funnel` | #1, README, seções Meta/Ofertas/Funil, propõe atração → conexão → autoridade → captura → venda | #5, SKILL, Fontes e autoridade e T12, registra divergência e precedência do funil de 30/11. Originais privados indisponíveis nesta leitura. O funil do rebuild tem escopo de produto. | `DECISION_REQUIRED`. Bloquear CTA de conversão dependente de preço/oferta/funil. | Mantenedor editorial |
| `script_path` | #5, HANDOFF D1 e SKILL A, registra `content/AAAA/MM/DD/roteiro-threads.md` | #5, HANDOFF D1, mantém `roteiro/AAAA-MM-DD.md` como alternativa | `DECISION_REQUIRED`. Custódia da suíte usa revisão local e privada, sem migrar roteiros. | Mantenedor editorial |
| `pilot_duration` | #5, HANDOFF D2, 8 dias | #5, HANDOFF D2 e #7 INTEGRATION D2, 10 dias como candidato | `DECISION_REQUIRED`. A escolha muda amostra em dias úteis. O guia da #11 pertence ao piloto do aplicativo. | Mantenedor editorial |
| `observation_windows` | #1 e #7 propõem 1/6/24/48h; #5 descreve 1/24/48h, EXP-HORA em 24h com tolerância | #2 usa 24/72h no caso, #6 prevê 1/24/72h no PoC de carrossel | `DECISION_REQUIRED`. O CLI exige checkpoints e tolerância por protocolo aprovado, sem conjunto padrão. | Mantenedor e responsável por Analytics |
| `threads_scope` | #1 radar amplo, copywriter separa tag, comunidade e Trending Now | #5, SKILL A.4, restringe os tópicos daquela rotina editorial; #7, AGENTS e INTEGRATION D4, propõe separar radar amplo da âncora | `DECISION_REQUIRED`. O radar produz candidatos. O rascunho separa assunto, tag, comunidade formal, público e motivação; interface oficial ausente mantém `NOT_VERIFIED`. | Mantenedor editorial |

Para mudar um estado, registre referência opaca da aprovação, timestamp, autoridade e valor aprovado. As hipóteses comerciais e os números do Lab ficam em custódia privada. Nenhum protocolo recebe um padrão comercial ou operacional neste conjunto de mudanças.

## Evidência adicionada à main durante a execução

`670c7ac:analisador.md`, §§3.3 e 7, documenta CTA com palavra-chave e teto de volume planejado no Space. Este documento ajuda a delimitar o escopo atual de produto. Ele não comprova a versão integral do funil histórico de 30/11 nem define duração, cadência ou autorização do EXP-HORA. A aprovação do piloto deve reconciliar capacidade e volume com essa regra vigente.
