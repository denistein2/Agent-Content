# AC-P0-RECOVERY-001 — handoff sanitizado

**Veredito global: PARTIAL/BLOCKED** · 08/12/2026 · America/Sao_Paulo

A branch isolada `fix/ac-p0-recovery-001` adiciona o fluxo manual reproduzível para descoberta factual, revisão, métricas comparáveis, exportação e recuperação. Foi executada em cima da main `c9419117b2e03c30ab25bd3bc39c3c0cfac593b8`. A main de 05/12 era `9e6a59f1fc9d839027069ba14959bbc5afb8c1e8`. O aplicativo atual está fora do Git; o novo fluxo valida as entregas do operador.

| P0 | Resultado e evidência | Gate seguinte |
|---|---|---|
| 01 | `BLOCKED`. Diffs de #1–#11 inventariados e auditados. `INDEPENDENT_REVIEW_PENDING`. | Auditor independente confronta achados, histórico e mudança entregue. |
| 02 | `BLOCKED`. Cinco decisões canônicas registradas como `DECISION_REQUIRED`. | Mantenedor confirma fonte, escopo e autorização. |
| 03 | `FIXED_VERIFIED` no ensaio de custódia. Uma revisão sintética privada foi gravada, baixada, comparada e restaurada com manifesto e PDF legível. | Operador repete a leitura para toda entrega real que arquivar. |
| 04 | `PARTIAL`. Descoberta ao vivo, evidências classificadas e rankings sem preenchimento artificial. As origens e a verificação direta ainda têm lacunas. | Operador completa a cobertura e verifica comunidades na interface oficial. |
| 05 | `BLOCKED`. Lab lido em modo somente leitura. Os quatro experimentos não tiveram vínculo com publicação ou observação no arquivo consultado. | Mantenedor aponta a fonte operacional e a calculadora validada para GL-20261205. |
| 06 | `PARTIAL`. Regressão executada, stage e recuperação verificados, com gates faltantes explícitos. | Rodar o ciclo real com fontes aprovadas, métricas e revisão, e conferir recibo persistente. |

## Operação e rollback

Comece no [contrato diário](../../../skills/editorial-recovery/SKILL.md) e use os [comandos verificados](AC-P0-RECOVERY-001-TEST-REPORT.md). A [auditoria](AC-P0-RECOVERY-001-AUDIT.md) contextualiza as PRs, e a [matriz](AC-P0-RECOVERY-001-DECISIONS.md) identifica quem decide. Registre revisão e transferência em ambiente privado. O recibo do teste persistente e os arquivos PDF e Markdown do handoff integral são entregues diretamente ao mantenedor.

A correção usa uma entrada manual. Caso precise interromper sua adoção, deixe de invocar o CLI e mantenha revisões e recibos para auditoria. Em caso de futura integração, um revert revisado pode retirar a entrada do fluxo sem apagar a cadeia de custódia. Nesta missão, nenhuma ação alterou a main, a publicação editorial, as automações ou a Golden Lion Lab.
