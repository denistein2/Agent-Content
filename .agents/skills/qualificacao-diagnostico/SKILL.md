---
name: qualificacao-diagnostico
description: "Qualificação e diagnóstico de leads da Stein Technology: lê o diagnóstico de Oportunidades do Space Agent Content, classifica a dor de cada lead, aplica os tiers de nicho S–E e a priorização peixe grande, decide a frente certa sem misturar frentes e registra os achados nas notas do lead. Usa quando o Denis pedir para qualificar, priorizar, diagnosticar ou revisar leads antes da abordagem. Diagnóstico é hipótese a confirmar na conversa, nunca veredito nem fato sobre decisor, sistema atual ou orçamento."
argument-hint: "[lead ou lote] [frente: vitrine|agent-content|funilmaker]"
license: MIT
metadata:
  author: Stein Technology
  version: "1.2.0"
  created: "2026-12-12"
  updated: "2026-12-15"
---

# Qualificação e Diagnóstico de Leads — Stein Technology

Ponte entre gerar lead e abordar lead: transforma o diagnóstico público de
Oportunidades em decisão — qual dor, qual frente, qual prioridade — sem
presumir nada que só a conversa confirma. Lead gerado é só nome com telefone
público; lead qualificado é dor visível + frente certa + próximo passo.

## Fontes de verdade

- Leads, estágios, notas e diagnósticos: Space **Agent Content | @deniss.tech**
  (slug `agent-content-deniss-tech`), ação `getState` via
  `artifact.invoke_action`.
- Diagnóstico de um lead: ação `analyzeLead` (análise pública de site,
  Instagram, Threads, Facebook e Google Maps; registra só o que observou,
  o resto fica como não verificado).
- Diagnóstico em massa: ação `analyzeAllLeads` — até **30 por rodada**, mais
  antigos primeiro, descartados pulados. Rodar em rodadas até a fila zerar;
  reportar quantos começaram e quantos ainda esperam.
- Registrar achados: ação `updateLead` (notas e estágio).
- Triagem e lotes: `~/workspace/leads/` (inclui
  `triagem-fila-abordagem-2026-12-12.md`).
- Tabela de tiers (rascunho para o Denis corrigir):
  `~/workspace/your_files/tabela-nichos-tiers.md` — ler o original antes de
  reutilizar.

Funil da aba Leads: Novo → Comentou → Chamado no PV → Respondeu →
Em conversa → Demonstração → Proposta → Cliente.

## Passo 1 — Garantir diagnóstico antes de qualificar

1. Lead sem diagnóstico: enfileirar `analyzeLead` (ou rodar `analyzeAllLeads`
   para o lote) e deixar a qualificação para quando o diagnóstico ficar
   pronto. Não qualificar no escuro quando dá para olhar a presença pública.
2. Diagnóstico em andamento ("Analisando…"): esperar; não duplicar análise.
3. Diagnóstico pronto: ler o painel de Oportunidades inteiro — canais
   verificados, números realmente observados e o que ficou não verificado.
   Número que a análise não retornou é `—`, nunca zero nem estimativa.

## Passo 2 — Classificar a dor

Marcar a dor principal (uma só) a partir do que foi observado:

- **Sem site próprio**: sem site, ou só Instagram/Facebook/agregador/Linktree.
  Candidato natural à vitrine (food service) ou a presença online.
