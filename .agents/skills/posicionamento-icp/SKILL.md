---
name: posicionamento-icp
description: "Posicionamento e ICP por produto da Stein Technology: define, para cada frente (vitrine/ERP food service, FunilMaker CRM, Agent Content, Stein Service Desk e contrato completo/peixe grande), quem vale abordar (nicho, porte, região, dor, gatilho, decisor), quem é anti-ICP, proposta de valor em 1 frase, prova real disponível e alternativa atual do cliente. Usa quando o Denis pedir para definir público, priorizar leads, revisar mensagem por segmento ou decidir onde focar. ICP é hipótese testada na abordagem com dado real — volume de lead não é mercado validado."
argument-hint: "[frente: vitrine-erp|funilmaker|agent-content|service-desk|peixe-grande] [revisar|testar]"
license: MIT
metadata:
  author: Stein Technology
  version: "1.0.0"
  created: "2026-12-12"
---

# Posicionamento e ICP por Produto — Stein Technology

Define **para quem** cada frente da Stein existe, **qual dor** ela resolve e
**contra o que** ela compete hoje na cabeça do cliente. É a skill que decide
quem entra na fila de abordagem e com qual mensagem — antes de gerar mais
lead. O benchmark de 2026-12-12 foi direto: o volume veio antes do ICP
(11.594 leads frios na aba Leads), e lead frio não é mercado validado.

## Princípios (não negociáveis)

- **ICP é hipótese, não verdade.** Cada ICP abaixo nasce de observação e diagnóstico público; só vira fato depois de conversa real registrada. Revisar com dado de abordagem, nunca com opinião.
- **Frentes separadas.** Uma frente por mensagem, por proposta, por página. Posicionamento misturado ("sistema completo para tudo") não posiciona nada.
- **Prova só real.** Onde não há cliente, número ou depoimento, a skill diz "não há prova ainda" e define como gerar a primeira — nunca inventa.
- **Preço fora do posicionamento enquanto não confirmado.** FunilMaker: termos com o F sem confirmação escrita (nunca preço/percentual). Agent Content: preço pendente de validação Gabriel/Bruno. ERP Food Control: NOT READY — sem piloto, integração ou data. Vitrine: demo fictícia até o gate passar, nunca vender pedido ao vivo por ela.
- **Loophoto fora.** Conceito em incubação, sem posicionamento comercial, sem ICP de venda, sem promessa de lançamento.

## Fontes de verdade

- Leads e diagnósticos: Space `agent-content-deniss-tech` (`getState`, `updateLead` para registrar segmento/resposta).
- Tiers de nicho S–E: S food service (incl. mercados/minimercados), A beleza e cuidado pessoal, B varejo (incl. colchões/lojas), C serviços técnicos e oficinas, D agências/tecnologia = **parceiros**, nunca cliente frio.
- Estratégia vigente: secar food service em Porto Alegre e região metropolitana primeiro, depois outros estados; peixe grande (contrato completo, valor definido pelo Denis) vale mais que muitos clientes pequenos.
- Respostas reais da abordagem (quem respondeu, quem fechou, motivo de perda) — insumo de revisão, registrado no lead.

## O molde de ICP (preencher por frente)

Para cada frente, manter estes campos atualizados:

1. **Nicho e porte:** segmento, tamanho aproximado (equipe, movimento),
   sinais observáveis no diagnóstico público.
2. **Região:** onde abordar primeiro e por quê (proximidade, densidade).
3. **Dor principal:** a que aparece no diagnóstico e na conversa.
4. **Gatilho de compra:** evento que faz agir agora (site caiu, movimento
   cresceu, perdeu pedido, trocou de sistema, abriu unidade).
5. **Decisor:** quem decide e como chegar nele (dono, sócio, gerente).
   Decisor só se confirma na conversa — nunca presumir pelo cadastro.
6. **Alternativa atual:** o que ele usa hoje (WhatsApp manual, planilha,
   caderno, sistema atual, agência, nada) — é contra isso que competimos.
7. **Proposta de valor em 1 frase:** para [ICP] que [dor], [frente] entrega
   [resultado] sem [custo/risco que ele teme].
