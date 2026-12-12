---
name: demonstracao
description: "Demonstração da Stein Technology para lead ou cliente: prepara a amostra gratuita personalizada (mini landing, carrossel ou vídeo curto) a partir do diagnóstico, monta o roteiro de demo guiado pela dor — não tour de funcionalidades —, fecha sempre com próximo passo datado e registra resultado e objeções no lead. Usa quando o Denis pedir para preparar, roteirizar ou registrar uma demonstração, amostra ou apresentação para um lead. Demo de vitrine é fictícia e apresentada como demonstração; ERP só mostra o fluxo provado, sem prometer piloto, integração ou data."
argument-hint: "[lead] [frente: vitrine|agent-content|funilmaker]"
license: MIT
metadata:
  author: Stein Technology
  version: "1.0.0"
  created: "2026-12-12"
---

# Demonstração — Stein Technology

Demo boa não é tour de funcionalidades: é o lead vendo a própria dor sendo
resolvida, com o nome do negócio dele na tela. Esta skill prepara a amostra,
roteiriza a apresentação pela dor diagnosticada e garante que nenhuma demo
termine sem próximo passo datado e registro no funil.

## Fontes de verdade

- Lead, estágio, notas e diagnóstico de Oportunidades: Space
  **Agent Content | @deniss.tech** (slug `agent-content-deniss-tech`), ação
  `getState` via `artifact.invoke_action`; registrar com `updateLead`.
- Mini landing personalizada: ação `generateSiteForLead` — gera só com os
  dados já registrados no Space (nome, contato, endereço, diagnóstico,
  produto de interesse); dado não registrado aparece como "a confirmar",
  nunca inventado. Publicar/hospedar é passo separado e confirmado.
- Qualificação prévia (dor, tier, frente): skill `qualificacao-diagnostico`.
  Demo sem dor classificada é apresentação genérica — qualificar antes.
- Abordagem e follow-up: skill `abordagem-whatsapp`. Nada é enviado ao lead
  sem aprovação do Denis.

Funil da aba Leads: Novo → Comentou → Chamado no PV → Respondeu →
Em conversa → Demonstração → Proposta → Cliente.

## Passo 1 — Checklist pré-demo

Antes de montar qualquer coisa, confirmar e deixar registrado:

1. **Lead**: negócio, cidade, quem vai participar (decisor confirmado na
   conversa ou ainda hipótese?), canal e horário combinados.
2. **Dor**: a dor principal do diagnóstico, nas palavras que o lead usou na
   conversa se já houve conversa. Se a conversa desmentiu a hipótese do
   diagnóstico, vale a versão do lead.
3. **Frente**: uma só — vitrine/ERP (food service), Agent Content (conteúdo
   que vira cliente) ou FunilMaker (conversa que não se perde). Demo não
   mistura frentes; "outras frentes" só como menção de uma linha no fim,
   sem preço.
4. **Próximo passo alvo**: o que a demo precisa destravar — proposta,
   piloto, nova conversa com o decisor. Definir antes, para fechar nela.
5. **Limites do que pode ser mostrado/prometido** naquela frente (passo 3).

## Passo 2 — Amostra gratuita personalizada (antes ou como abertura)

A amostra é o toque de maior valor: gratuita, com a cara do negócio, feita
do diagnóstico. Escolher um formato:

- **Mini landing / vitrine de exemplo**: `generateSiteForLead` com os dados
  registrados. Conferir cada campo antes de mostrar: nome, endereço e
  contato certos; "a confirmar" onde não há dado; nenhum horário, cardápio
  ou preço inventado.
- **Carrossel do negócio**: roteiro curto a partir da dor e da presença real
  (ex.: 3 posts que a doceria poderia ter feito esta semana). Foto real ou
  arte assumida como ilustração; nunca número de resultado inventado.
- **Vídeo curto personalizado**: nomear o negócio, o problema encontrado, o
  impacto no dia a dia e fechar com convite para diagnóstico/demonstração
  gratuita. Verificar o vídeo antes de entregar ao Denis — nunca mandar
  sem conferir.

Regras da amostra:

- Só fatos do diagnóstico e dados registrados; diagnóstico é hipótese a
  confirmar, apresentada como observação + pergunta, não veredito.
- Sem depoimento, cliente, métrica ou garantia inventados. A Stein não
  inventa prova social.
- Amostra é gratuita e sem compromisso, e é dito assim. Ela abre conversa;
  não é proposta disfarçada.

## Passo 3 — Roteiro da demo (guiado pela dor)

Estrutura, nesta ordem:

1. **Reabrir pela dor** (1 min): "tu me disse que monta cada pedido na mão
   no WhatsApp" — ou a hipótese do diagnóstico, para confirmar ao vivo.
2. **Mostrar o fluxo que resolve** (o coração da demo): um fluxo completo,
   do começo ao fim, no cenário do negócio dele. Vitrine: cliente escolhe,
   pedido chega montado. Agent Content: post → comentário com palavra-chave
   → chamada no PV → lead no CRM. FunilMaker: conversa entra, estágio anda,
   follow-up não se perde.
3. **Nomear o que muda no dia a dia**: tempo, erro, cliente que desiste,
   conversa que some. Impacto concreto, sem número inventado — se não há
   número real do lead, falar em processo, não em percentual.
4. **Limites honestos, ditos na demo**: o que ainda não está pronto, o que
   depende de implantação, o que é demonstração. Honestidade aqui é o que
   separa a Stein de promessa de vendedor.
5. **Fechamento com próximo passo datado** (passo 4).

Limites por frente, sem exceção:

- **Vitrine**: a demo é **fictícia** e apresentada como demonstração. Nunca
  vender pedido ao vivo pela vitrine nem prometer data de liberação — o gate
  de contrato público precisa passar antes de dado real.
- **ERP Food Control**: NOT READY. Mostrar só o fluxo provado (PDV) como
  prova de direção; nunca prometer piloto, integração, homologação ou data,
  e nunca apresentar módulo não provado (Compras, financeiro, fiscal) como
  pronto.
- **Agent Content**: nunca citar preço (pendente de validação
  validação comercial) nem oferecer vaga de piloto sem o Denis mandar. Mostrar o
  fluxo comentário → PV → CRM, que é o coração do produto.
- **FunilMaker CRM**: nunca citar preço, percentual ou condição de parceiro —
  termos com o dono (F) sem confirmação escrita. E nunca usar alegação de terceiro
  não demonstrada como prova de que o CRM funciona.

## Passo 4 — Fechar com próximo passo datado

Toda demo termina com um destes, com data combinada na hora:

- **Proposta**: Denis envia até dia X; registrar o compromisso.
- **Piloto/demonstração assistida**: escopo de um fluxo, critério de aceite
  escrito, data de início — só onde a frente permite (nunca ERP).
- **Nova conversa**: com decisor ou sócio, dia e hora marcados.
- **Não agora**: revisita mensal registrada, com o motivo dito pelo lead.
  "Não" suave não é porta fechada; "não" duro encerra e é registrado.

Demo que termina em "pensa aí e me chama" é demo perdida: se o lead não
aceitar nenhum próximo passo, registrar isso como resultado e o motivo.

## Passo 5 — Registrar resultado e objeções

Logo depois da demo, `updateLead`:

1. Estágio → **Demonstração** (ou Proposta/Cliente, se já avançou).
2. Nota datada: dor confirmada ou corrigida, o que foi mostrado, reação do
   lead, objeções nas palavras dele, próximo passo e data combinada.
3. Fatos novos que só a conversa revela — decisor, sistema atual, WhatsApp
   confirmado, orçamento dito — registrados como fato com data e fonte.
   O que não foi dito continua hipótese.
4. Resumo curto para o Denis: resultado, objeção principal, próximo passo
   datado e o que preparar até lá (proposta, amostra nova, material).

Objeção recorrente vira insumo: se a mesma objeção aparece em 3 demos,
registrar o padrão para ajustar roteiro e abordagem — com dado real, não
achismo.

## Regras duras

- Nada é enviado ao lead (amostra, vídeo, link, proposta) sem aprovação do
  Denis no texto/arquivo exato.
- Nunca inventar número, depoimento, cliente, preço, prazo ou garantia —
  nem na amostra, nem na demo, nem no fechamento.
- Uma frente por demo; preço de FunilMaker/Agent Content não entra; ERP não
  ganha data; vitrine não vende pedido ao vivo.
- Verificar amostra e vídeo antes de entregar ao Denis; ele não é o
  controle de qualidade.
- Registrar só o que aconteceu: demo marcada não é demo feita, interesse
  não é proposta aceita.

## O que esta skill nunca faz

- Apresentar demo fictícia como produto ao vivo ou dado real de cliente.
- Prometer piloto, integração, homologação ou data do ERP Food Control.
- Citar preço/percentual do FunilMaker ou preço/vaga de piloto do Agent
  Content sem confirmação e ordem do Denis.
- Usar depoimento, métrica ou cliente inventado como prova.
- Enviar amostra, vídeo ou proposta ao lead sem aprovação do Denis.
- Terminar demo sem próximo passo datado ou sem registro no lead.
