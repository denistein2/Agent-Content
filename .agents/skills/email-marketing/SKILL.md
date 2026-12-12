---
name: email-marketing
description: "E-mail comercial da Stein Technology: propostas e follow-ups por e-mail para leads, usando a chave de abordagem do Denis (domínio próprio → compras@<domínio>, contato@ como fallback), com assunto específico do negócio, corpo curto, PDF só com páginas do cliente e registro de envio/resposta/bounce no lead do Space Agent Content. Usa quando o Denis pedir proposta por e-mail, follow-up de proposta enviada, ou revisar quem contatar por e-mail. Limite principal: nenhum e-mail é enviado sem aprovação do Denis, e endereço chutado nunca é tratado como confirmado."
argument-hint: "[lead/negócio] [frente: vitrine|agent-content|funilmaker] [proposta|follow-up]"
license: MIT
metadata:
  author: Stein Technology
  version: "1.0.0"
  created: "2026-12-12"
---

# E-mail Comercial — propostas e follow-ups da Stein

E-mail é o canal da proposta formal e do follow-up espaçado: chega no dono
ou no braço direito, carrega o PDF e fica registrado. Não é canal de
disparo em massa — é conversa um a um, personalizada pelo diagnóstico,
com aprovação do Denis antes de qualquer envio.

## O limite da autonomia (não negociável)

- **Nada envia sem aprovação do Denis**: destinatário, assunto, corpo e
  anexo exatos passam por ele antes. Preparar é autônomo; enviar, não.
- **Endereço chutado não é endereço confirmado.** A chave `compras@` é uma
  aposta informada, não um dado. Nunca apresentar e-mail adivinhado como
  contato real do lead, em relatório, proposta ou conversa.
- Sem disparo em massa, sem lista comprada, sem sequência automática para
  quem nunca respondeu. E-mail comercial da Stein é artesanal por desenho.

## Fontes de verdade

- Lead, estágio, e-mail registrado e notas: Space `agent-content-deniss-tech`,
  ação `getState`; atualizar com `updateLead`.
- Diagnóstico de Oportunidades do lead (site, Instagram, Facebook, Maps):
  painel do lead no Space; faltando, `analyzeLead` antes de escrever.
- Propostas já enviadas como referência de formato: as duas propostas de
  2026-12-07 registradas nas notas dos leads no Space (endereços e nomes
  ficam no CRM privado, nunca no repositório). Ler o original
  antes de reaproveitar texto ou layout.
- Candidatos `compras@` já listados: `~/workspace/leads/` (arquivo de
  e-mails por domínio de 2026-12-07).

## Passo 1 — Achar o endereço certo

Nesta ordem, do mais confiável ao chute:

1. **E-mail dado pelo negócio** (na conversa, no balcão, no WhatsApp):
   é o endereço oficial do lead; registrar no Space com a origem.
2. **E-mail publicado**: site, Instagram, Google Maps. Registrar de onde
   veio ("publicado no Instagram em AAAA-MM-DD").
3. **Chave do Denis — domínio próprio**: se o lead tem domínio próprio,
   tentar `compras@<domínio>` para chegar ao dono ou ao braço direito.
   Se voltar (bounce), fallback `contato@<domínio>`. Marcar no lead como
   "endereço chutado, não confirmado" até haver resposta.
4. Sem domínio próprio e sem e-mail publicado: e-mail não é o canal desse
   lead; voltar para WhatsApp/visita (skill `abordagem-whatsapp`).

Regras do chute:

- E-mail chutado pode voltar ou ficar sem leitura para sempre. A
  verificação de MX é bloqueada na VM (DNS recusa até gmail.com), então o
  único teste real é enviar e observar o bounce.
- Bounce recebido: registrar no lead (data, endereço, tipo de retorno) e
  tentar o fallback uma vez. Bounce no fallback também: encerrar o canal
  e-mail para esse lead e registrar — não ficar chutando variações.
- **Nunca reenviar para "testar se chegou"**: reenvio sem motivo queima o
  remetente e irrita quem lê. Silêncio não é bounce nem é "não".

## Passo 2 — Escolher a frente (uma por e-mail, nunca misturar)

- **Vitrine / ERP Food Control** (food service): abrir pela solução da
  maior dor do diagnóstico (ex.: pedido sem montar no WhatsApp); outras
  frentes, se entrarem, vão como "outras frentes" sem preço. Nunca prometer
  pedido ao vivo pela vitrine nem piloto/data do ERP (NOT READY).
