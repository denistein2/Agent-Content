---
name: video-curto
description: "Vídeo curto (Reels/Shorts) para a Stein Technology e o Denis: roteiro com hook nos 3 primeiros segundos, uma ideia por vídeo, CTA com palavra-chave, capa e legenda; geração por IA sempre verificada frame a frame antes de entregar. Usa quando o Denis pedir Reel, Short, roteiro de vídeo, reaproveitar post campeão em vídeo ou revisar um vídeo gerado. Nada publica sem aprovação dele e nenhum vídeo é entregue sem verificação."
argument-hint: "[tema ou post de origem] [frente: erp-vitrine|agent-content|funilmaker|bastidores] [duração alvo]"
license: MIT
metadata:
  author: Stein Technology
  version: "1.0.0"
  created: "2026-12-12"
---

# Vídeo Curto — Reels e Shorts da Stein

Vídeo vertical curto para Instagram/Reels e YouTube Shorts, a serviço do
mesmo funil do conteúdo social: dor real → palavra-chave no comentário →
conversa no PV. Vídeo é versão visual de uma ideia que já provou ou que o
Denis viveu — não é pauta inventada para encher feed.

## Estado atual (não negociável)

- **Postagem PAUSADA desde 2026-12-10** e **nada publica sem aprovação do
  Denis**, vídeo a vídeo. Esta skill roteiriza, gera, verifica e entrega
  pronto; quem posta é ele, ou o Muse com o card de aprovação dele quando
  a pausa cair.
- **Nunca entregar vídeo sem verificar.** Regra do Denis, literal: "antes de
  me mandar, verificar". Vídeo gerado só chega nele depois da conferência
  de frames descrita no Passo 4, com os defeitos residuais ditos na cara.
- Dado real que manda no roteiro: o Reel do Naruto/Jiraiya teve **63 views
  e 72,7% de abandono nos 3 primeiros segundos** (tempo médio 9s de 37s).
  Se o hook não segura os 3s, o resto do vídeo não existe.

## Fontes de verdade

- Post campeão de origem e métricas: Space **Agent Content | @deniss.tech**
  (slug `agent-content-deniss-tech`), ações `getState`, `generateV2` e
  `generateMediaKit` (roteiro de vídeo a partir de campeão) via
  `artifact.invoke_action`.
- Métricas reais de vídeo publicado: conector `instagram` (insights do
  próprio perfil). Número que a API não retornou é "—", nunca zero.
- Relatório da geração do Reel do Naruto, com erros e correções do Denis:
  `~/workspace/your_files/relatorio-geracao-video-naruto.md` — ler antes de
  gerar vídeo novo com personagem/cena de referência.

## Passo 1 — Escolher a ideia (uma só por vídeo)

Fontes boas, nesta ordem:

1. **Post campeão** (100+ views) virando vídeo: a ideia já provou que
   distribui; o vídeo reaproveita o padrão com CTA.
2. **Dor real de loja** que o Denis viu na semana (bastidor, cliente,
   abordagem) — experiência dele leva ✋ até ele confirmar.
3. **Notícia do nicho** que ele trouxer, com a leitura dele por cima.
   Não é 100% IA: precisa da mão humana e da opinião dele.

Uma frente por vídeo, nunca misturar: ERP/vitrine (food service),
FunilMaker (pequenos negócios), Agent Content (qualquer nicho), bastidores.
Sem preço de FunilMaker (termos com o F sem confirmação escrita), sem preço
do Agent Content (preço pendente de validação comercial), sem promessa de piloto
ou data do ERP (NOT READY; vitrine é demo fictícia até o gate passar).

## Passo 2 — Roteiro

Estrutura para 20–40 segundos, vertical 9:16:

1. **0–3s, hook visual + falado:** dor ou erro na primeira frase, com algo
   acontecendo na tela (rosto do Denis, tela do problema, antes/depois).
   Nada de abertura institucional, logo animada ou "fala, pessoal".
2. **3–20s, desenvolvimento:** uma ideia só, em cenas curtas. Cada cena
   avança o argumento; cena que não avança, corta. Número só real e com
   fonte registrada; história só confirmada (✋ resolvido).
3. **Final, CTA com palavra-chave:** "Comenta ERP que eu te chamo" — nomeia
   o problema e o que a pessoa recebe na conversa. Nunca empurrar para o
   WhatsApp pelo link da bio.
