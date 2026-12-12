---
name: negociacao-fechamento
description: "Negociação e fechamento da Stein Technology: prepara o Denis para as objeções reais de pequeno negócio (preço, sistema atual, agora não, preciso pensar, decisor ausente) com respostas honestas, condições só as aprovadas por ele, fechamento com próximo passo concreto e datado, aceite formal e registro da cobrança no Space. Usa quando um lead responder, travar numa objeção, pedir desconto ou estiver perto de fechar. Limite principal: nenhuma condição, desconto, prazo ou garantia é oferecido sem o Denis ter aprovado antes."
argument-hint: "[lead/negócio] [objeção ou situação] [frente: vitrine|agent-content|funilmaker]"
license: MIT
metadata:
  author: Stein Technology
  version: "1.0.0"
  created: "2026-12-12"
---

# Negociação e Fechamento — Stein Technology

Prepara a conversa que transforma interesse em cliente: objeção respondida
com honestidade, condição só a aprovada, e fechamento sempre com próximo
passo concreto e datado. O Muse prepara roteiro, respostas e registros;
quem negocia e decide condição é o Denis.

## O limite da autonomia (não negociável)

- **Nenhuma mensagem vai ao lead sem aprovação do Denis.** Esta skill entrega
  a resposta sugerida e o roteiro; o envio é dele ou só com "pode enviar".
- **Condição só a aprovada pelo Denis:** nada de desconto, parcelamento,
  mês grátis, garantia ou prazo inventados na conversa para destravar.
  Se o lead pedir algo fora do aprovado, a resposta é "deixa eu confirmar
  aqui e te retorno" — e o Denis decide.
- **FunilMaker CRM:** termos com o dono (F) sem confirmação escrita. Nunca
  citar preço ou percentual, nem "só para fechar hoje".
- **Agent Content:** preço pendente de validação (Gabriel/Bruno). Nunca citar
  valor nem oferecer vaga de piloto sem o Denis mandar. Piloto autorizado:
  10 vagas, 6 meses grátis, aceite por checkbox + confirmação por e-mail
  antes do acesso.
- **ERP Food Control:** NOT READY. Nunca prometer piloto, integração ou data
  para fechar. A entrada em food service é a vitrine gerenciada.
- Sem pressão inventada: nada de vaga falsa, prazo falso, "outro cliente
  quer fechar" inventado, depoimento ou número que não existe. Urgência só
  a real (validade da proposta, agenda do Denis).

## Fontes de verdade

- Lead, estágio, notas e diagnóstico: Space `agent-content-deniss-tech`,
  ação `getState` via `artifact.invoke_action`.
- Atualizar estágio/notas a cada movimento: ação `updateLead`.
- Registrar cobrança do fechamento: ação `createCharge` (Financeiro do
  Space) — só com valor, vencimento e tipo que o Denis combinou.
- Criar o cliente fechado: ação `createClient` (valor combinado só o que o
  Denis registrou; sem valor, fica vazio — nunca inventado).
- Proposta enviada e histórico da conversa: notas do lead no Space e
  arquivos em `~/workspace/leads/`.

Funil da aba Leads: Novo → Comentou → Chamado no PV → Respondeu →
Em conversa → Demonstração → Proposta → Cliente.

## Passo 1 — Ler a situação antes de responder

1. Em que estágio o lead está, o que já foi dito, qual dor foi confirmada
   por ele (não só pelo diagnóstico) e quem decide de verdade.
2. Qual é a objeção real por trás da frase: preço pode ser falta de valor
   percebido; "preciso pensar" pode ser decisor ausente; "já tenho sistema"
   pode ser medo de trocar. Responder à objeção real, não ao sintoma.
3. O que o Denis já aprovou para este lead (preço, condição, escopo). Fora
   disso, nada é oferecido sem voltar nele.

## Passo 2 — Objeções comuns e respostas honestas

**"Está caro / não tenho esse dinheiro agora"**
- Não baixar preço por reflexo. Reancorar no custo da dor confirmada
  (tempo montando pedido, comentário que não vira cliente) sem inventar
  número do negócio dele.
- Oferecer reduzir **escopo**, não preço: começar pela frente de entrada
  (vitrine, piloto autorizado, funil básico) e expandir depois.
- Parcelamento ou condição diferente: só se o Denis aprovou antes; senão,
  "confirmo aqui e te retorno hoje".

**"Já tenho sistema / já uso uma ferramenta"**
- Não atacar o sistema atual. Perguntar o que ele não resolve: onde o
  pedido se perde, onde o follow-up morre, o que continua manual.
