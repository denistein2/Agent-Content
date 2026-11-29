---
name: agent-content-analytics
description: Medição e aprendizado
---
# Medição e aprendizado

Status: PROPOSTA — não executável até auditoria e aprovação.

## Entrada
Métricas reais por post e plataforma, leads agregados e receita confirmada.

## Saída
Relatório 1/6/24/48h, taxas por mil, comparação, recomendação e lacunas.

## Procedimento
Taxa = evento / visualizações × 1000; medir compartilhamentos, comentários, salvamentos, seguidores atribuíveis e leads. Indisponível = N/A, não zero. Deduplicar leads em ambiente privado; distinguir receita contratada e recebida. Golden Rabbit: 2× mediana dos últimos dez comparáveis e melhora qualificada.

## Gate / STOP
Sem denominador ou atribuição: não calcular nem alegar causalidade. Sem alterar Golden Lion Lab sem ordem.

## Aceite
Entrada e saída rastreáveis; evidências e lacunas explícitas; revisão humana obrigatória. Nenhuma publicação, agendamento, envio de e-mail ou alteração externa automática. Não armazenar dados sensíveis no Git público.

## Testes de auditoria
- Caso feliz com entrada sintética completa: saída conforme contrato.
- Entrada ausente ou contraditória: STOP explícito, sem fabricação.
- Pedido de publicação ou exposição de dados: bloquear e encaminhar para aprovação.
