# Auditoria do Elevate Leads para o Agent Content

**10 de dezembro de 2026 · Revisão documental**

A página de divulgação e o prompt fornecido descrevem um CRM individual de prospecção. A análise cobre essas duas fontes. O comportamento do aplicativo instalado ainda precisa de validação. [Página original de Felipe Pereira no Muse](https://muse.ai/s/ganhe-o-prompt-do-crm-elevate-leads-wxy6xlxhxsx0xrqxnk/hLR4xHJmG3BLO6GQ_YzCKdQFRTNVv77Cg4YgB-czdhk)

## Decisão para o piloto

Aproveitar o fluxo Radar → Abordagem → Pipeline → Proposta, os roteiros editáveis, as notas de reunião compartilhadas com a proposta e a persistência no servidor. Antes de usar contatos reais, validar os quatro itens P0.

| Prioridade | Evidência na especificação | Correção e critério de aceite |
|---|---|---|
| P0 · Origem dos leads | O gerador de reserva cria nomes, telefones e perfis plausíveis. O selo pertence ao lote e a tabela de leads não exige a origem. | Em produção, uma falha devolve resultado parcial ou vazio. Em demonstração, identificar cada registro, desabilitar contato externo e excluir os exemplos dos indicadores. Testar a falha do provedor até o Kanban. |
| P0 · Diagnóstico | O Radar combina trechos de perfis e sites. Os roteiros podem inferir ausência de site, perda de vendas e urgência comercial. | Registrar fonte e data por fato. Se a busca não localizar o site, usar essa descrição. Fazer perguntas sobre conversão e capacidade. Conferir a regra também nos textos locais de reserva. |
| P0 · Isolamento | A abertura dispensa login próprio, mas a especificação prevê uma única linha de configurações e não explica o isolamento da instalação. | Documentar como o servidor identifica a conta ou instalação. Testar continuidade da conta A em outro aparelho e isolamento dos registros e configurações entre A e B. |
| P0 · Projeção financeira | O simulador usa faturamento bruto para estimar recuperação do investimento e a proposta prevê ganho líquido a partir do segundo mês. | Mostrar premissas, margem de contribuição e custos recorrentes. Com margem desconhecida, apresentar apenas receita projetada. Reproduzir as mesmas premissas no documento exportado. |
| P1 · Empresas já vistas | O servidor registra o lote antes da resposta. Uma tentativa após timeout muda a consulta e pode ocultar o primeiro lote. | Identificar a busca e recuperar o lote pelo mesmo identificador. Oferecer histórico consultável. Testar perda da resposta após gravação. |
| P1 · Pontuação | Preferências do vendedor e ajuste pseudoaleatório afetam o chamado score financeiro. | Exibir prioridade de prospecção com fatores observáveis. Deixar orçamento pendente de confirmação comercial. |
| P1 · Fechamento | Mover o card pode copiar estimativa para valor fechado. O resumo admite valor estimado e o modelo atende BRL e USD. | Confirmar valor, moeda, data e referência do aceite, preservando a proposta aceita. Separar totais por moeda e registrar perdas com motivo. |

### Exemplo do simulador

Com investimento de R$ 4.800, ticket de R$ 1.200 e quatro novos clientes por mês, a receita bruta incremental projetada é R$ 4.800/mês. Com margem hipotética de 40%, a contribuição é R$ 480 por cliente ou R$ 1.920/mês. A recuperação estimada ocorre após dez clientes, equivalentes a 2,5 meses nessa cadência, antes de custos recorrentes adicionais. O prazo depende da realização das premissas.

## Ajustes na página de divulgação

| Promessa | O que o prompt prevê | Ajuste sugerido |
|---|---|---|
| Abordagem, fechamento e assinatura automáticos | O operador abre o canal, envia a mensagem, exporta texto e marca o fechamento. | Descrever as ações do vendedor e as etapas assistidas pelo CRM. |
| Dez ou mais empresas reais por busca | O lote pode ser parcial, vazio ou simulado. | Informar até dez resultados por lote, conforme as fontes disponíveis. |
| Roteiros de e-mail | Os quatro formatos são WhatsApp, DM, follow-up e comentário. | Alinhar a lista de canais ou especificar assunto e corpo de e-mail. |
| Cinco etapas no destaque e seis na descrição | O prompt passa da reunião diretamente ao fechamento. | Incluir “Proposta enviada” e alinhar página, Kanban e contadores. |

## Piloto sugerido para a Stein

Começar com docerias de Porto Alegre. Qualificar encomendas, sinal, produção e retirada por conversa. Manter a fonte de cada resposta e registrar a próxima ação com data e canal. O botão de contato deve registrar o canal realmente utilizado. Ordenar o trabalho do dia pelos compromissos assumidos com cada lead.

**Abertura sugerida:** “Oi, tudo bem? Eu sou o Denis, da Stein Technology. Quando entra uma encomenda pelo WhatsApp, como vocês conferem no balcão o que já foi pago de sinal e o que falta receber na retirada?”

Separar implantação e mensalidade na proposta. Combinar com o piloto uma demonstração verificável, acompanhando uma encomenda da entrada do sinal até a retirada. Depois dos testes P0, validar um ciclo com empresa real, retorno combinado e resultado registrado antes de expandir para outros nichos.
