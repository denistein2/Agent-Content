---
name: cadencia-outbound
description: "Cadência outbound multicanal da Stein: sequência datada de toques (benchmark de empresa grande: 8–14 toques em 2–3 semanas) adaptada a 1 pessoa, com seleção/priorização de leads, mensagem por canal real, fila diária para aprovação do Denis e registro de cada toque no funil do Space. Usa quando o Denis pedir cadência, sequência de follow-ups, prospecção ativa ou revisar quem vence toque hoje. Autonomia = preparação, fila e lembrete; cada envio exige aprovação do Denis."
argument-hint: "[quantidade do dia] [frente: vitrine|agent-content|funilmaker] [nicho/cidade]"
license: MIT
metadata:
  author: Stein Technology
  version: "1.0.0"
  created: "2026-12-12"
---

# Cadência Outbound Multicanal — Stein Technology

Prospecção ativa com sequência, não com mensagem solta. Empresa grande faz
8–14 toques em 2–3 semanas por vários canais; a Stein adapta isso a uma
pessoa: o Muse prepara, prioriza, escreve, agenda e registra — o Denis
aprova e envia. O follow-up antigo vira o fim da cadência, não a
cadência inteira; prazos de follow-up ficam em `.agents/skills/PRECEDENCIA-CADENCIA.md`.

## O limite da autonomia (não negociável)

- **Cada envio exige aprovação do Denis**, em lote na fila do dia. Autônomo
  é: seleção, priorização, texto de cada toque, cálculo de vencimento,
  montagem da fila, lembrete e registro depois da confirmação de envio.
- **Nunca** automação não oficial de WhatsApp (simular WhatsApp Web,
  disparador, broadcast para quem não salvou o número): risco de banimento
  permanente do número comercial da Stein. WhatsApp é manual,
  pelo link `wa.me` com texto pré-preenchido, tocado pelo Denis.
- Instagram: comentário→DM só pela API oficial da Meta (1 DM por comentário,
  até 7 dias, janela de 24h) e só quando estiver conectada e aprovada.
  **Threads não tem DM na API** — PV no Threads é manual, sem exceção.
- DM de Instagram/Threads pelo Muse só com aprovação do Denis em cada envio.
- LGPD: só negócio com contato público, identificação como Stein Technology
  no primeiro toque, saída fácil em toda sequência, opt-out registrado na hora.

## Fontes de verdade e skills irmãs

- Leads, estágios, diagnósticos: Space `agent-content-deniss-tech`,
  `getState` (leads) e `updateLead` (estágio/notas) via `artifact.invoke_action`.
- Seleção e dor: skill `qualificacao-diagnostico` (tiers de nicho, peixe
  grande, diagnóstico de Oportunidades como hipótese a confirmar).
- Primeiro toque no WhatsApp: skill `abordagem-whatsapp` (estrutura da
  mensagem, elegibilidade, priorização). Esta skill governa a sequência
  inteira depois — e antes — desse toque.
- Amostra gratuita: `generateSiteForLead` (só dados registrados; nunca
  inventa horário, cardápio ou preço).
- Registro de cada toque: contrato em `.agents/skills/PRECEDENCIA-CADENCIA.md` (seção 2). Quem mede é outra leitura, não esta skill.

Funil da aba Leads: Novo → Comentou → Chamado no PV → Respondeu →
Em conversa → Demonstração → Proposta → Cliente.

## Passo 1 — Quem entra na cadência

1. Lead elegível e priorizado conforme `qualificacao-diagnostico` +
   `abordagem-whatsapp`: estágio Novo, diagnóstico pronto, maior dor
   primeiro (sem site próprio + móvel, site fora do ar, pedido manual).
2. Uma frente por lead na cadência inteira (vitrine/ERP, Agent Content ou
   FunilMaker — nunca misturar, nunca trocar de frente no meio da sequência
   sem o Denis mandar).
3. Canais disponíveis de verdade para aquele lead, conferidos um a um:
   - **WhatsApp**: telefone móvel (DDD + 9 dígitos começando com 9) —
     candidato, nunca confirmado. Fixo "(fixo)" não entra no WhatsApp.
   - **E-mail**: publicado pelo negócio, ou `compras@<domínio próprio>`
     (chave do Denis; pode voltar ou ficar sem leitura — registrar bounce,
     fallback `contato@`, nunca reenviar para testar).
   - **Instagram/Threads**: @ registrado no lead/diagnóstico. DM manual ou
     com aprovação por envio; comentário→DM só via API oficial.
   - **Ligação/visita**: fixo ou negócio local da região metropolitana —
     só quando o Denis incluir na fila do dia.
4. Nunca entra: descartado, "não" duro, bloqueio, opt-out, ou lead já em
   conversa ativa (estágio ≥ Respondeu sai da cadência e vira conversa).

## Passo 2 — A sequência datada

Espaçamento padrão (dia 0 = primeiro toque). Cada toque tem ângulo novo;
repetir a mesma mensagem é proibido.

