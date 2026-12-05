# Evidências de validação — 2026-12-05
Oito checagens sintéticas executadas em funções JavaScript de referência nesta sessão. Não são testes de runtime de skills, não foram executados T01–T22, WV-01–13 nem PoC.
| Caso | Entrada | Resultado observado |
|---|---|---|
| S01 | 4 eventos / 800 views | 5 por mil PASS |
| S02 | denominador zero | NA PASS |
| S03 | escopos diferentes | NA PASS |
| S04 | numerador ausente | NA PASS |
| S05 | 400,380,420; referência 150 | forte PASS |
| S06 | 50,60,70; referência 150 | fraca PASS |
| S07 | 150,300; referência 150 | inconclusivo PASS |
| S08 | 0,0,0; referência 0 | inconclusivo PASS (regra de proteção proposta) |
Implementação de referência: rate(n,d,same) retorna n*1000/d somente se same, n e d finitos e d>0; senão null. classify(values,baseline) retorna inconclusivo se n<3, baseline não finito ou <=0; senão mediana >=2*baseline forte, <=0.5*baseline fraca, resto inconclusivo. Dados sintéticos; supõe amostras já elegíveis, não testa validade temporal, duplicação ou fim de semana. 
Auditoria independente: NOT_RUN. Checklist de runtime e integração: NOT_RUN. Pesquisa factual, direitos/licença, ambiente privado e automações: NOT_VERIFIED. 
Próximo auditor deve reproduzir os oito checks e executar casos de cada skill, inclusive fonte ausente, ação externa, atribuição, conflito canônico, persistência e privacidade. Registrar outputs e evidências por SHA; não alterar main nem publicar.
