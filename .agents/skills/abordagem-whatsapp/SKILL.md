---
name: abordagem-whatsapp
description: "Abordagem autônoma de leads do Space Agent Content pelo WhatsApp: seleciona e prioriza leads da aba Leads, monta a mensagem personalizada a partir do diagnóstico de Oportunidades, prepara a fila do dia para aprovação do Denis, registra cada toque e move o lead no funil. Usa quando o Denis pedir para abordar leads, montar a fila de abordagem, fazer follow-up ou revisar quem chamar no WhatsApp. Autonomia = preparação e registro; nenhum envio acontece sem aprovação do Denis."
argument-hint: "[quantidade do dia] [nicho/cidade] [frente: vitrine|agent-content|funilmaker]"
license: MIT
metadata:
  author: Stein Technology
  version: "1.1.0"
  created: "2026-12-12"
---

# Abordagem Autônoma — Agent Content → WhatsApp

Transforma os leads da aba Leads do Space **Agent Content | @deniss.tech**
(slug `agent-content-deniss-tech`) em conversas no WhatsApp, com o Muse
fazendo sozinho tudo o que é preparação, priorização, personalização e
registro — e o Denis aprovando o envio.

## O limite da autonomia (não negociável)

- **Nada é enviado sem aprovação do Denis.** Não existe conector de WhatsApp
  no Muse nem ação de envio no Space (a aba Integrações marca WhatsApp como
  "Sem conector"). A autonomia desta skill termina na fila pronta para
  aprovar; o envio é do Denis, pelo link `wa.me` com a mensagem pré-preenchida.
- **Nunca** usar automação não oficial de WhatsApp (bibliotecas que simulam o
  WhatsApp Web, disparadores em massa, listas de transmissão para quem não
  salvou o número). Risco real: banimento do número comercial
  da Stein e violação da política do WhatsApp. Lista de
  transmissão só alcança quem salvou o contato — lead frio não recebe.
- Se um dia houver WhatsApp Business Platform (API oficial da Meta) conectada,
  o envio passa a exigir template aprovado e opt-in do lead; esta skill deve
  ser revisada antes de qualquer envio por API.