8. **Prova disponível hoje:** cliente, número, demo, amostra — só real.
9. **Anti-ICP:** quem não abordar (e por quê), para proteger a fila.

## Frente 1 — Vitrine / ERP Food Control (tier S)

- **ICP:** doceria, confeitaria, padaria, lancheria, restaurante, pizzaria, sorveteria/açaí e mercado/minimercado de Porto Alegre e região metropolitana, movimento visível (avaliações, Instagram ativo), pedido hoje manual no WhatsApp, sem site próprio ou só Linktree/agregador.
- **Dor:** montar cada pedido na mão na conversa, cliente desistindo, encomenda/orçamento lento, erro de pedido.
- **Gatilho:** site fora do ar, pico de encomendas (datas comemorativas), movimento crescendo, reclamação de demora.
- **Decisor:** dono ou braço direito (chave `compras@<domínio>` quando há domínio próprio).
- **Alternativa atual:** WhatsApp manual + planilha/caderno; agregador (iFood e afins) para delivery.
- **Proposta de valor:** "Para quem vende pelo WhatsApp e monta pedido na mão, a vitrine gerenciada pela Stein organiza o catálogo e o pedido sem o cliente precisar aprender sistema novo." ERP (ficha técnica, produção, entrega) é a etapa seguinte, sem data prometida.
- **Prova hoje:** demo fictícia da vitrine e amostra personalizada por lead. Não há cliente pagante nem pedido ao vivo — dizer isso quando perguntado. Como gerar prova: primeiro cliente piloto da vitrine com resultado medido e autorização para citar.
- **Anti-ICP:** rede/franquia grande (decisão fora da loja), negócio sem movimento visível, quem já tem e-commerce próprio funcionando, fora da região nesta fase (salvo peixe grande).

## Frente 2 — FunilMaker CRM (pequenos negócios, tiers A/B/C)

- **ICP:** pequeno negócio que recebe contato por WhatsApp/Instagram e perde conversa no caminho — beleza, varejo local, serviços, oficinas; dono ou equipe pequena atendendo no celular, sem CRM (planilha, memória, etiqueta do WhatsApp).
- **Dor:** lead que chamou e nunca foi respondido, follow-up esquecido, ninguém sabe em que pé está cada cliente.
- **Gatilho:** campanha que gerou contato demais, funcionário novo no atendimento, perda percebida de venda por demora.
- **Decisor:** dono.
- **Alternativa atual:** WhatsApp puro, planilha, caderno, CRM que ninguém usa.
- **Proposta de valor:** "Para quem atende pelo WhatsApp e perde cliente no esquecimento, o FunilMaker organiza cada conversa num funil simples, sem virar um sistema pesado."
- **Prova hoje:** produto pronto para comercialização segundo o Denis; não há cliente Stein citável nem número de resultado. Nunca usar alegação de terceiro não demonstrada como prova. Como gerar prova: primeiros clientes via círculo zero, com autorização.
- **Anti-ICP:** quem não recebe contato digital, empresa com CRM implantado e usado, agência de marketing (tier D = parceiro, não cliente).
- **Trava comercial:** nenhum preço, percentual ou condição — inclusive para parceiro — sem confirmação escrita do F.

## Frente 3 — Agent Content (qualquer nicho com rede social)

- **ICP:** negócio ou profissional que posta (ou quer postar) no Threads/ Instagram para atrair cliente e hoje posta sem método: sem hook, sem CTA, comentário que não vira conversa. Inclui clientes Stein de outras frentes e perfis de autoridade local.
- **Dor:** postar e ninguém comentar/chamar; conteúdo que dá view e não dá cliente; falta de tempo e de pauta.
- **Gatilho:** perfil parado, concorrente crescendo no conteúdo, campanha ou lançamento próximo.
- **Decisor:** dono/criador do perfil.
- **Alternativa atual:** postar no improviso, agência/social media, ferramenta genérica de agendamento, não postar.
- **Proposta de valor:** "Para quem posta e não vira cliente, o Agent Content filtra o que vale postar (distribuição × cliente) e organiza o caminho comentário → PV → CRM."
- **Prova hoje:** uso próprio do Denis com números reais registrados no Space (campeões por tier, era natural × planejada); pilotos em andamento sem resultado citável ainda (nomes só no CRM privado). Nunca inventar métrica de cliente. Como gerar prova: piloto com antes/depois medido e autorização.
- **Anti-ICP:** quem quer só agendamento automático sem estratégia, quem espera viral garantido, perfil sem oferta vendável atrás do conteúdo.
- **Trava comercial:** preço e vaga de piloto só com validação Gabriel/Bruno e ordem do Denis.

