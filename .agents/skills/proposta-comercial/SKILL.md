---
name: proposta-comercial
description: "Proposta comercial da Stein Technology: monta a proposta modular a partir do diagnóstico do lead — abre com a solução da maior dor, outras frentes sem preço —, gera o PDF só com as páginas do cliente e prepara o envio para aprovação do Denis. Usa quando o Denis pedir uma proposta, orçamento ou documento comercial para um lead ou cliente. Limite principal: nenhum preço entra sem o Denis ter definido e confirmado para aquela frente e cliente, e nada é enviado sem aprovação dele."
argument-hint: "[lead/negócio] [frente: vitrine|agent-content|funilmaker] [preço confirmado, se houver]"
license: MIT
metadata:
  author: Stein Technology
  version: "1.0.0"
  created: "2026-12-12"
---

# Proposta Comercial — Stein Technology

Transforma o diagnóstico de um lead em uma proposta curta, honesta e
personalizada, pronta para o Denis revisar, aprovar e enviar. A proposta
vende a solução de **uma dor** — a maior do diagnóstico — e apresenta as
outras frentes como caminho futuro, sem preço e sem misturar ofertas.

## O limite da autonomia (não negociável)

- **Nada é enviado ao lead sem aprovação do Denis.** Esta skill produz o
  rascunho e o PDF; o envio (e-mail, WhatsApp ou entrega pessoal) é decisão
  e ato do Denis, ou só acontece depois do "pode enviar" explícito dele.
- **Preço só o que o Denis definiu e confirmou** para aquela frente e aquele
  cliente. Na dúvida, a proposta diz "sob consulta" e o valor é conversado
  com o Denis — nunca estimado, nunca "a partir de" inventado.
- **FunilMaker CRM:** termos com o dono (F) ainda sem confirmação escrita.
  Nunca citar preço, percentual ou condição de parceiro em proposta.
- **Agent Content:** preço pendente de validação (Gabriel/Bruno). Nunca citar
  valor nem oferecer vaga de piloto sem o Denis mandar. Piloto, quando ele
  autorizar: 10 vagas, 6 meses grátis, aceite por checkbox + confirmação por
  e-mail antes do acesso.
- **ERP Food Control:** NOT READY. Nunca prometer piloto, integração ou data.
  A entrada em food service é a vitrine gerenciada; ERP entra como frente
  futura, sem prazo.

## Fontes de verdade

- Lead, estágio e diagnóstico de Oportunidades: Space
  `agent-content-deniss-tech`, ação `getState` via `artifact.invoke_action`.
- Atualizar estágio/notas depois do envio: ação `updateLead`.
- Diagnóstico faltando ou velho: ação `analyzeLead` antes de escrever —
  proposta sem diagnóstico vira panfleto genérico.
- Amostra personalizada para anexar (mini landing do negócio): ação
  `generateSiteForLead`, só com dados registrados, sem inventar horário,
  cardápio ou preço.
- Propostas anteriores e prompt de delegação:
  `~/workspace/your_files/prompts-delegacao/prompt-propostas-leads.md` e os
  arquivos de lote em `~/workspace/leads/`.

Funil da aba Leads: Novo → Comentou → Chamado no PV → Respondeu →
Em conversa → Demonstração → Proposta → Cliente.

## Passo 1 — Levantar o que se sabe (e o que não se sabe)

1. Puxar o lead no Space: negócio, cidade, contato, estágio, notas da
   conversa e diagnóstico de Oportunidades (site, Instagram, pedido,
   avaliação).
2. Separar fato de hipótese. O diagnóstico é **hipótese a confirmar**, não
   veredito: na proposta, ele aparece como "pelo que vimos publicamente..."
   e a conversa confirma. Nunca afirmar dor que o lead não confirmou como
   se fosse certeza, nem inventar número (pedidos/dia, faturamento, perda).
3. Se faltar dado essencial para personalizar (nome do decisor, como recebe
   pedido hoje), a proposta pergunta em vez de presumir — ou o Denis coleta
   antes, na conversa. Sem placeholder nem colchete para preencher depois:
   ou o dado entra, ou a frase sai.

## Passo 2 — Escolher a frente principal (uma só)

- **Vitrine / ERP Food Control** (food service): abre com a vitrine
  gerenciada que substitui o pedido manual no WhatsApp. Nunca prometer
  pedido ao vivo pela vitrine (demo é fictícia até o gate passar) nem data
  de ERP.
- **Agent Content** (qualquer nicho com rede social): abre com conteúdo que
  vira conversa e cliente (comentário → PV → CRM), com o avaliador e o
  funil do Space. Sem preço, sem vaga de piloto não autorizada.
- **FunilMaker CRM** (pequenos negócios): abre com organização do funil e
  follow-up que não se perde. Sem preço nem percentual.

