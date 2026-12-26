# Alterações no Space Agent Content — 22/12/2026

Registro retroativo das alterações feitas no Space `agent-content-deniss-tech`
(aba Vender > Leads) em 22/12/2026, a pedido do Denis. Regra definida por ele
neste dia: toda alteração no Space também vira PR no GitHub; a decisão é do
Human Gate. Este documento é só registro — nenhum código do repo foi alterado.

## 1. Aba Leads em colunas (kanban), filtros e importação

- **Motivo:** Denis relatou que o Space estava ruim: sem filtros, leads novos
  enterrados, sem botão de importar visível.
- **O que mudou:** colunas por estágio do funil (Novo → Comentou → Chamado no
  PV → Respondeu → Em conversa → Demonstração → Proposta → Cliente, Descartado
  no fim) com rolagem horizontal, contagem real por coluna e arrastar o card
  pela alça para mudar o estágio; filtros visíveis no topo (busca por nome,
  pessoa, telefone, @ e notas, estágio, origem/canal e lote de importação,
  combináveis, com contagem e "Limpar filtros"); últimos importados sempre
  primeiro em cada coluna e na lista, 30 cards por coluna com "Carregar mais";
  botão grande "Importar leads" no topo da aba.
- **Verificação:** os leads existentes ficaram intactos; a busca pela fila do
  dia retornou os leads da fila na coluna Novo; mover um lead de estágio
  atualizou as colunas com confirmação; limpar filtros restaurou todos os
  leads com o lote mais recente no topo; o filtro pelo lote anterior retornou
  os leads daquele lote.
- **Ressalva:** o gesto físico de arrastar não foi executado na sessão de
  teste (a ferramenta não tem gesto de drag); ele usa o mesmo caminho de
  mudança de estágio verificado pelo seletor do card.

## 2. Campo Objeção com mensagem sugerida automática

- **Motivo:** lead respondeu "não temos interesse"; Denis pediu campo de
  objeção no CRM: selecionar a resposta e aparecer a mensagem sugerida.
- **O que mudou:** no detalhe do lead, seleção de objeção (Não temos
  interesse, Agora não, Depois do dia 5, Já tenho sistema, Quanto custa, Manda
  material, Sem resposta, Outro com texto livre); ao selecionar, a mensagem
  sugerida aparece automaticamente, personalizada com nome do negócio/cidade,
  editável, com botão "Copiar mensagem"; a objeção salva em campo próprio com
  data, sem apagar notas, vira selo no card e filtro na aba com contagens.
  Mensagem-modelo de "não temos interesse": agradecer, não insistir, deixar a
  porta aberta com próximo passo leve, sem preço.
- **Verificação:** selecionar "Não temos interesse" mostrou a mensagem
  personalizada; copiar confirmou com toast; salvar gerou o selo no card com
  notas preservadas; após recarregar, o filtro mostrou a contagem e reabrir o
  lead exibiu a objeção salva com data. Auditoria limpa, mobile sem overflow.

## 3. Gerenciamento de colunas do funil

- **Motivo:** Denis pediu adicionar coluna, editar nome etc.
- **O que mudou:** botão "Gerenciar colunas" abrindo painel com as colunas na
  ordem atual; adicionar com nome e posição, renomear, reordenar
  (subir/descer), arquivar/desarquivar e excluir com confirmação — se a coluna
  tiver leads, escolhe-se para onde eles vão antes, nenhum lead é apagado
  junto. Colunas padrão editáveis como as demais. Mudanças persistem e
  refletem no kanban, no filtro de estágio e no seletor do card.
- **Verificação:** criar coluna, renomear para "Aguardando retorno", reordenar,
  arquivar/desarquivar, excluir coluna vazia com confirmação, mover lead para
  a nova coluna e excluir movendo o lead de volta ("1 lead movido"). Leads
  intactos antes e depois.

## 4. Links de WhatsApp reusando a mesma aba

- **Motivo:** cada clique no WhatsApp de um lead abria uma aba nova,
  acumulando abas ao chamar vários leads seguidos.
- **O que mudou:** links/botões de WhatsApp passaram a usar target nomeado
  fixo, reusando a mesma aba do WhatsApp Web e só trocando a conversa; um
  único caminho de abertura por clique; mensagem pré-preenchida e telefone
  mantidos.
- **Ressalva:** o reuso real da aba depende do navegador e não foi provado na
  sessão de teste; nenhum link foi clicado para enviar mensagem. Confirmação
  pendente no navegador do Denis.

## Guardrails mantidos

- Nenhuma mensagem enviada a lead nenhum em nenhuma das alterações.
- Dados preservados: todos os leads, notas, objeções, Oportunidades e demais
  abas.
- Nada mergeado ou fechado por esta PR; a decisão é do Human Gate.