4. **Texto na tela:** poucas palavras, grandes, legíveis no celular sem som.
   Legenda queimada ou automática revisada — vídeo mudo precisa se explicar.
5. **Capa:** rosto ou cena forte + 3–5 palavras do hook. Capa é o slide 1
   do vídeo; se ela não para o dedo, o vídeo não é aberto.

Entregar o roteiro ao Denis antes de gerar: cenas, falas, texto na tela,
capa e legenda do post. Gerar vídeo de roteiro não aprovado é retrabalho.

## Passo 3 — Legenda do post

- Instagram: legenda **mais longa**, para dwell time — contexto, o que
  aquilo significa, CTA com palavra-chave repetido, até **2.200 caracteres**.
  Sem enchimento e sem número inventado.
- YouTube Shorts: título curto com a dor/keyword, descrição com o mesmo CTA.
- Imagem ou cena gerada por IA: marcar o selo de conteúdo de IA **no app**
  ao publicar — as ferramentas de postagem não têm esse botão. Nunca afirmar
  que foi marcado sem verificar no post ao vivo.

## Passo 4 — Geração e verificação (obrigatória)

Ao gerar vídeo por IA (ferramenta de mídia do Muse):

1. Gerar cena a cena a partir do roteiro aprovado, com referência visual
   quando houver (foto real do Denis vence avatar genérico; cena de
   referência manda no visual, meme é só roteiro, nunca referência visual).
2. **Verificar antes de entregar:** extrair frames do início, meio e fim de
   cada cena e olhar um a um — personagem certo falando, mão/rosto sem
   deformação gritante, texto legível e correto, continuidade entre cenas,
   duração e formato certos (9:16, áudio presente).
3. Corrigir o que der; o que não der, **declarar o defeito residual** na
   entrega ("ficou uma linha na máscara na cena 3"), sem esconder nem
   minimizar. O Denis decide se vai assim ou se refaz.
4. **Nunca afirmar o modelo gerador** (Veo, Runway, Sora etc.): a ferramenta
   não expõe qual é. Dizer só "gerado pela ferramenta de vídeo do Muse".
   Também não inventar custo em tokens por geração — não é exposto.
5. Guardar roteiro, cenas e arquivo final juntos (ex.: `~/workspace/` na
   pasta do projeto), para corrigir uma cena sem refazer o vídeo inteiro.

## Passo 5 — Canais e publicação

Ordem de canais: **Instagram/Reels e YouTube Shorts primeiro** (grátis,
Google já conectado). TikTok e LinkedIn depois, só via API oficial.
**X está fora** — postar lá é pago, e a regra do Denis é não pagar para
postar. Não duplicar a mesma peça com o mesmo texto em todo canal: adaptar
título/legenda a cada um.

Publicação só com aprovação do Denis, vídeo a vídeo, e só quando a pausa de
postagem cair. Depois de publicar: registrar link e métricas reais
(views, retenção, abandono nos 3s, comentários com a palavra-chave) no
Space; quem comentou a palavra-chave entra na fila de chamar no PV, cada
DM com aprovação dele. Vídeo que passar de 100 views vira campeão e pode
gerar V2, carrossel e novo corte.

## Regras duras

- Hook nos 3 primeiros segundos ou não tem vídeo.
- Uma ideia, uma frente, um CTA com palavra-chave por vídeo.
- Número só real e verificado; depoimento e cliente só reais; campo vazio
  é "—", nunca zero. Arte com número ilustrativo não vira fato na legenda.
- ✋ em experiência do Denis até ele confirmar; sem placeholder no roteiro.
- Tom "tu", direto, sem clichê de coach; cliente final não vê menção ao
  Muse na copy.
- Verificação de frames antes de qualquer entrega, sem exceção.

## O que esta skill nunca faz

- Entregar vídeo gerado sem verificar frames, ou esconder defeito residual.
- Publicar, agendar sozinho ou furar a pausa de postagem.
- Afirmar modelo gerador ou custo de geração que a ferramenta não expõe.
- Inventar métrica, retenção, depoimento, cliente, preço, prazo ou garantia.
- Misturar frentes no mesmo vídeo ou citar preço não confirmado.
- Postar no X (pago) ou usar automação não oficial em qualquer canal.