- LGPD: abordar só negócios com telefone público, identificar-se como Stein
  Technology na primeira mensagem, oferecer saída fácil ("se não fizer
  sentido, é só me dizer que não chamo mais") e registrar opt-out na hora.

## Fontes de verdade

- Leads, estágios e diagnósticos: Space `agent-content-deniss-tech`,
  ação `getState` (leads) via `artifact.invoke_action`.
- Atualizar estágio/notas: ação `updateLead`.
- Diagnóstico faltando: ação `analyzeLead` (um lead) ou `analyzeAllLeads`
  (até 30 por rodada, mais antigos primeiro).
- Amostra gratuita personalizada: ação `generateSiteForLead` (gera a partir
  só dos dados registrados; nunca inventa horário, cardápio ou preço).
- Arquivos de lote e triagem: `~/workspace/leads/` (inclui
  `triagem-fila-abordagem-2026-12-12.md` e `rotation-state.md`).

Funil da aba Leads: Novo → Comentou → Chamado no PV → Respondeu →
Em conversa → Demonstração → Proposta → Cliente. A fila é ordenada como
fila de trabalho: "Novo" intocado no topo, em ordem de chegada.

## Passo 1 — Montar a fila do dia

Critérios de elegibilidade, nesta ordem:

1. Estágio **Novo** (primeira abordagem) ou follow-up vencido (passo 5).
2. Telefone **móvel** (DDD + 9 dígitos começando com 9) — candidato a
   WhatsApp, nunca confirmado. Fixo marcado "(fixo)" só entra se o Denis
   pedir abordagem por ligação/visita; não vai para a fila de WhatsApp.
3. Diagnóstico de Oportunidades pronto. Sem diagnóstico, enfileirar
   `analyzeLead` e deixar o lead para a próxima fila — não abordar no escuro
   quando dá para personalizar.
4. Nunca abordar: lead descartado, "não" duro, bloqueio ou opt-out
   registrados nas notas; lead já em conversa ativa (estágio ≥ Respondeu)
   fora do follow-up programado.

Priorização dentro dos elegíveis (maior dor primeiro):

1. Sem site próprio (sem site ou só Instagram/Facebook/agregador) + móvel —
   candidatos naturais à vitrine.
2. Site fora do ar, só Linktree, ou pedido só por WhatsApp manual —
   dor visível no diagnóstico.
3. Avaliação alta com muitas avaliações (negócio movimentado = dor maior).
4. Cidade/nicho da frente do dia (ex.: food service região metropolitana
   primeiro, conforme a estratégia de secar Porto Alegre e região).

Tamanho da fila: o que o Denis pedir; padrão sugerido **20/dia** (capacidade
real de conversa dele). Gerar lead não é gargalo; abordagem é.

## Passo 2 — Escolher a frente (uma por mensagem, nunca misturar)

- **Vitrine / ERP Food Control** (food service): entrada é a vitrine gerenciada
  que substitui o pedido manual no WhatsApp; ERP vem depois. Nunca prometer
  pedido ao vivo pela vitrine (demo é fictícia até o gate passar), nunca
  prometer piloto, integração ou data do ERP (NOT READY).
- **Agent Content** (qualquer nicho com rede social): conteúdo que vira
  cliente, comentário → PV → CRM. Nunca citar preço (pendente de
  validação comercial) nem oferecer vaga de piloto sem o Denis mandar.
- **FunilMaker CRM** (pequenos negócios): nunca citar preço, percentual ou
  condição de parceiro — termos com o F ainda sem confirmação escrita.

## Passo 3 — Montar a mensagem

Estrutura (curta, humana, tom "tu", sem cara de robô):

1. Identificação: "Oi! Aqui é o Denis, da Stein Technology."
2. Observação específica e verdadeira do diagnóstico (uma só): site fora do
   ar, pedido só no WhatsApp, sem site, Instagram parado. Diagnóstico é
   hipótese a confirmar, não veredito: "vi que..." + pergunta, nunca acusação.
3. Ponte para a dor: o que isso custa no dia a dia (tempo montando pedido,
   cliente que desiste, comentário que não vira conversa).
4. Oferta de baixo atrito: diagnóstico/demonstração gratuita ou a amostra
   personalizada já pronta (mini landing/carrossel do negócio). Sem
   depoimento inventado, sem cliente inventado, sem garantia inventada.
5. Pergunta única e fácil de responder + saída fácil.

Regras duras da mensagem:

- Só fatos do diagnóstico/lead; nada de horário, cardápio, preço ou número
  inventado. Sem placeholder nem colchete para preencher depois.
- Uma frente por mensagem; sem preço de FunilMaker/Agent Content; sem data
  de ERP; sem prometer resultado.
- Máximo ~5 linhas curtas. Se precisar de mais, a conversa continua depois
  da resposta — primeira mensagem é para abrir, não para vender tudo.
- Variar a abertura entre leads do mesmo lote (mensagem idêntica em massa é
  sinal de spam para o WhatsApp e para o leitor).

Exemplo (vitrine, doceria sem site):

> Oi! Aqui é o Denis, da Stein Technology. Vi que a [Doceria] recebe os
> pedidos pelo WhatsApp e não tem uma vitrine online — tu monta cada pedido
> na mão na conversa? Montei uma amostrinha de como ficaria uma vitrine de
> vocês, sem custo. Posso te mandar aqui? Se não fizer sentido, é só me
> dizer que não chamo mais.

## Passo 4 — Aprovação e envio

1. Entregar a fila ao Denis no chat: tabela curta (negócio, cidade, dor do
   diagnóstico, frente) + texto exato de cada mensagem + link
   `https://wa.me/55<DDD><numero>?text=<mensagem codificada>` por lead.
2. Denis aprova a fila (inteira ou com cortes/ajustes) e envia tocando nos
   links. Ajuste pedido em uma mensagem vale para as semelhantes da fila.
3. Só depois da confirmação de envio do Denis, registrar: `updateLead`
   estágio → **Chamado no PV**, nota com data, frente, dor usada e texto
   enviado. Nunca registrar envio que não aconteceu.

## Passo 5 — Follow-up e revisita

- Follow-up e cadência não são definidos aqui. Prazos e precedência estão em
  `.agents/skills/PRECEDENCIA-CADENCIA.md`; esta skill cuida só do toque 0.
- "Não" suave ("agora não", "no momento"): tabela de revisita, cadência
  **mensal**, cada toque com valor novo — de preferência a amostra gratuita
  personalizada (mini landing ou carrossel) + vídeo curto nomeando o negócio,
  o problema encontrado e o convite para diagnóstico/demonstração gratuita.
  Familiaridade só funciona se cada toque trouxer algo novo.
- "Não" duro, bloqueio ou opt-out: parar para sempre, registrar nas notas e
  tirar de qualquer fila futura.
- Respondeu: estágio → **Respondeu**; em conversa ativa → **Em conversa**;
  demo marcada → **Demonstração**; proposta enviada → **Proposta**;
  fechou → **Cliente**. Registrar cada mudança com data e resumo de uma linha.
- Quem decide, sistema atual e WhatsApp confirmado só existem depois da
  conversa — registrar o que o lead disser, nunca presumir.

## Passo 6 — Fechar o dia

Resumo curto para o Denis: quantos na fila, quantos aprovados/enviados,
respostas recebidas, mudanças de estágio, follow-ups vencendo amanhã e
revisitas do mês. Métricas só reais; campo vazio é "—", nunca zero inventado.

## Pós-interesse — estados de intenção e gates G0–G4

Mesclado em 2026-12-12 de `whatsapp-vendas` + KB operacional (PR #3 do repo
denistein2/Agent-Content, draft). Vale **depois que o lead responde ou demonstra
intenção** — não substitui a prospecção fria dos passos 1–6 nem afrouxa o limite
de autonomia: continua sendo rascunho para aprovação do Denis, envio dele,
sem automação não oficial. Placeholder e dado sintético só em exemplo interno;
peça real segue sem placeholder, como já manda esta skill.

### Estados observáveis (só agir sobre sinal com evidência)

| Sinal | Objetivo | Timing candidato |
|---|---|---|
| Inscrição/demo confirmada | Confirmar e orientar | Imediato |
| Evento/demo agendado | Lembrar valor e horário | Véspera, dia, ~1h antes — reduzir conforme preferência |
| Checkout/proposta iniciado sem conclusão | Perguntar se precisa de ajuda | ~30 min após abandono confirmado |
| Pagamento falhou | Oferecer suporte ou alternativa aprovada | Próximo da falha, após confirmar o estado |
| Pix/boleto pendente | Orientar validade e alternativas autorizadas | Antes do vencimento, sem duplicar contato |
| Interesse esfriou | Reabrir com valor útil | Intervalo maior, definido em teste |
| Pagamento aprovado | Encerrar recuperação, encaminhar entrega | Cancelar recuperação na hora |
| Opt-out | Suprimir contato comercial | Imediato |

- Ordem de intenção é qualitativa (tentativa de pagamento > meio pendente >
  checkout incompleto > inscrição sem presença > nutrição); não atribuir
  percentual de conversão a ela. Abandono não é objeção comprovada; falha de
  pagamento não autoriza desconto nem conclusão sobre o motivo.
- Uma mensagem, uma ação; não pressionar; canal de resposta humano sempre
  oferecido em falha/pendência. Nunca pedir dado de cartão ou credencial por
  mensagem. Se houver assistente automatizado um dia, nunca se passar por humano.
- Estado desconhecido, evento duplicado, prazo vencido ou fonte inconsistente
  impedem contato de recuperação. Compra confirmada cancela recuperação;
  opt-out bloqueia marketing (atendimento transacional tem avaliação própria).
- Registrar estado, evidência e transição nas notas do lead no Space
  (`updateLead`); nenhum dado pessoal de lead em repositório público.

### Gates antes de qualquer mensagem pós-interesse

- **G0** Oferta, público e condições identificados e aprovados pelo Denis;
  sem isso, STOP para prescrição específica. Preço só o confirmado para a
  frente/cliente — FunilMaker e Agent Content seguem sem preço citado.
- **G1** Sinal do estado efetivamente detectável; sem evidência do estado,
  não gerar mensagem acionável para ele.
- **G2** Autorização aplicável, canal, opt-out, horário e frequência
  conferidos. Sem autorização verificável, só exemplo interno — nunca fila.
- **G3** Disponibilidade, links e condições da oferta válidos; nada de prova,
  número, escassez, desconto ou resultado inventado. Desconto exige
  justificativa e aprovação do Denis.
- **G4** Revisão humana explícita de cada texto e da sequência (a fila aprovada
  do passo 4). Aprovação editorial não autoriza integração nem disparo
  automático — a execução continua fora de escopo desta skill.

## O que esta skill nunca faz

- Enviar mensagem, disparar broadcast ou usar automação não oficial.
- Abordar lead sem aprovação do Denis na fila do dia.
- Inventar diagnóstico, depoimento, cliente, preço, prazo ou garantia.
- Misturar frentes (ERP × FunilMaker × Agent Content) na mesma mensagem.
- Insistir após "não" duro, bloqueio ou opt-out.
- Registrar envio, resposta ou estágio que não aconteceu de verdade.
