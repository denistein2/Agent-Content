---
name: landing-pages
description: "Landing pages e páginas de venda/captura da Stein Technology: link da bio, página de pilotos do Agent Content, vitrine demo e amostra gratuita personalizada para lead. Uma página, uma oferta, um CTA, prova só real e copy sem preço não confirmado. Usa quando o Denis pedir landing page, página de captura, página de pilotos, amostra para um lead ou revisão de página existente. Publicar e hospedar é passo separado, sempre com confirmação dele."
argument-hint: "[oferta da página] [frente: erp-vitrine|agent-content|funilmaker] [lead, se for amostra]"
license: MIT
metadata:
  author: Stein Technology
  version: "1.0.0"
  created: "2026-12-12"
---

# Landing Pages — Stein Technology

Páginas que recebem o clique e convertem: o link da bio do
**@denisstein.ia**, a página de pilotos do Agent Content, a vitrine demo e
a amostra gratuita personalizada que acompanha a abordagem de um lead.
Página bonita que não leva a uma conversa é enfeite; aqui cada página tem
um trabalho só.

## Regra central

**Uma página = uma oferta = um CTA.** Se a página tenta vender ERP, CRM e
Agent Content ao mesmo tempo, ela não vende nenhum. Frentes separadas,
sempre: ERP/vitrine (food service), FunilMaker (pequenos negócios),
Agent Content (qualquer nicho). A página do link da bio pode apresentar os
produtos, mas cada produto leva à sua própria página/oferta, sem misturar
promessa nem preço.

## Fontes de verdade

- Dados do lead e diagnóstico de Oportunidades: Space **Agent Content |
  @deniss.tech** (slug `agent-content-deniss-tech`), ações `getState` e
  `generateSiteForLead` via `artifact.invoke_action`.
- Página de pilotos existente: Space `pilotos-agent-content`. Alterar e
  republicar são coisas diferentes — versão nova só vai ao ar com o Denis
  pedindo.
- Amostra para lead: gerador de sites do Space, que usa **só dados já
  registrados** do lead. O que não está registrado aparece como
  "a confirmar" — nunca inventar horário, cardápio, serviço ou preço.
- Domínios da Stein: `steintechnology.com.br` ativo;
  `agentcontent.steintechnology.com.br` em subida. Hospedagem/domínio é
  passo separado da construção da página.

## Passo 1 — Definir a oferta antes do layout

Responder em uma frase cada item; se não der, a página não está pronta
para desenhar:

1. **Para quem:** nicho e dor específica (ex.: doceria que monta pedido na
   mão no WhatsApp), não "empresas em geral".
2. **O que ganha:** o resultado concreto e honesto (vitrine gerenciada,
   diagnóstico gratuito, vaga de piloto com condições reais).
3. **Prova:** só real — número verificado, caso real com autorização,
   demonstração navegável. Sem depoimento inventado, sem cliente inventado,
   sem "mais de X empresas" sem fonte. Sem prova ainda? A página vende a
   demonstração/amostra, não um resultado que ninguém teve.
4. **CTA único:** um botão, uma ação — chamar no PV, pedir a demonstração,
   confirmar o aceite do piloto. CTA secundário só se for saída discreta
   (ex.: "falar com o Denis"), nunca competindo com o principal.
5. **Preço:** só preço confirmado pelo Denis para aquela oferta. FunilMaker
   sem preço nem percentual (termos com o F sem confirmação escrita);
   Agent Content sem preço (pendente de validação comercial) e sem prometer
   vaga de piloto fora do fluxo aprovado; ERP sem piloto, integração ou
   data (NOT READY; vitrine é demo fictícia até o gate passar — rotular
   como demonstração, nunca como loja recebendo pedido real).

## Passo 2 — Estrutura da página

Mobile primeiro: o clique vem do Instagram/Threads, no celular. Página
rápida, texto grande, botão alcançável com o polegar.

1. **Headline = dor ou resultado**, na linguagem do dono da loja, tom "tu",
   direto, sem clichê de coach. Subheadline diz para quem é e o que muda.
2. **O problema em 3 linhas:** a cena real (pedido montado na mão,
   comentário que não vira conversa, cliente que desiste).
