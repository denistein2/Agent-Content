# Proposta: orquestrador central (sem remover competências)

Status: proposta para aprovação do Denis. Nenhuma das 20 skills é removida.

Papel do orquestrador: decidir **qual skill usar agora** e **em que ordem**,
com base no estado do lead e na fila do dia. Não executa envio.

Entrada: estado do lead (aba Leads), fila do dia e capacidade operacional
(ver `CAPACIDADE-GERACAO-LEADS.md`).
Saída: uma ação por lead, com a skill responsável e o motivo.

Roteamento (ordem de precedência de `.agents/skills/PRECEDENCIA-CADENCIA.md`):
1. opt-out → nenhuma ação
2. conversa ativa → `negociacao-fechamento` (ou `demonstracao`)
3. demonstração marcada → `demonstracao`
4. proposta enviada → `proposta-comercial`
5. lead frio em cadência → `cadencia-outbound`
6. lead novo → `qualificacao-diagnostico`, depois `abordagem-whatsapp` (toque 0)

Restrições: o orquestrador não envia mensagem, não altera preço ou condição
comercial e não publica conteúdo. Cada saída passa por aprovação do Denis.