## Frente 4 — Stein Service Desk (suporte)

- **ICP:** cliente Stein (qualquer frente) que precisa abrir chamado e acompanhar suporte sem depender de WhatsApp solto; no futuro, pequeno negócio com atendimento recorrente.
- **Dor:** pedido de suporte perdido na conversa, sem histórico nem prazo.
- **Gatilho:** volume de suporte crescendo, cliente reclamando de demora.
- **Decisor:** dono/gestor do cliente Stein.
- **Alternativa atual:** WhatsApp direto com o Denis, e-mail, nada.
- **Proposta de valor:** "Suporte da Stein com chamado registrado, histórico e status — sem depender de achar a conversa no WhatsApp."
- **Prova hoje:** MVP com dados fictícios, sem deploy ao vivo verificado; tickets do Agent Content aguardam como "Aguardando SSD". Não vender como produto pronto nem prometer ativação com data.
- **Anti-ICP:** venda avulsa para não-cliente neste estágio.

## Frente 5 — Contrato completo / peixe grande

- **ICP:** negócio maior da região (food service forte, varejo com várias frentes, operação com equipe) que compra acesso a tudo: ERP Food Control, FunilMaker, Agent Content, Service Desk, consultoria e mentoria — contrato mensal com valor definido pelo Denis.
- **Dor:** operação e marketing desconectados, dono como gargalo de tudo.
- **Gatilho:** expansão, nova unidade, troca de sistema, dor operacional aguda com dinheiro em cima da mesa.
- **Decisor:** dono/sócio, conversa presencial ou chamada longa.
- **Alternativa atual:** sistemas separados que não conversam, agência + software avulso, tudo na cabeça do dono.
- **Proposta de valor:** "Um parceiro só para sistema, funil, conteúdo e suporte — a Stein entra na operação, não só entrega ferramenta."
- **Prova hoje:** não há contrato completo fechado nem case citável. Como gerar prova: primeiro peixe grande com escopo escrito, resultado medido e autorização.
- **Anti-ICP:** quem quer só o mais barato, quem não dá acesso ao decisor, escopo sem limite definido (contrato completo não é cheque em branco: escopo e horas escritos antes de fechar).

## Processo: hipótese → teste → revisão

1. **Hipótese:** ICP acima é o ponto de partida. Ao montar fila de
   abordagem, filtrar por ICP da frente (skill `abordagem-whatsapp` e
   `qualificacao-diagnostico` executam; esta skill define o critério).
2. **Teste:** abordar em lotes por segmento (nicho × cidade × dor) para a
   resposta ser comparável. Mensagem por dor: uma dor, uma frase de valor,
   uma pergunta — sem misturar frente.
3. **Registro:** em cada lead, anotar segmento, dor usada, resposta e
   motivo de perda (`updateLead`). Sem registro, não há revisão de ICP.
4. **Revisão:** a cada ~100 abordagens por segmento (ou mensalmente),
   comparar taxa de resposta/conversa/demo por segmento. Segmento que não
   responde sai da fila ou muda a mensagem; segmento que responde vira
   prioridade e ganha prova/amostra melhor.
5. **Atualização:** mudar este arquivo quando o dado mandar — e registrar
   a data e o dado que motivou. ICP velho sem revisão vira chute.

## O que esta skill nunca faz

- Tratar volume de lead como validação de mercado ou de ICP.
- Inventar prova, cliente, número, depoimento ou concorrente.
- Citar preço/percentual de FunilMaker ou Agent Content sem confirmação.
- Prometer piloto/data do ERP ou pedido ao vivo pela vitrine.
- Misturar frentes num mesmo posicionamento ou mensagem.
- Posicionar comercialmente o Loophoto (conceito em incubação).
- Abordar anti-ICP para encher fila, ou mudar ICP sem dado registrado.
