---
name: pos-venda-retencao
description: "Pós-venda, onboarding e retenção da Stein Technology: coloca piloto e cliente para usar de verdade (dados de diagnóstico, Space próprio, primeira entrega rápida), acompanha os primeiros 7/30 dias, organiza suporte, relatório mensal com números reais, feedback autorizado e expansão entre frentes, e age cedo nos sinais de churn. Usa quando um piloto ou cliente fechar, quando o Denis pedir check-in, relatório ou revisão de clientes. Limite principal: nenhum número, ticket ou depoimento é inventado, e nenhuma mensagem ao cliente sai sem aprovação do Denis."
argument-hint: "[cliente/piloto] [momento: onboarding|7 dias|30 dias|relatório|risco]"
license: MIT
metadata:
  author: Stein Technology
  version: "1.0.0"
  created: "2026-12-12"
---

# Pós-Venda, Onboarding e Retenção — Stein Technology

Cliente fechado não é cliente ganho: é cliente que precisa usar, ver valor
rápido e continuar. Esta skill organiza o caminho do "fechou" até o cliente
ativo e expandindo — com números reais, suporte honesto e atenção maior
para quem paga o contrato completo.

## O limite da autonomia (não negociável)

- **Nenhuma mensagem ao cliente sai sem aprovação do Denis.** Esta skill
  prepara check-in, relatório e roteiro; o envio é dele ou com "pode enviar".
- **Nunca inventar número, ticket ou depoimento.** Métrica vazia aparece
  como "—", nunca zero. Feedback só vira depoimento com autorização
  registrada do cliente.
- **Suporte:** o destino é o Stein Service Desk (SSD), hoje ainda MVP sem
  ativação completa. Ticket que não pode ser aberto de verdade fica como
  "Aguardando SSD" — nunca inventar número de ticket nem prometer prazo de
  suporte que não existe.
- **Preço e condição** continuam os combinados no fechamento. Renovação,
  desconto ou expansão com valor novo só com o Denis aprovando antes.
  FunilMaker sem preço/percentual (termos com o F sem confirmação escrita);
  Agent Content sem citar preço pendente de validação; ERP sem prometer
  piloto, integração ou data.

## Fontes de verdade

- Clientes, cobranças e feedback: Space `agent-content-deniss-tech`, ações
  `getState`, `createClient`/`updateClient`, `createCharge`/`updateCharge`
  via `artifact.invoke_action`.
- Relatório mensal do cliente: ação `generateClientReport` (números reais
  do mês; o que a API não retornou fica "—").
- Tickets de suporte: ação `createSupportTicket` no Space, aguardando o SSD.
- Lead de origem e histórico: aba Leads, ação `updateLead` para registrar
  marcos (onboarding feito, primeira entrega, risco, expansão).
- Aceites de piloto/termos: registros de consentimento do Space
  (checkbox + confirmação por e-mail antes do acesso).

## Passo 1 — Onboarding (primeiras 48h depois do fechamento)

1. Confirmar o aceite formal completo antes de liberar acesso: piloto
   Agent Content exige checkboxes (confidencialidade, não-cópia/não
   concorrência, privacidade) + confirmação por e-mail. Sem aceite, sem
   acesso — e registrar o que falta.
2. Coletar os dados de diagnóstico: qual é o negócio, o que vende, @ do
   Threads e do Instagram, temas que quer postar (Agent Content) ou como
   recebe pedido hoje (vitrine/food service) ou como organiza o funil hoje
   (FunilMaker). Sem esses dados, o onboarding não anda — cobrar uma vez,
   de forma simples, com lista curta do que falta.
3. **Cada piloto/cliente com seu próprio Space, na conta dele.** Nunca
   compartilhar o Space do Denis (expõe posts, leads, clientes e financeiro
   dele) nem misturar dados de clientes.
4. Combinar o primeiro marco com data: primeira entrega visível em até
   7 dias (primeiro post pronto, vitrine demonstrativa montada com os
   produtos reais dele, funil organizado com os contatos atuais).
5. Registrar no Space: cliente criado/atualizado, cobrança registrada só
   com valor combinado, nota de onboarding com data e marco combinado.

## Passo 2 — Primeiros 7 dias: primeira entrega rápida

- Entregar algo que o cliente **vê** funcionando, não só configuração:
  post publicado ou pronto para aprovar, amostra da vitrine, funil com os
  primeiros leads dentro.
- Check-in curto no dia 3–4 (preparado para o Denis aprovar): o que já está
  pronto, o que falta dele, próximo passo. Sem encher o cliente de mensagem.
