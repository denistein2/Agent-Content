---
name: seo-presenca-local
description: "SEO e presença local (Google) para a Stein Technology e como diagnóstico de leads: perfil da empresa no Google completo e consistente, site/vitrine como destino do perfil, avaliações reais pedidas e respondidas, e leitura da presença do lead a partir da análise de Oportunidades do Space Agent Content para virar argumento de abordagem. Usa quando o Denis pedir para arrumar o Google da Stein, diagnosticar a presença de um lead ou preparar argumento de abordagem baseado em Maps/site. Limite principal: nunca prometer posição no Google, prazo de ranqueamento ou avaliação que não seja de cliente real."
argument-hint: "[stein|nome do lead] [cidade]"
license: MIT
metadata:
  author: Stein Technology
  version: "1.0.0"
  created: "2026-12-12"
---

# SEO e Presença Local — Google Maps, site e avaliações

Presença local é ser encontrado e ser escolhido: perfil no Google completo,
site/vitrine como destino, avaliações reais respondidas. Para a Stein, é
vitrine da própria casa; para o lead, é diagnóstico — a dor de presença
(sem site, site fora do ar, só Linktree, perfil abandonado) é dos
argumentos de abordagem mais fortes que existem, porque é visível e
verificável na hora.

## O limite da autonomia (não negociável)

- **Nada muda em perfil, site ou página pública sem aprovação do Denis**:
  editar perfil do Google, trocar foto, responder avaliação em nome da
  Stein, publicar página — preparação é autônoma, publicação é dele.
- **Nunca prometer posição no Google nem prazo de ranqueamento**, para a
  Stein ou para cliente. Presença local melhora a chance de ser encontrado;
  posição é do algoritmo, não da Stein.
- **Avaliação só de cliente real**: nunca comprar, inventar, trocar ou
  pedir avaliação falsa — nem para a Stein, nem como serviço para cliente.

## Fontes de verdade

- Diagnóstico de presença do lead: análise de Oportunidades do Space
  `agent-content-deniss-tech` (site, Instagram, Threads, Facebook, Google
  Maps), via `getState`; faltando, `analyzeLead` / `analyzeAllLeads`.
- Verificação de Maps do próprio negócio: ação `checkGoogleMaps` do Space
  (busca o perfil pelo nome + cidade e registra tem / não encontrado /
  não tem via `recordMapsCheck`).
- Dados oficiais da Stein: nome, endereço, telefone comercial
  e site steintechnology.com.br — conferir no registro
  antes de escrever em qualquer perfil; nunca de memória.
- O que foi observado vale; o que não deu para confirmar é "não
  verificado". Nunca preencher lacuna de diagnóstico com suposição.

## Parte A — Presença local da Stein

### Passo 1 — Perfil da empresa no Google completo e consistente

1. Conferir se o perfil existe e é da Stein (`checkGoogleMaps` como ponto
   de partida; reivindicar/verificar perfil é ação do Denis na conta dele).
2. Nome, endereço, telefone, horário e categoria **idênticos** em todo
   lugar: perfil do Google, site, Instagram, Threads, Facebook. Divergência
   de telefone/horário entre canais derruba confiança e ranqueamento.
3. Horário real de funcionamento (a Stein mantém horário de abertura e
   fechamento mesmo com o Denis sozinho) e horário especial em feriado/
   licença, atualizado antes, não depois.
4. Fotos reais: Denis, ambiente de trabalho, produtos/telas reais. Nada de
   banco de imagem genérico nem imagem gerada se passando por foto real.
5. Descrição curta e verdadeira do que a Stein faz, uma frente por vez
   conforme o público do perfil; sem preço não confirmado, sem promessa
   de resultado, sem palavra-chave forçada repetida.

### Passo 2 — Site/vitrine como destino do perfil

1. O link do perfil aponta para página que abre rápido no celular e diz em
   segundos o que a Stein faz, para quem, e como chamar (WhatsApp/botão).
2. Página de destino coerente com a busca: quem achou no Maps quer
   contato e prova de que o negócio existe e atende — não landing de
   campanha de outro produto.