- **Site fora do ar ou abandonado**: dor aguda e visível — prioridade alta,
  é o argumento mais concreto que existe (ex.: site "temporariamente fora
  do ar" com pedido só por WhatsApp).
- **Pedido manual no WhatsApp**: cliente monta o pedido na conversa e o
  negócio monta de novo na mão. Dor central da vitrine.
- **Instagram parado ou sem estratégia**: posta sem CTA, comentário não vira
  conversa. Dor do Agent Content.
- **Sem CRM / conversa perdida**: comentou, chamou no PV, ninguém registrou
  nem fez follow-up. Dor do FunilMaker.
- **Presença completa e ativa**: site próprio, redes ativas, pedido online.
  Dor não visível — prioridade baixa para abordagem fria; pode ser peixe
  grande para conversa de expansão, não para pitch de dor.

Dor é **hipótese a confirmar**, não veredito: a abordagem pergunta
("vi que... tu monta cada pedido na mão?"), nunca acusa. Se a conversa
desmentir a hipótese, registrar a correção nas notas e reclassificar.

## Passo 3 — Aplicar os tiers de nicho (S–E)

- **S — Food service**, incluindo mercados e minimercados: forte da Stein,
  frente vitrine/ERP. Secar Porto Alegre e região primeiro.
- **A — Beleza e cuidado pessoal**: salões, barbearias, clínicas de estética.
  Agent Content e FunilMaker funcionam bem aqui.
- **B — Varejo**: lojas, colchões (já há cliente Stein no segmento), comércio local.
- **C — Serviços técnicos e oficinas**: ciclo de venda mais longo, dor menos
  visível de fora.
- **D — Agências de marketing e empresas de tecnologia**: **parceiros, não
  cliente frio**. Não abordar com pitch de cliente; se aparecerem no lote,
  marcar como parceiro potencial nas notas e tirar da fila de abordagem.
- **E — Fora de foco**: nicho sem frente clara hoje; fica no radar, sem
  abordagem até o Denis decidir.

Tier é rascunho vivo: se o Denis corrigir a tabela, a correção vale daí em
diante e a tabela é atualizada.

## Passo 4 — Priorizar (peixe grande primeiro)

Estratégia do Denis: **um contrato completo com acesso a tudo** (valor só o definido pelo Denis, fora do repositório)
(ERP Food Control, FunilMaker, Agent Content, Service Desk, consultorias,
mentorias) vale mais que muitos clientes pequenos. Priorização:

1. Negócio movimentado (avaliação alta, muitas avaliações, rede social com
   audiência) + dor visível + tier S/A = topo da fila.
2. Dor aguda concreta (site fora do ar, pedido só manual) em negócio de
   qualquer tamanho do tier S.
3. Sem site próprio + telefone móvel, tier S/A/B.
4. Resto dos elegíveis, em ordem de chegada (a aba Leads já é fila de
   trabalho: "Novo" intocado no topo).

Telefone móvel entra como critério de abordabilidade, não de qualidade:
móvel é candidato a WhatsApp, não validado; fixo marcado "(fixo)" fica fora
da fila de WhatsApp e só entra em abordagem por ligação/visita se o Denis
pedir.

## Passo 5 — Decidir a frente (uma por lead, nunca misturar)

- **Vitrine / ERP Food Control**: food service (tier S) com dor de pedido
  manual ou sem vitrine. Entrada é a vitrine gerenciada; ERP depois. Nunca
  prometer pedido ao vivo pela vitrine (demo fictícia até o gate passar),
  nunca prometer piloto, integração, homologação ou data do ERP (NOT READY).
- **Agent Content**: qualquer nicho com rede social e dor de conteúdo/
  conversão. Nunca citar preço (pendente de validação comercial)
  nem oferecer vaga de piloto sem o Denis mandar.
- **FunilMaker CRM**: pequeno negócio com dor de conversa/lead perdido.
  Nunca citar preço, percentual ou condição de parceiro — termos com o dono
  (F) sem confirmação escrita.

Frente errada queima o lead: se a dor principal não casa com nenhuma frente,
o lead espera no radar em vez de receber pitch genérico.

## Passo 6 — Registrar e entregar

1. Em cada lead qualificado, `updateLead` com nota datada e curta: dor
   principal, tier, frente decidida, prioridade e o fato observado que
   sustenta a classificação (ex.: "2026-12-12: sem site, só Instagram;
   tier S; frente vitrine; prioridade alta").
2. Entregar ao Denis a lista priorizada: negócio, cidade, dor, tier, frente
   e próximo passo sugerido (abordagem, amostra gratuita, esperar
   diagnóstico, parceiro, radar).
3. O que **só a conversa confirma** — e portanto nunca entra na nota como
   fato: quem decide, sistema atual, se o telefone tem WhatsApp, orçamento,
   urgência. Nota registra hipótese e observação pública; fato novo só
   depois que o lead disser, com data e fonte ("disse na conversa em...").

## Gates de privacidade e qualificação B2B (Business Radar)

Mesclado em 2026-12-12 de `business-radar` (PR #4 do repo
denistein2/Agent-Content, STEIN-BI-001). Vale para qualificação a partir de
fontes empresariais públicas (cadastro empresarial, canais institucionais),
complementando o diagnóstico de Oportunidades do Space.

- **Presença não é necessidade:** cadastro recente, perfil com views ou presença
  digital não comprovam dor, orçamento, autoridade de compra nem interesse.
  Não inferir produto pelo CNAE; não tratar visualização como pessoa única,
  lead ou venda.
- **Fonte e evidência:** confirmar razão social, situação, data e CNAE quando
  relevantes, em fonte institucional, verificando atualidade e termos de uso.
  Separar observação de inferência e registrar fonte + data de cada achado.
  Dado ausente fica "não verificado", nunca zero nem presumido.
- **Sem coleta indevida:** não coletar contato pessoal, não cruzar identidade
  por nome/endereço, nada de scraping indiscriminado. Endereço compartilhado
  entre dois CNPJs não comprova vínculo societário.
- **Privacidade/LGPD:** dado pessoal, lead, mensagem, print e histórico
  comercial ficam fora de repositório público — registro de lead só no CRM
  privado (aba Leads do Space). Exemplo em documento compartilhado é fictício
  e não reidentificável. Pedido de guardar contato/print/lead em Git público:
  bloquear e encaminhar ao CRM privado.
- **Revisão humana antes de contato:** nenhum contato, publicação, cobrança ou
  proposta sem revisão e aprovação do Denis; respeitar LGPD, termos do canal,
  oposição e opt-out. Sem spam e sem automação de prospecção.
- **Status só avança com evidência:** descoberto → pesquisado → hipótese
  formulada → contato autorizado → contato realizado → necessidade validada →
  proposta → ganho/perdido. Contato não implica resposta; sem resposta não é
  necessidade validada nem proposta aceita; contato já enviado não se reenvia
  automaticamente.
- **Handoff honesto:** separar fatos, hipóteses, métricas, pendências e próxima
  ação; registrar resultado real no ambiente privado e não alegar sucesso sem
  evidência. Fonte indisponível = "não verificado", nunca dado fabricado.

## Comentário e DM inbound — triagem antes de qualquer resposta

Acrescentado em 2026-12-15 (AC-VENDA-INTEGRATION-001). Vale para quem chega
por conteúdo: comentou a palavra-chave, respondeu um post ou mandou DM.
Comentar a palavra-chave não é intenção de compra; é um sinal a interpretar
na conversa. Sem enum ou campo novo: a classe vai em texto na nota do lead.

| Classe (nota do lead) | Quando | O que preparar para aprovação |
|---|---|---|
| intenção desconhecida | só a palavra-chave, sem contexto | Uma pergunta útil sobre a dor do post. Nada de oferta. |
| pediu material | pediu o que o post prometeu | Entregar só se o material existe e o Denis autorizou; se não existe, dizer com honestidade e fazer a pergunta útil. |
| dúvida | pergunta sobre o tema | Responder a dúvida; sem pitch. |
| dor confirmada | a própria pessoa descreveu a dor na loja dela | Seguir passos 2–5 desta skill; diagnóstico só se houver aderência e resposta. |
| par ou parceiro | vendedor, agência, tecnologia (tier D) | Não é lead frio; nota de parceiro potencial. |
| opt-out | pediu para parar, bloqueou ou "não" duro | Nenhum contato, em canal nenhum; registrar na hora. |

Regras do handoff:

- Estágio só avança com evidência: comentou = **Comentou**; DM enviada e
  aprovada = **Chamado no PV**; resposta = **Respondeu**. Salvamento,
  compartilhamento ou curtida não movem ninguém no funil.
- Primeiro contato: cumprir o prometido quando autorizado, uma pergunta útil e
  parar. Diagnóstico só é sugerido se a dor apareceu e a pessoa respondeu.
  Oferta de ajuste ou diagnóstico gratuito só com autorização expressa do Denis.
- Quem está em conversa não entra em sequência automática; quem pediu material
  e não respondeu não ganha sequência nova. Prazos, prioridade e parada seguem
  `.agents/skills/PRECEDENCIA-CADENCIA.md`.
- Canal real antes de prometer DM: Threads não tem DM por API (resposta pública
  e DM manual); Instagram tem a resposta privada oficial. Nenhuma integração
  Meta é ativada por esta skill.
- Registrar origem (post e data), classe, evidência e data só no CRM privado,
  sem duplicar lead já existente. Nada disso vai para o Git.
- O mapa entre o funil do Space e os estados do Business Radar continua
  decisão pendente do Denis (auditoria de 12/12, item M4); esta triagem usa só
  os estágios do Space.

## Regras duras

- Diagnóstico é hipótese a confirmar, nunca veredito sobre o negócio.
- Nunca inventar métrica, seguidor, avaliação, faturamento ou qualquer
  número que a análise não observou. Campo vazio é `—`.
- Nada é enviado ao lead a partir desta skill; qualificação prepara a
  abordagem (`abordagem-whatsapp`), que exige aprovação do Denis.
- Lead tier D (agência/tecnologia) nunca recebe pitch de cliente frio.
- Não rebaixar lead por achismo: sem diagnóstico, ele está "aguardando
  análise", não "ruim".

## O que esta skill nunca faz

- Presumir decisor, sistema atual, WhatsApp confirmado ou orçamento.
- Inventar dor, número ou fato que o diagnóstico não observou.
- Misturar frentes no mesmo lead ou citar preço/percentual não confirmado
  (FunilMaker, Agent Content) ou prometer ERP com data.
- Enviar mensagem ou qualquer contato ao lead qualificado.
- Descartar lead em silêncio: descarte é decisão registrada, com motivo.
