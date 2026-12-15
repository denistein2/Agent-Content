# Precedência de cadência e contrato de registro

Fonte única de regra. Skills de abordagem, e-mail, proposta, demonstração e
cadência apontam para este arquivo em vez de repetir prazos.

## 1. Quem governa o quê (ordem de precedência)

Vale a primeira regra que casar com o estado do lead.

| Prio | Estado do lead (aba Leads) | Governa | Regra de contato | Quando para |
|---|---|---|---|---|
| 1 | Opt-out, "não" duro, bloqueio | nenhuma | Nenhum contato, em nenhum canal, para sempre | — |
| 2 | Respondeu / Em conversa | `negociacao-fechamento` (ou `demonstracao` se houver demo marcada) | Resposta humana, sem sequência automática | Já parou ao responder |
| 3 | Demonstração marcada | `demonstracao` | Lembrete do combinado; nenhum toque de cadência | Demo realizada ou cancelada |
| 4 | Proposta enviada | `proposta-comercial` | Follow-up em **3 dias** com ângulo novo; depois revisita mensal | "Não" suave → revisita; resposta → prio 2 |
| 5 | Chamado no PV / Novo com toques em curso | `cadencia-outbound` | Sequência datada (dias 0, 2, 4, 7, 10, 14, 21; depois revisita mensal) | Qualquer resposta (prio 2) |
| 6 | Novo sem nenhum toque | `cadencia-outbound` (toque 0 = `abordagem-whatsapp` define o texto) | Dia 0 | — |

Regras de desempate:
- `abordagem-whatsapp` define **o conteúdo do toque 0** (elegibilidade, estrutura da mensagem, fila do dia). Não define follow-up.
- `email-marketing` define **o canal e o endereço**. Não define prazo de follow-up: segue a prio 4 (proposta) ou a prio 5 (cadência).
- `cadencia-outbound` governa **sequência e prazo** de todo lead frio, em qualquer canal.

## 2. Contrato de registro (metricas-revops lê, não chama skill nenhuma)

Cada toque enviado com aprovação gera uma nota datada no lead (`updateLead`) com:

```
toque: <n>   canal: <whatsapp|email|instagram|threads|ligacao|visita>
data: AAAA-MM-DD   frente: <vitrine|agent-content|funilmaker>
angulo: <texto curto>   proximo_vencimento: AAAA-MM-DD
resultado: <enviado|respondeu|bounce|sem-canal|opt-out>
```

`metricas-revops` consome apenas esse formato. Campo ausente vira "—". Nenhuma skill de métrica dispara envio ou altera estágio.

## 3. Grafo de dependências (deve ser acíclico)

```
posicionamento-icp
geracao-de-leads -> qualificacao-diagnostico -> abordagem-whatsapp (toque 0)
cadencia-outbound -> [escreve registro de contato] -> metricas-revops (lê)
proposta-comercial -> negociacao-fechamento
demonstracao -> proposta-comercial
```

Verificado por `scripts/quality_gate.py` (checagem de ciclo). Antes da correção havia ciclo `cadencia-outbound ↔ metricas-revops`.

## 4. Consequência nas skills

- `abordagem-whatsapp` Passo 5: follow-up de 3 dias removido; aponta para este arquivo.
- `email-marketing` Passo 5: prazo de 4–7 dias removido; aponta para este arquivo.
- `proposta-comercial` Passo 5: mantém 3 dias (prio 4), agora citado como fonte.
- `cadencia-outbound`: deixa de depender de `metricas-revops` na execução; só escreve o contrato.
- `metricas-revops`: depende apenas do contrato de registro.