3. Conferir periodicamente que o link não quebrou, o site não caiu e o
   botão de WhatsApp abre a conversa certa. Site fora do ar é a dor que a
   Stein vende resolver; a casa não pode ter essa dor.

### Passo 3 — Avaliações

1. Pedir avaliação de cliente real, depois de entrega real, com link
   direto do perfil e sem roteiro do que escrever.
2. Responder **todas** as avaliações: agradecer as boas nomeando o que foi
   feito; nas ruins, responder com calma, fato e convite para resolver no
   privado. Resposta em nome da Stein passa pelo Denis antes de publicar.
3. Nunca comprar, inventar, trocar avaliação com outro negócio ou filtrar
   quem pode avaliar. Nota é consequência de serviço, não meta manipulável.

## Parte B — Diagnóstico de presença do lead

### Passo 1 — Ler o diagnóstico, não chutar

1. Puxar a análise de Oportunidades do lead no Space. Ela registra por
   canal o que foi observado: site (existe, fora do ar, só Linktree/
   agregador), Instagram (seguidores, última postagem), Facebook, Threads
   e Google Maps (perfil existe, avaliação, nº de avaliações).
2. Canal não confirmado fica "não verificado" no argumento — nunca virar
   "não tem" sem observação. Diagnóstico é hipótese a confirmar na conversa.
3. Se o diagnóstico estiver velho ou faltando, rodar `analyzeLead` e
   esperar o resultado antes de abordar com argumento de presença.

### Passo 2 — Transformar dor de presença em argumento

Dores que viram abordagem (uma por mensagem, a maior primeiro):

- **Sem site próprio** (só Instagram/Facebook/agregador): quem busca no
  Google não acha cardápio, horário nem botão de pedido — vitrine resolve.
- **Site fora do ar**: cliente que clica e cai em erro compra do vizinho;
  argumento forte porque é fato verificável na hora (caso real já visto:
  doceria com "site temporariamente fora do ar" e pedido só no WhatsApp).
- **Só Linktree**: presença emprestada, sem busca, sem pedido estruturado.
- **Perfil no Maps incompleto ou sem resposta a avaliações**: negócio
  movimentado (avaliação alta, muitas avaliações) com perfil abandonado =
  demanda existente vazando.
- **Instagram parado**: rede existe mas não traz cliente; frente Agent
  Content, sem citar preço nem vaga de piloto.

Regras do argumento:

- Fato observado + pergunta, nunca acusação nem veredito: "vi que o site
  está fora do ar — vocês estão recebendo pedido só pelo WhatsApp?"
- Uma frente por abordagem (vitrine/ERP, Agent Content ou FunilMaker),
  sem preço não confirmado, sem data de ERP, sem promessa de posição no
  Google como parte da oferta.
- Amostra gratuita personalizada (mini landing/vitrine do negócio via
  `generateSiteForLead`) só com dados registrados; nunca inventar horário,
  cardápio, preço ou avaliação do lead.

### Passo 3 — Registrar e acompanhar

1. Registrar no lead (`updateLead`) a dor de presença usada na abordagem e
   a data; resposta do lead corrige o diagnóstico — o que ele disser vale
   mais que a análise pública.
2. Se o lead virar cliente, a arrumação da presença dele (perfil completo,
   site/vitrine no ar, avaliações respondidas) vira entrega registrada,
   com antes/depois só do que foi realmente observado.

## Regras duras

- Consistência de nome/endereço/telefone/horário em todos os canais.
- Foto real, avaliação real, número real. Campo vazio = "—", nunca zero.
- Diagnóstico só com o observado; "não verificado" quando não confirmou.
- Nenhuma promessa de posição, prazo ou volume de clientes vindos do Google.
- Mudança pública (perfil, site, resposta a avaliação) só com o Denis.

## O que esta skill nunca faz

- Prometer posição no Google, prazo de ranqueamento ou resultado de busca.
- Comprar, inventar, trocar ou roteirizar avaliação — da Stein ou de cliente.
- Editar perfil, site ou responder avaliação sem aprovação do Denis.
- Afirmar dor de presença que o diagnóstico não observou.
- Usar foto gerada/banco de imagem como se fosse foto real do negócio.
- Misturar frentes no argumento ou citar preço não confirmado.