| Dia | Canal preferencial | Ângulo |
|-----|--------------------|--------|
| 0 | WhatsApp (ou e-mail se não houver móvel) | Dor do diagnóstico + pergunta única + saída fácil |
| 2 | E-mail ou Instagram DM | Outro fato do diagnóstico, curto, sem repetir o dia 0 |
| 4 | WhatsApp | Amostra gratuita pronta (mini landing/carrossel do negócio) |
| 7 | Ligação ou visita (local) / DM | "Conseguiu ver?" + convite para diagnóstico/demonstração |
| 10 | WhatsApp | Diagnóstico em 3 pontos: o que foi observado e o custo disso |
| 14 | E-mail | Prova real, só se existir (resultado registrado, sem inventar) |
| 21 | WhatsApp | Fechamento educado: "paro por aqui; se um dia fizer sentido, me chama" |
| +30 | Canal que respondeu melhor | Revisita mensal com valor novo (amostra/vídeo curto) |

Regras da sequência:

- Canal que não existe para o lead é pulado, não substituído por chute:
  sem móvel, sem WhatsApp; sem e-mail, sem e-mail. Mínimo viável: 4 toques
  em 2 canais; abaixo disso, o lead volta para a fila de qualificação.
- Horário comercial do negócio quando conhecido; nunca madrugada, nunca
  domingo sem o Denis pedir. Variar horário entre toques (manhã/tarde).
- Mensagem curta (~5 linhas), tom "tu", uma pergunta por toque, abertura
  variada entre leads do mesmo lote — texto idêntico em massa é sinal de
  spam para a plataforma e para o leitor.
- Só fato do diagnóstico/lead. Sem preço de FunilMaker (termos com o F sem
  confirmação escrita), sem preço do Agent Content (validação
  validação comercial pendente), sem promessa de piloto/data do ERP (NOT READY),
  sem depoimento ou garantia inventados.

## Passo 3 — Fila diária e aprovação

1. Todo dia, montar a fila com: toques vencendo hoje (pelo espaçamento) +
   entradas novas até o teto do dia. Padrão realista: **~20 abordagens/dia**
   somando entradas e follow-ups — capacidade de conversa do Denis, não de
   geração. Follow-up vencido tem prioridade sobre entrada nova.
2. Entregar a fila no chat: tabela (negócio, cidade, frente, toque nº/canal,
   ângulo) + texto exato de cada mensagem + link `wa.me` quando for WhatsApp.
3. Denis aprova em lote, corta ou ajusta. Ajuste em uma mensagem vale para
   as semelhantes da fila. Nada sai sem esse ok.
4. Só após a confirmação de envio, registrar cada toque no lead
   (`updateLead`): data, canal, nº do toque, ângulo, texto enviado e próximo
   vencimento. Primeiro toque move Novo → **Chamado no PV**.

## Passo 4 — Resposta, parada e saída

- **Respondeu** em qualquer canal: cadência para na hora, estágio →
  Respondeu; conversa ativa → Em conversa; demo marcada → Demonstração;
  proposta → Proposta; fechou → Cliente. Registrar canal e resumo de 1 linha.
- **"Não" suave** ("agora não", "no momento"): sai da cadência ativa e vai
  para a revisita mensal, cada toque com valor novo. Familiaridade só
  funciona com novidade real.
- **"Não" duro, bloqueio ou opt-out**: parar para sempre, em todos os
  canais. Registrar nas notas e tirar de qualquer fila futura.
- **Bounce de e-mail / número sem WhatsApp**: registrar o fato, marcar o
  canal como morto para aquele lead e seguir a sequência nos canais vivos.
- **Fim da cadência sem resposta** (após dia 21): revisita mensal; depois de
  3 revisitas sem nenhum sinal, arquivar como sem resposta e liberar a fila
  para lead novo. Estoque não falta (11.594 leads); atenção, sim.
- Decisor, sistema atual e WhatsApp confirmado só existem depois da
  conversa — registrar o que o lead disser, nunca presumir.

## Passo 5 — Medição da cadência

Por toque e por canal, só com dado real registrado no contrato de registro:
enviados, respostas, conversas, demos — e em qual toque/canal a resposta
veio. Campo sem dado é "—", nunca zero inventado. Leitura semanal curta:
qual ângulo responde, qual canal morre, onde a sequência pode encurtar.
Benchmark de empresa grande é referência de estrutura, não meta: lead frio
de lista converte menos que inbound, e a Stein mede o próprio número.

## O que esta skill nunca faz

- Enviar qualquer toque sem aprovação do Denis na fila do dia.
- Usar automação não oficial de WhatsApp, broadcast frio ou DM automática
  no Threads; comentário→DM fora da API oficial da Meta.
- Repetir a mesma mensagem, insistir após "não" duro/bloqueio/opt-out ou
  seguir cadência com quem já está em conversa.
- Inventar diagnóstico, depoimento, prova, preço, prazo ou garantia;
  misturar frentes na mesma sequência.
- Registrar envio, resposta ou estágio que não aconteceu de verdade.
- Encher a fila além da capacidade de conversa do Denis para "bater meta"
  de toques — cadência boa é a que ele consegue responder.
