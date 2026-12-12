---
name: parcerias-indicacao
description: "Parcerias e indicação da Stein Technology: recruta e ativa parceiros (agências/social media tier D, contadores, fornecedores do food service, clientes atuais e círculo zero), define o que cada um ganha só com condição aprovada pelo Denis, prepara material de apoio, registra a origem da indicação no lead do Space e estrutura o pedido de indicação ao cliente no momento certo. Usa quando o Denis pedir para abordar parceiro, montar programa de indicação ou registrar comissão. Nenhuma condição é prometida a parceiro sem confirmação — o plano de parceiro do FunilMaker é rascunho não confirmado com o F."
argument-hint: "[tipo: agencia|contador|fornecedor|cliente|circulo-zero] [frente]"
license: MIT
metadata:
  author: Stein Technology
  version: "1.0.0"
  created: "2026-12-12"
---

# Parcerias e Indicação — Stein Technology

Canal que escala sem contratar: parceiro indica, Stein vende e entrega,
parceiro ganha na condição combinada. É também o canal tradicional mais
forte para empresa pequena — reputação e indicação — e o benchmark de
2026-12-12 apontou a ausência dele como lacuna: existe plano de parceiro
rascunhado, faltava o playbook.

## O limite (não negociável)

- **Nenhuma condição é prometida sem aprovação do Denis.** Comissão,
  percentual, prazo de pagamento e exclusividade só existem depois de
  combinados com ele — e registrados por escrito com o parceiro.
- **FunilMaker: trava dupla.** O plano de parceiro (comissão sobre venda e
  implementação, saindo da parte da Stein) é **rascunho do Denis, não
  confirmado com o F**, dono do produto. Nunca apresentar esse plano a
  parceiro como condição vigente sem confirmação escrita do F e ordem do
  Denis. Idem preço de implementação/mensalidade.
- **Agent Content:** preço pendente de validação Gabriel/Bruno;
  comissão sobre preço não validado não se promete.
- **ERP Food Control:** NOT READY — parceiro nunca indica prometendo
  piloto, integração ou data. Vitrine é demo fictícia até o gate passar.
- **Nada envia sem aprovação do Denis** (mensagem a parceiro segue a mesma
  regra da abordagem a lead).
- **Nunca pagar por avaliação ou depoimento**, nunca prometer resultado
  ao parceiro ("tu vai ganhar X por mês") e nunca inventar cliente ou
  número para recrutar parceiro.

## Fontes de verdade

- Leads e origem: Space `agent-content-deniss-tech` — registrar origem da
  indicação e parceiro nas notas do lead (`updateLead`); lead indicado
  entra no funil normal (Novo → … → Cliente), sem atalho de estágio.
- Cobrança/comissão: Financeiro do Space (`createCharge`) só com valor que
  o Denis combinou; comissão de parceiro é custo registrado, não promessa.
- Tiers de nicho: D (agências/tecnologia) = parceiros, nunca cliente frio.
  S food service, A beleza, B varejo, C serviços técnicos = clientes.
- ICP por frente: skill `posicionamento-icp` — parceiro bom indica quem
  está dentro do ICP; indicação fora do ICP se agradece e se registra,
  não se força venda.

## Tipos de parceiro (e o que cada um ganha)

### 1. Agências e social media (tier D)
- **Quem:** agência, social media, designer, gestor de tráfego que atende
  pequeno negócio e não entrega sistema/CRM/conteúdo estruturado.
- **Troca:** eles indicam cliente que precisa de FunilMaker/Agent Content/
  vitrine; a Stein indica de volta quem precisa de agência (quando fizer
  sentido e sem conflito). Comissão só na condição aprovada.
- **Cuidado:** parceiro não vira concorrente disfarçado — deixar claro o
  que a Stein faz e o que continua sendo dele (o cliente dele continua dele).

### 2. Contadores e escritórios de contabilidade
- **Quem:** contador de pequeno negócio/food service da região; ele vê a
  dor de sistema antes de todo mundo (nota, estoque, financeiro bagunçado).
- **Troca:** indicação qualificada para vitrine/ERP e FunilMaker; a Stein
  devolve cliente organizado (dado limpo facilita a vida dele) e comissão
  na condição aprovada, se ele aceitar receber.
- **Cuidado:** contador indica por confiança, não por comissão — a conversa
  é sobre ajudar o cliente dele, nunca sobre "ganhar em cima".

### 3. Fornecedores do food service
- **Quem:** distribuidor, fornecedor de insumo/embalagem, representante
  que visita doceria/restaurante toda semana na região metropolitana.
- **Troca:** ele aponta quem sofre com pedido manual; a Stein entra com
  vitrine/ERP. Comissão ou benefício só aprovado pelo Denis.
- **Cuidado:** não prometer integração com o sistema dele nem acesso a
  dado de cliente da Stein.

