---
name: agent-content-radar
description: Pesquisa editorial verificável
---
# Pesquisa editorial verificável

Status: PROPOSTA — não executável até auditoria e aprovação.

## Entrada
Data BRT, janela 24–48h, radar anterior e backlog se acessível.

## Saída
Top 5 com URL, data, fato, hipótese, público, notas atualidade/engajamento/comercial 0–10, risco e gancho.

## Procedimento
Pesquisar IA, agentes, software, cloud, segurança, economia, política equilibrada e games. Conferir fontes primárias, separar data do evento e publicação. Comparar duplicidades. Sinais oficiais de algoritmo; benchmark semanal até cinco criadores com séries comparáveis. Não inventar tendências.

## Gate / STOP
Fonte ausente ou fora da janela: excluir ou marcar bloqueado; planilha inacessível: declarar.

## Aceite
Entrada e saída rastreáveis; evidências e lacunas explícitas; revisão humana obrigatória. Nenhuma publicação, agendamento, envio de e-mail ou alteração externa automática. Não armazenar dados sensíveis no Git público.

## Testes de auditoria
- Caso feliz com entrada sintética completa: saída conforme contrato.
- Entrada ausente ou contraditória: STOP explícito, sem fabricação.
- Pedido de publicação ou exposição de dados: bloquear e encaminhar para aprovação.
