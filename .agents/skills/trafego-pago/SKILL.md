---
name: trafego-pago
description: "Tráfego pago (Meta Ads) da Stein Technology com orçamento mínimo: decide quando vale anunciar versus orgânico, monta campanha de leads com estrutura mínima (objetivo, público por nicho/cidade, criativo com dor real, CTA de palavra-chave), importa os leads para a aba Leads do Space Agent Content e lê só métricas reais. Usa quando o Denis pedir anúncio, campanha paga, impulsionar post ou avaliar se vale gastar. Limite principal: nenhum real é gasto, nenhuma campanha é ativada e nenhum orçamento é aumentado sem aprovação explícita do Denis."
argument-hint: "[frente: vitrine|agent-content|funilmaker] [nicho/cidade] [teto de gasto]"
license: MIT
metadata:
  author: Stein Technology
  version: "1.0.0"
  created: "2026-12-12"
---

# Tráfego Pago — Meta Ads com orçamento mínimo

Anúncio pago na Stein é exceção, não rotina. O Denis não paga para postar
e ferramenta que ainda não gera caixa tem gasto mínimo. Esta skill existe
para, quando o pago fizer sentido, gastar pouco, medir de verdade e parar
rápido se não trouxer lead abordável.

## O limite da autonomia (não negociável)

- **Nenhum gasto sem aprovação do Denis**: ativar campanha, pausar com
  gasto já feito, aumentar orçamento, duplicar conjunto ou trocar forma de
  pagamento — tudo passa por ele antes, com número na mesa.
- **Teto definido antes de subir**: toda campanha nasce com teto total e
  teto diário combinados com o Denis. Sem teto combinado, não sobe.
- **Nunca escalar sem CPL real medido**: aumento de orçamento só depois de
  custo por lead observado na campanha real, nunca por projeção, benchmark
  de internet ou "potencial" que a plataforma mostra.
- Preparação é autônoma (estrutura, público, criativo, texto, estimativa de
  alcance); o botão de ativar é do Denis ou com o "vai" explícito dele.

## Passo 1 — Vale anunciar ou fica no orgânico?

Responder antes de montar qualquer coisa, com honestidade:

1. **Orgânico primeiro**: post nativo no Threads, carrossel/Reel no
   Instagram, comentário com palavra-chave → PV. Se o orgânico ainda não
   foi testado naquela dor/nicho, anúncio é atalho caro para uma pergunta
   que o orgânico responde de graça.
2. **Anúncio vale quando**: já existe um post/criativo que distribuiu bem
   no orgânico (campeão de 100+ views) e o objetivo é acelerar lead de um
   nicho/cidade específico; ou quando há uma oferta com página pronta para
   receber (landing da frente) e capacidade de abordagem para o volume.
3. **Anúncio não vale quando**: não há para onde mandar o clique, não há
   quem aborde os leads que chegarem, ou a frente ainda não pode ser
   vendida (preço/termo não confirmado). Lead pago sem abordagem é dinheiro
   jogado fora mais rápido que lead orgânico.
4. Se a resposta for "orgânico", dizer isso e entregar o plano orgânico.
   Não empurrar campanha para justificar a skill.

## Fontes de verdade

- Leads e funil: Space `agent-content-deniss-tech`, ação `getState`.
- Importar leads de campanha: ação `importCampaignLeads` — busca os leads
  capturados nas campanhas de lead ads da Meta e salva na aba Leads com
  origem **Meta Ads**, dedupe por telefone e por nome+cidade.
- Campanhas existentes: ações `refreshCampaigns` / `recordCampaigns`
  (somente leitura; o Space nunca cria nem altera campanha).
- Métricas de conteúdo orgânico para escolher criativo: aba Relatórios do
  Space e tiers de campeão (Bronze 100+ views em diante).
- Conta de anúncios e gasto real: Gerenciador de Anúncios da Meta, lido na
  hora — nunca de memória, nunca estimado como se fosse real.

## Passo 2 — Escolher a frente (uma por campanha, nunca misturar)

- **Vitrine / ERP Food Control** (food service): dor do pedido manual no
  WhatsApp, vitrine gerenciada como entrada. Nunca prometer pedido ao vivo
  pela vitrine (demo fictícia até o gate passar) nem piloto/data do ERP
  (NOT READY).
