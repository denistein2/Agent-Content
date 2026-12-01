# KB operacional — estados comerciais em WhatsApp e DM

Status: referência candidata, não validada em operação.

## Proveniência e limites
Síntese operacional original elaborada em 01/12/2026 a partir de dois documentos fornecidos pelo mantenedor: SKILL (2).md e KB-whatsapp-vendas.md, que atribuem o método a Alan Nicolas / Academia Lendár[IA]. A fonte primária e a licença não foram verificadas. Os documentos originais, transcrições, citações literais e exemplos de curso não são republicados neste Git público. Não implica endosso ou licença sobre material de terceiros. A base recebida declara lacunas nos textos e cadências completos. As hipóteses abaixo não são resultados medidos nem regras universais.

## Modelo de estados observáveis

| Sinal | Interpretação possível | Objetivo | Atraso candidato |
|---|---|---|---|
| Inscrição confirmada | Interesse recente | Confirmar e orientar | Imediato |
| Evento agendado | Inscrição não garante presença | Lembrar valor e horário | Véspera, dia, cerca de 1h antes, início; reduzir conforme preferência |
| Evento iniciando | Momento de acesso | Enviar link válido | Próximo do início |
| Checkout iniciado sem conclusão | Pode haver dúvida, interrupção ou erro | Perguntar se precisa de ajuda | 30 min após abandono confirmado |
| Pagamento falhou | Tentativa registrada; motivo pode ser desconhecido | Oferecer suporte ou alternativa aprovada | Próximo da falha, após confirmar estado |
| Pix/boleto pendente | Pagamento ainda não confirmado | Orientar sobre validade e alternativas autorizadas | Antes do vencimento, sem duplicar contato |
| Interesse esfriou | Baixa atividade, causa desconhecida | Reabrir conversa com valor útil | Intervalo maior, definido em teste |
| Pagamento aprovado | Compra confirmada | Encerrar recuperação e encaminhar entrega | Cancelar recuperação imediatamente |
| Opt-out | Preferência de não receber marketing | Suprimir contato comercial | Imediato |

A sequência relativa de intenção sugerida pela fonte é tentativa de pagamento, meio pendente, checkout incompleto, inscrição sem presença e nutrição. Não atribuir percentuais de conversão a essa ordem. Uma mesma pessoa pode mudar de estado; verificar estado mais recente, elegibilidade e autorização antes de qualquer contato futuro.

## Contrato de eventos proposto (não implementado)
Os nomes abaixo são internos e hipotéticos; adaptar a eventos reais verificados do provedor. lead.created, lead.qualified, event.registered, event.started, checkout.started, checkout.abandoned, payment.failed, payment.pending, payment.approved, marketing.opted_out. Para cada evento: identificador opaco em ambiente privado, origem, instante, estado atual, deduplicação e evidência de transição. Nunca registrar cartões, CPF, telefone, e-mail, conversas ou leads no Git público.

## Regras de decisão
- Abandono não equivale a objeção comprovada. Falha não autoriza desconto nem permite concluir por que o pagamento falhou.
- Respeitar a finalidade autorizada, preferência de canal, limite de frequência, horários, políticas da plataforma e legislação aplicável. Validar antes de ativar; este documento não certifica conformidade jurídica.
- Link de evento separado da agenda é hipótese de organização; link de pagamento deve ser legítimo e aprovado. Nunca solicitar dados de cartão ou credenciais por mensagem.
- Opt-out de marketing, compra concluída, estado desconhecido, evento duplicado, prazo vencido ou fonte inconsistente impedem recuperação automática. Atendimento transacional tem avaliação própria.
- Priorizar suporte, clareza e uma ação por mensagem. Reengajamento precisa de permissão e valor; não insistir indefinidamente.

## Integração futura
Sales fornece oferta e qualificação; ERR formula hipótese; WhatsApp Vendas prepara planos e textos; Analytics mede resultado incremental em dados agregados. Nenhum fluxo automático foi construído. Primeiro experimento: simulação com dados sintéticos, auditoria, confirmação de oferta e consentimento; somente depois propor piloto humano separado.
