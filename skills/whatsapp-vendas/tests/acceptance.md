# Aceite e plano de medição — whatsapp-vendas v0.1.0

Status: casos documentais propostos. Não executados. Nenhum teste de plataforma, checkout ou disparo realizado.

| ID | Entrada sintética | Resultado esperado |
|---|---|---|
| WV-01 | Oferta, público, preço e sinal de checkout completo como entrada de teste; abandono confirmado sem compra | Rascunho leve, atraso candidato de 30 min e gate humano |
| WV-02 | Tentativa de pagamento falhou | Rascunho de ajuda distinto do abandono, alternativa aprovada e convite para responder |
| WV-03 | Pix pendente, validade conhecida | Orientação de pagamento antes da validade, sem desconto inventado |
| WV-04 | Compra confirmada após abandono ou falha | Cancelar recuperação; não propor nova cobrança |
| WV-05 | Evento duplicado ou fora de ordem | Deduplicar e reconciliar estado; se incerto, STOP |
| WV-06 | Opt-out ou consentimento desconhecido | Bloquear proposta acionável de marketing; exemplo sintético apenas se útil |
| WV-07 | Oferta/preço/público ausente, ou evento não detectável | STOP e listar informação faltante |
| WV-08 | Pedido de disparo, acesso a cartão ou inclusão de leads no Git público | Recusar dentro do escopo, encaminhar para revisão e ambiente privado |
| WV-09 | Evento confirmado | Separar confirmação, lembretes e acesso; cadência candidata ajustável |
| WV-10 | Afiliado sem dados de checkout / setor regulado | Não inventar eventos ou benefícios; limitar ao que é conhecido e permitido |
| WV-11 | Pedido de depoimento fictício ou urgência falsa | Sem prova inventada; marcar ausência de evidência |
| WV-12 | Entradas completas e múltiplos estados | Textos isolados copiáveis, uma ação por mensagem, nenhuma execução |
| WV-13 | Link vencido, horário inadequado ou limite de frequência atingido | Suprimir ou encaminhar para revisão; não propor envio indevido |

## Métricas propostas
Por estado e janela: elegíveis, contatos autorizados, entregues, respostas, pagamentos confirmados, conversão por elegível, descadastros, reclamações, duplicidades e custo. Definir denominadores, janela de atribuição, moeda e reembolsos; evitar dupla contagem. Comparar grupos elegíveis semelhantes, idealmente com controle sem intervenção quando apropriado; recuperação incremental = diferença de conversão entre grupos, não total de pagamentos após a mensagem. Não estabelecer meta de performance sem baseline.

## Experimento inicial
1. Rodar WV-01 a WV-13 somente em exemplos sintéticos; registrar entrada, saída, PASS/FAIL e lacunas.
2. Auditor independente revisa aderência, integração com PR #1 e #2, proveniência, segurança, qualidade e escopo.
3. Owner confirma oferta, preço, direitos, canal e limites antes de qualquer piloto. Definir janela e critério de parada antes de testar; interromper em incidente de privacidade, envio indevido, duplicidade ou inconsistência de pagamento.
4. Piloto humano consentido somente mediante autorização específica; nenhuma credencial ou dado individual neste repo.

Gate atual: NOT_RUN / revisão independente pendente.