- Travou por falta de dado/acesso do cliente? Registrar, pedir uma vez com
  lista objetiva e combinar data. Silêncio no onboarding é o primeiro sinal
  de churn — tratar cedo.

## Passo 3 — Primeiros 30 dias: uso virando hábito

- Check-in semanal leve nas primeiras 4 semanas, sempre com um fato real
  (o que foi entregue, o que os números mostram, o que vem a seguir).
- Coletar feedback com as perguntas certas: o que já ajudou, o que trava,
  o que ele esperava e não viu. Registrar no Space; feedback só vira
  depoimento público com autorização expressa dele.
- Ajustar o que o uso real mostrar: tema que não performa, etapa do funil
  que ninguém usa, produto da vitrine que falta. Mudança registrada, nunca
  prometida além do que o produto faz hoje.

## Passo 4 — Suporte sem inventar estrutura

1. Problema do cliente vira ticket no Space (`createSupportTicket`) com
   título claro, o que aconteceu vs. o esperado, módulo afetado e contato
   de retorno.
2. Enquanto o SSD não estiver ativado, o ticket fica "Aguardando SSD" e o
   cliente é atendido pelo canal combinado com o Denis — dizendo a verdade
   sobre o estado, sem número de ticket inventado nem prazo falso.
3. Ticket aberto há muito tempo é sinal de risco (passo 6): priorizar,
   atualizar o cliente com o estado real e registrar cada movimento.

## Passo 5 — Relatório mensal com números reais

- Gerar com `generateClientReport`: números do mês que existem de verdade
  (posts, visualizações, leads no funil, cobranças). Campo sem dado é "—".
- Relatório conta uma história curta: o que foi feito, o que os números
  mostram, o que será ajustado no próximo mês. Sem métrica inventada, sem
  comparação com cliente que não existe, sem promessa de resultado.
- Denis revisa e aprova antes de enviar. Relatório é também o momento
  natural de conversar expansão (passo 7), não de empurrar venda.

## Passo 6 — Sinais de risco de churn: agir cedo

Sinais: silêncio prolongado, não uso (Space parado, funil sem movimento),
ticket de suporte aberto sem resolução, cobrança vencida, feedback morno.

1. Registrar o sinal com data nas notas do cliente/lead.
2. Preparar para o Denis uma ação proporcional: check-in humano, entrega
   rápida que destrava valor, conversa de ajuste de escopo. Nada de
   desconto de retenção inventado — condição nova só com aprovação dele.
3. Se o cliente decidir sair: encerrar com respeito, registrar motivo real,
   deixar a porta aberta com data de revisita se fizer sentido. "Não" duro
   encerra; não insistir.

## Passo 7 — Expansão entre frentes (uma de cada vez)

- Cliente de uma frente pode conhecer as outras — vitrine/ERP (food
  service), FunilMaker (pequenos negócios), Agent Content (qualquer nicho)
  — **uma de cada vez**, a partir de uma dor que ele mesmo relatou ou que o
  uso mostrou, nunca empurrando pacote.
- Peixe grande: um contrato completo com acesso a tudo (valor do Denis)
  vale mais que muitos clientes pequenos — e recebe prioridade de atenção,
  check-in mais próximo e resposta mais rápida. O contrato completo só é
  oferecido com decisão do Denis e escopo claro do que está fora.
- Expansão segue as mesmas regras de preço: FunilMaker sem valor até
  confirmação escrita com o F; Agent Content sem preço até validação;
  ERP sem data de piloto.

## Passo 8 — Ritmo de revisão da carteira

Resumo periódico para o Denis: clientes ativos por frente, quem está em
onboarding, marcos vencendo, tickets abertos, relatórios do mês, sinais de
risco e oportunidades de expansão. Só fatos registrados; o que não se sabe
aparece como "—" ou "a confirmar", nunca preenchido por chute.

## O que esta skill nunca faz

- Enviar mensagem, relatório ou proposta de expansão sem aprovação do Denis.
- Compartilhar o Space do Denis com piloto/cliente ou misturar dados entre
  clientes.
- Inventar métrica, número de ticket, prazo de suporte, depoimento ou
  resultado.
- Prometer função, integração ou data que o produto não cumpre hoje
  (ERP NOT READY; SSD ainda MVP).
- Oferecer desconto, renovação ou condição nova sem o Denis aprovar.
- Empurrar as três frentes de uma vez ou insistir após decisão de sair.
- Registrar entrega, uso ou feedback que não aconteceu de verdade.