- **Agent Content**: nunca citar o preço (pendente de validação
  validação comercial) nem oferecer vaga de piloto sem o Denis mandar.
- **FunilMaker CRM**: nunca citar preço, percentual ou condição — termos
  com o dono (F) sem confirmação escrita.

## Passo 3 — Escrever o e-mail

1. **Assunto específico do negócio**, nunca genérico: nome do negócio +
   ideia concreta ("Nome do negócio — pedido sem montar no
   WhatsApp"). Sem caixa alta, sem "promoção", sem promessa.
2. **Corpo curto** (5–8 linhas): identificação (Denis, Stein Technology),
   observação verdadeira do diagnóstico como hipótese a confirmar, a ideia
   em duas frases, o que vai anexo, e um próximo passo fácil (responder
   aqui, 15 minutos de conversa, ver a demonstração).
3. **Anexo**: proposta em PDF só com as páginas do cliente. Página interna
   ("Área do Denis", custos, estratégia) **nunca** vai no anexo — conferir
   o PDF página a página antes de anexar.
4. Diagnóstico é hipótese, não veredito: "vi que o site está fora do ar"
   só se foi observado; número só se foi lido da fonte. Nada de horário,
   cardápio, preço ou depoimento inventado. Sem placeholder nem colchete.
5. Assinatura simples: nome, Stein Technology, WhatsApp comercial.
   Saída fácil em e-mail frio: "se não fizer sentido, é só me dizer que
   não escrevo mais".

## Passo 4 — Aprovação, envio e registro

1. Entregar ao Denis: destinatário (e como o endereço foi obtido — dado,
   publicado ou chutado), assunto, corpo exato e anexo conferido.
2. Com o "vai" dele, enviar da conta comercial combinada e registrar no
   lead via `updateLead`: data, endereço usado, assunto, frente, estágio
   → **Proposta** quando for proposta; nota de uma linha quando for
   follow-up. Nunca registrar envio que não aconteceu.
3. Resposta recebida: registrar data e resumo fiel do que foi dito, mover
   o estágio (Respondeu / Em conversa / Demonstração) e avisar o Denis
   com o texto — resposta de lead não espera resumo semanal.
4. Bounce: registrar e seguir o passo 1. Opt-out ou "não" duro: registrar
   e parar para sempre naquele canal e nos demais.

## Passo 5 — Follow-up

- Prazos de follow-up não são definidos aqui: lead frio segue `cadencia-outbound`;
  proposta enviada segue `proposta-comercial` (ver `.agents/skills/PRECEDENCIA-CADENCIA.md`). E-mail não é WhatsApp; insistência rápida vira spam.
- Cada follow-up traz **ângulo novo**: uma observação nova do negócio, a
  amostra gratuita personalizada pronta, um caso real (só se existir e
  puder ser citado), ou a pergunta direta de encerramento ("fecho o
  assunto por aqui?"). Nunca "só passando para saber se viu" repetido.
- Propostas de 2026-12-07 (registradas no Space): follow-up só com ângulo
  novo e aprovação do Denis; não reenviar a mesma proposta para testar
  entrega.
- "Não" suave: revisita mensal com valor novo, igual à regra do WhatsApp.
  "Não" duro/opt-out: parar, registrar, tirar das filas.

## Regras duras

- Um e-mail, uma frente, um próximo passo. Sem preço não confirmado.
- Endereço chutado sempre identificado como chute para o Denis e nas notas.
- PDF anexo conferido página a página; página interna nunca sai.
- Métrica de abertura/clique só se a ferramenta realmente medir; sem
  rastreador, abertura é "—", nunca estimada.
- LGPD: só e-mail de negócio (público, dado ou institucional chutado),
  identificação clara da Stein e saída fácil em todo e-mail frio.

## O que esta skill nunca faz

- Enviar e-mail sem aprovação do Denis no texto e no destinatário exatos.
- Disparar em massa, comprar lista ou automatizar sequência para lead frio.
- Tratar `compras@` chutado como contato confirmado do lead.
- Reenviar proposta para testar entrega, ou insistir após bounce duplo,
  "não" duro ou opt-out.
- Anexar PDF com página interna, preço não confirmado ou número inventado.
- Registrar envio, resposta ou bounce que não aconteceu de verdade.