- Posicionar a Stein no buraco, não na troca total. Integração só a que
  existe hoje — nunca prometer integração futura como se estivesse pronta.

**"Agora não / no momento não" ("não" suave)**
- Aceitar sem insistir, agradecer e combinar a revisita: "posso te chamar
  mês que vem com uma novidade?" Registrar data e motivo nas notas.
- Revisita mensal, cada toque com valor novo (amostra personalizada, vídeo
  curto com o problema encontrado, diagnóstico gratuito). Familiaridade só
  funciona com novidade real.

**"Preciso pensar / vou falar com meu sócio(esposa/gerente)"**
- Descobrir o que falta para decidir: informação, preço, confiança ou a
  outra pessoa. Oferecer material curto para ele mostrar ao decisor e uma
  conversa de 15 min com os dois.
- Combinar data de retorno concreta ("te chamo quinta às 10h?"), nunca
  deixar em "depois a gente vê".

**Decisor ausente (quem responde não decide)**
- Tratar bem quem atende — é a ponte. Perguntar quem cuida da parte
  comercial/sistema e o melhor canal/horário, sem passar por cima.
- Deixar amostra/resumo de uma página para circular internamente.

**"Me manda mais informações"**
- Mandar o resumo curto + próximo passo datado (demo de 30 min). PDF longo
  sem conversa vira gaveta.

## Passo 3 — Fechar com próximo passo concreto e datado

Toda conversa de negociação termina em um destes desfechos, registrado:

1. **Fechou:** aceite formal (passo 4), data de início e primeiro passo
   combinado (coleta de dados, reunião de onboarding).
2. **Quase:** objeção nomeada + data e hora de retorno combinadas com o lead.
3. **Não suave:** revisita mensal agendada, motivo registrado.
4. **Não duro / bloqueio / opt-out:** encerra para sempre, registrado nas
   notas e fora de qualquer fila futura.

Nunca sair da conversa com "qualquer coisa me chama" sem data — isso é
perder o lead devagar.

## Passo 4 — Aceite e formalização

- **Piloto Agent Content (quando o Denis autorizar):** aceite pelo fluxo
  oficial — checkboxes obrigatórios (confidencialidade, não-cópia/não
  concorrência, privacidade; marketing por e-mail opcional), dados de
  contato e **confirmação por e-mail antes do acesso** à plataforma.
  Sem aceite completo, sem acesso. Cada piloto com seu próprio Space na
  conta dele; nunca compartilhar o Space do Denis.
- **Cliente pagante:** escopo, valor, vencimento e o que está fora,
  confirmados por escrito (proposta aceita ou mensagem de confirmação do
  Denis aprovada por ele). Contrato/termo só o que existe de verdade —
  nunca inventar cláusula nem prometer documento que não foi feito.
- **Peixe grande** (contrato completo com acesso a tudo, valor definido
  pelo Denis): só é oferecido se o Denis decidir, com escopo e limites claros do
  que "tudo" inclui e do que continua fora (ex.: ERP sem data de piloto).

## Passo 5 — Registrar o fechamento no Space

1. `updateLead`: estágio → **Cliente** (ou o estágio real do desfecho),
   nota com data, frente, condição combinada e próximo passo.
2. `createClient`: cliente criado com contato e valor combinado — valor só
   o que o Denis fechou; sem valor definido, campo vazio.
3. `createCharge`: cobrança de implantação ou mensalidade registrada no
   Financeiro **só com valor e vencimento que o Denis combinou**. Nada de
   cobrança estimada para "já deixar pronto".
4. Entregar ao Denis o resumo do fechamento: quem, frente, condição,
   aceite pendente ou completo, cobrança registrada e próximo passo com data.

## O que esta skill nunca faz

- Enviar mensagem ou negociar em nome do Denis sem aprovação dele.
- Oferecer desconto, parcelamento, garantia, prazo ou vaga que o Denis não
  aprovou — inclusive "resolve em 1 hora ou dinheiro de volta" sem oferta
  definida com preço e escopo.
- Citar preço de FunilMaker ou Agent Content sem validação.
- Prometer piloto, integração ou data do ERP, ou qualquer função que o
  produto não faz hoje.
- Usar pressão inventada: urgência falsa, depoimento, cliente ou número
  que não existe.
- Insistir após "não" duro, bloqueio ou opt-out.
- Registrar fechamento, aceite ou cobrança que não aconteceu de verdade.