Critério: a frente da **maior dor visível no diagnóstico**. Peixe grande
(cliente com potencial de contrato completo com acesso
a tudo, valor definido pelo Denis) merece proposta mais cuidada e conversa antes do PDF — mas o
contrato completo só é oferecido se o Denis decidir; a proposta padrão abre
com uma frente.

## Passo 3 — Estrutura da proposta (modular, curta)

1. **Capa simples:** nome do negócio, "Proposta Stein Technology", data.
   Sem promessa grandiosa, sem número inventado.
2. **O que vimos:** 3–5 observações verdadeiras do diagnóstico, em linguagem
   de dono de negócio, marcadas como leitura pública a confirmar.
3. **A solução da maior dor:** o que a Stein entrega, como funciona no dia a
   dia do negócio, o que muda para o cliente final. Concreto, sem jargão.
4. **Escopo:** o que está incluído, item a item. E **o que está fora**
   (ex.: tráfego pago, produção de foto, migração de sistema atual) — fora
   explícito evita briga depois.
5. **Outras frentes:** um parágrafo curto por frente relevante (vitrine,
   ERP, FunilMaker, Agent Content), **sem preço**, como caminho natural
   depois da primeira entrega. Nunca três ofertas competindo na mesma página.
6. **Investimento:** só valor confirmado pelo Denis para aquele cliente;
   senão, "sob consulta — definido em conversa, conforme o escopo".
   Condição de pagamento só a que o Denis aprovou (nada de parcelamento ou
   desconto inventados no documento).
7. **Próximo passo único e datado:** ex. "responder esta mensagem até
   sexta" ou "reunião de 30 min para validar o escopo". Um passo, não três.
8. **Validade:** prazo de validade da proposta definido pelo Denis
   (padrão sugerido: 15 dias). Validade é organização, não pressão inventada
   — sem "só hoje" falso.

Regras duras do texto:

- Sem depoimento, cliente, métrica ou garantia inventados. Nada de
  "resolve em 1 hora ou dinheiro de volta" sem oferta definida com preço e
  escopo aprovados pelo Denis.
- Sem prazo de entrega que o produto não cumpre hoje; ERP sem data, sempre.
- Tom direto, "tu" quando o canal é WhatsApp; proposta em PDF pode ser um
  grau mais formal, sem virar juridiquês.
- 2–4 páginas do cliente. Proposta longa não é lida por dono de pequeno
  negócio.

## Passo 4 — PDF: só páginas do cliente

- O PDF enviado contém **somente as páginas do cliente**. A página interna
  "Área do Denis" (margem, estratégia, próximo passo interno, dúvidas) nunca
  vai no arquivo do cliente — ela vive em arquivo separado ou é cortada
  antes de gerar o PDF final.
- Conferir o PDF página a página antes de entregar ao Denis: nome do
  negócio certo, nenhum preço não autorizado, nenhum placeholder, nenhuma
  página interna, links funcionando.
- Nomear o arquivo de forma clara: `Proposta-Stein-<Negocio>-AAAA-MM-DD.pdf`.

## Passo 5 — Revisão, envio e registro

1. Entregar ao Denis: rascunho/PDF + resumo de 3 linhas (dor escolhida,
   frente, preço que entrou ou "sob consulta") para ele revisar.
2. Ajuste do Denis entra e o PDF é regenerado; nunca enviar versão que ele
   não viu.
3. Envio só com aprovação explícita. Canal: o que já existe com o lead
   (WhatsApp da conversa, e-mail que o negócio deu). E-mail chutado
   (`compras@<domínio>`) é aposta registrada como tal, com `contato@` como
   reserva se voltar — nunca apresentar chute como endereço confirmado.
4. Depois do envio confirmado: `updateLead` estágio → **Proposta**, nota com
   data, frente, valor (se houver) e canal. Nunca registrar envio que não
   aconteceu.
5. Follow-up da proposta: sem resposta em 3 dias, um toque curto com ângulo
   novo; "não" suave vai para revisita mensal com valor novo; "não" duro
   encerra e é registrado.

## O que esta skill nunca faz

- Enviar proposta sem aprovação do Denis.
- Citar preço de FunilMaker ou Agent Content sem validação, ou qualquer
  preço que o Denis não confirmou para aquele cliente.
- Prometer piloto, integração ou data do ERP Food Control.
- Incluir a página "Área do Denis" ou qualquer nota interna no PDF do cliente.
- Inventar diagnóstico, número, depoimento, cliente, prazo ou garantia.
- Misturar as frentes como ofertas simultâneas com preço; outras frentes são
  caminho futuro, sem valor.
- Registrar proposta enviada que não foi enviada de verdade.