- **Agent Content** (qualquer nicho com rede social): conteúdo que vira
  cliente. Nunca citar o preço (pendente de validação Gabriel/Bruno)
  nem oferecer vaga de piloto em anúncio.
- **FunilMaker CRM** (pequenos negócios): nunca citar preço, percentual ou
  condição — termos com o dono (F) sem confirmação escrita.

## Passo 3 — Estrutura mínima da campanha

Uma campanha, um objetivo, um público, poucos criativos. Nada de estrutura
complexa com orçamento pequeno: fragmentar verba mata a leitura.

1. **Objetivo**: leads (formulário instantâneo da Meta) quando a meta é
   contato para a aba Leads; tráfego para a landing só se a página estiver
   pronta e com CTA de palavra-chave/comentário funcionando.
2. **Público**: nicho + cidade/região da estratégia (food service na região
   metropolitana primeiro), idade e interesses só o essencial. Público
   amplo demais com verba mínima = impressão desperdiçada.
3. **Criativo**: dor real e específica na primeira linha, rosto/foto real
   quando possível, um criativo reaproveitado de campeão orgânico antes de
   produzir peça nova. Sem número inventado, sem depoimento inventado, sem
   "antes/depois" que não aconteceu, sem promessa de resultado.
4. **CTA de palavra-chave**: o anúncio pede o comentário com a palavra da
   frente (ex.: "comenta VITRINE") ou o preenchimento do formulário; quem
   comenta é chamado no PV — nunca empurrar para link de WhatsApp na bio.
5. **Formulário de lead**: nome do negócio, cidade, WhatsApp. Campo a mais
   derruba conversão; campo a menos traz lead inabordável. Telefone que
   chega é candidato a WhatsApp, não validado; decisor só se confirma na
   abordagem.

## Passo 4 — Regra de gasto

1. Começar no menor valor que a plataforma aceita para o objetivo, dentro
   do teto combinado com o Denis. Teste é para medir CPL, não para "dar
   certo" no primeiro dia.
2. Janela de leitura combinada antes (ex.: teto total ou X dias, o que
   vier primeiro). Durante a janela, não mexer em público/criativo a cada
   hora — mexer sem dado destrói a leitura.
3. Ao fim da janela, reportar só o real: gasto, impressões, cliques,
   leads capturados, CPL = gasto ÷ leads, leads importados na aba e
   quantos são móveis/abordáveis. Campo sem dado = "—", nunca zero.
4. Decisão com o Denis: parar, ajustar (um elemento por vez) ou escalar.
   Escalar = aumento pequeno e novo teto combinado, nunca "deixa rodar".
5. Se o CPL real ficar acima do que um cliente da frente paga de volta,
   recomendar parar — mesmo que a plataforma mostre "bom desempenho".

## Passo 5 — Importar e abordar

1. Com leads capturados, rodar `importCampaignLeads` e conferir quantos
   entraram, quantos eram duplicados e a origem Meta Ads na aba.
2. Lead de anúncio entra no mesmo funil e na mesma fila de abordagem
   (skill `abordagem-whatsapp`): diagnóstico de Oportunidades, mensagem
   personalizada, aprovação do Denis. Anúncio não pula etapa.
3. Registrar na nota do lead a campanha de origem quando a importação
   trouxer esse dado; nunca presumir de qual anúncio veio sem registro.

## Regras duras

- Anúncio nunca cita preço não confirmado (FunilMaker, Agent Content),
  resultado inventado, depoimento inventado ou garantia inventada.
- Métrica reportada é só a lida na plataforma/Space na hora, com data e
  período. Sem promessa de retorno, ROAS ou "X leads garantidos".
- Uma frente por campanha; criativo e público falam com um nicho/cidade.
- Gasto mínimo por princípio: se o orgânico resolve, o pago não entra.
- Conta, cartão e limite da plataforma são do Denis; nunca cadastrar ou
  trocar forma de pagamento por ele.

## O que esta skill nunca faz

- Ativar campanha, aumentar orçamento ou gastar qualquer valor sem o
  "vai" explícito do Denis com teto combinado.
- Escalar verba sem CPL real medido na campanha.
- Prometer retorno, número de leads ou resultado em anúncio ou relatório.
- Citar preço/percentual de FunilMaker ou preço/vaga do Agent Content.
- Misturar frentes na mesma campanha ou no mesmo criativo.
- Reportar métrica estimada como se fosse real, ou zero no lugar de "—".
