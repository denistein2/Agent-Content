# Proposta: controlar geração de leads pela capacidade operacional

Status: proposta. Não altera a automação de produção existente (cron
`leads-diarios-0700`) nem seus jobs.

Princípio: gerar lead só até o limite que a equipe consegue atender com
qualidade. Lead gerado sem capacidade de atendimento vira fila morta.

Parâmetros a definir pelo Denis (sem valores inventados aqui):
- capacidade diária de abordagem por pessoa do time;
- capacidade de demonstração e de atendimento técnico por semana;
- limite de leads novos em fila = capacidade semanal × fator de segurança.

Regra proposta: quando a fila de leads "Novo sem toque" passar do limite,
a geração pausa e o relatório semanal avisa. A retomada exige decisão do Denis.
Métrica de controle: leads em fila vs. capacidade, lidos do contrato de registro.