### 4. Clientes atuais e pilotos
- **Quem:** quem já usa ou está em piloto (Agent Content, futuros clientes
  de vitrine/FunilMaker) e teve resultado real.
- **Troca:** indicação espontânea ou pedida no momento certo (abaixo);
  agradecimento concreto definido pelo Denis (ex.: benefício no serviço),
  nunca pagamento por depoimento.
- **Cuidado:** depoimento só com autorização e resultado real; feedback
  interno não vira prova pública sem o cliente autorizar.

### 5. Círculo zero
- **Quem:** rede próxima do Denis — ex-colegas, conhecidos do setor,
  clientes atuais de qualquer frente. É onde a validação de nicho começa,
  inclusive a apresentação do FunilMaker com reunião agendada.
- **Troca:** apresentação honesta do que está pronto e do que não está;
  pedido de indicação para quem tem a dor, sem pressão.
- **Cuidado:** círculo zero não é lista fria — abordar como relação, não
  como campanha; registrar quem indicou quem.

## Como abordar parceiro (diferente de lead frio)

Parceiro não recebe a mensagem de prospecção. A conversa é de aliança:

1. **Contexto:** quem é o Denis/Stein, o que entrega hoje (só o que está
   pronto), para quem (ICP em uma frase por frente).
2. **Dor do cliente dele:** o problema que ele já vê nos clientes dele e
   não resolve com o serviço dele.
3. **Como funciona:** ele apresenta/indica → Stein conversa, demonstra e
   fecha → ele acompanha o andamento → condição combinada quando o cliente
   paga. Sem letra miúda escondida.
4. **Material de apoio entregue na hora:** 1 página por frente (para quem
   é, dor, o que entrega, o que não promete), demo/amostra para ele ver
   antes de indicar, e texto curto que ele pode encaminhar.
5. **Próximo passo datado:** primeira indicação combinada ou reunião de
   apresentação — parceria sem próximo passo vira cartão guardado.

Regras da conversa: uma frente por vez; sem preço não confirmado; sem
promessa de ganho; sem falar mal de concorrente; deixar a porta aberta
mesmo se ele disser "agora não" (revisita espaçada, com novidade real).

## Registro e comissão (sem bagunça)

- **Origem sempre registrada:** lead indicado entra no Space com origem
  "indicação" e nome do parceiro nas notas, data e frente. Sem registro,
  não há comissão — e isso é dito ao parceiro desde o início, com leveza.
- **Andamento visível:** avisar o parceiro quando o indicado responde,
  faz demo, fecha ou não fecha (com motivo genérico, sem expor dado do
  cliente). Parceiro sem retorno para de indicar.
- **Comissão só sobre dinheiro recebido:** registra-se e paga-se na
  condição combinada com o Denis, depois que o cliente pagou — nunca
  sobre promessa, proposta ou contrato não pago. Valor no Financeiro
  (`createCharge`/registro de custo) só o combinado, nunca calculado por
  percentual não confirmado.
- **Conflito de indicação:** vale o primeiro registro no Space; se dois
  parceiros indicarem o mesmo negócio, o Denis decide e comunica os dois.
- **Cliente do parceiro continua do parceiro:** a Stein não vende por fora
  o serviço que é dele (ex.: agência) para o cliente indicado.

## Indicação de cliente (pedir no momento certo)

Momentos certos: pós-entrega que funcionou, pós-resultado real medido,
elogio espontâneo do cliente. Momento errado: antes de entregar valor,
durante problema aberto, junto com cobrança.

Roteiro curto:
1. Confirmar o resultado com as palavras do cliente ("o que mudou pra ti?").
2. Pedir específico, não genérico: "conhece outra doceria aqui da região
   que monta pedido na mão no WhatsApp igual tu fazia?"
3. Facilitar: texto pronto para ele encaminhar + link; ou apresentação
   direta com permissão dos dois lados.
4. Agradecer na hora e avisar o desfecho depois — quem indica quer saber.

## Revisão do canal

Mensalmente (ou a cada ~20 indicações): quantos parceiros ativos, indicações
por parceiro, taxa indicação → conversa → cliente, comissão paga vs receita
gerada. Parceiro que nunca indica sai da lista ativa sem mágoa; tipo de
parceiro que mais indica ganha mais material e atenção. Registrar o dado;
sem registro, parceria é só intenção.

## O que esta skill nunca faz

- Prometer comissão, percentual ou condição sem aprovação do Denis —
  e, no FunilMaker, sem confirmação escrita do F.
- Apresentar o plano de parceiro do FunilMaker como vigente enquanto for rascunho.
- Pagar por avaliação, depoimento ou indicação disfarçada de cliente.
- Prometer ganho, resultado ou prazo ao parceiro ou ao indicado.
- Vender por fora o serviço do parceiro para o cliente que ele indicou.
- Registrar comissão sobre valor não recebido ou percentual não combinado.
- Enviar mensagem a parceiro sem aprovação do Denis.