3. **A solução mostrada, não só descrita:** demo navegável, amostra,
   print real ou vídeo curto verificado. Mostrar vence prometer.
4. **Como funciona:** 3 passos no máximo, incluindo o que o Denis/Stein faz
   pela pessoa (vitrine gerenciada: a Stein monta, o cliente não edita).
5. **Prova real ou convite honesto:** caso/número verificado, ou "estamos
   abrindo os primeiros pilotos" quando for verdade e o Denis aprovar.
6. **CTA repetido** no fim, idêntico ao do topo. Formulário curto: nome,
   WhatsApp/e-mail e o mínimo para a conversa começar — cada campo a mais
   derruba conversão.
7. **Identificação e saída:** quem é a Stein Technology, contato real e
   como sair da lista (LGPD). Nada de contador regressivo falso, vaga
   inventada ou urgência fabricada.

Copy sem placeholder e sem colchete para preencher depois. Faltou um dado?
Recuperar do Space/histórico ou perguntar ao Denis — nunca inventar para
fechar a página. Cliente final não vê menção ao Muse na copy.

## Passo 3 — Tipos de página e seus cuidados

- **Link da bio:** apresenta os produtos e roteia cada visitante para a
  página da frente certa. É a "landing fodástica" do funil: post →
  comentário com palavra-chave → PV; a bio não empurra para o WhatsApp,
  ela apresenta e captura quem chegou por conta própria.
- **Pilotos Agent Content:** fluxo aprovado é aceite por **checkbox**
  (confidencialidade, não-cópia/não-concorrência, privacidade; marketing
  por e-mail opcional) + **confirmação por e-mail antes do acesso** à
  plataforma. Nome, telefone e e-mail bastam — sem CPF/RG/endereço, sem
  assinatura gov.br, sem scroll forçado. Página estática não salva nada:
  tocar no botão de e-mail não prova envio; quem confirma é o e-mail
  chegando e o Denis seguindo no WhatsApp.
- **Vitrine demo:** dados fictícios rotulados como demonstração. Nunca
  apresentar como loja real recebendo pedido; pedido ao vivo só depois do
  gate do catálogo real passar.
- **Amostra gratuita para lead:** gerada com `generateSiteForLead` só dos
  dados registrados do lead (nome, contato, endereço, diagnóstico). Serve
  como toque de abordagem/revisita: mostrar como ficaria, sem inventar
  cardápio, preço ou horário do negócio. Enviar a amostra é decisão do
  Denis, dentro da fila de abordagem aprovada.

## Passo 4 — Publicar é outro passo

1. Construir e revisar a página (preview) é uma coisa; **publicar,
   hospedar e apontar domínio é outra**, sempre com confirmação explícita
   do Denis. Nada vai ao ar "porque ficou pronto".
2. Antes de publicar: conferir no celular (texto, botão, formulário),
   testar o CTA de ponta a ponta e confirmar para onde o lead capturado
   cai (aba Leads do Space, e-mail, WhatsApp do Denis).
3. Página publicada que muda depois: republicar só com o Denis pedindo;
   link já compartilhado continua servindo a versão anterior até lá.
4. Medir só com dado real: cliques, envios de formulário e conversas
   geradas quando houver fonte; campo sem dado é "—", nunca zero nem
   estimativa disfarçada de número.

## Regras duras

- Uma página, uma oferta, um CTA; frentes nunca misturadas na mesma página.
- Prova, número, depoimento e cliente só reais e verificáveis.
- Preço só confirmado; sem preço de FunilMaker/Agent Content, sem data ou
  piloto de ERP, sem garantia inventada.
- Amostra de lead só com dado registrado; o resto é "a confirmar".
- Mobile primeiro; formulário curto; urgência só se for verdade.
- Publicar/hospedar/domínio sempre com confirmação do Denis.

## O que esta skill nunca faz

- Publicar página, trocar versão no ar ou apontar domínio sem confirmação.
- Inventar depoimento, cliente, número, preço, prazo, vaga ou garantia.
- Apresentar vitrine demo como loja real ou prometer pedido ao vivo nela.
- Coletar dado pessoal além do necessário para a conversa começar.
- Misturar ERP, FunilMaker e Agent Content na mesma oferta.
- Afirmar conversão ou clique sem fonte real de medição.
