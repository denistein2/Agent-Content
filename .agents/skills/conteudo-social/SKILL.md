---
name: conteudo-social
description: "Conteúdo social da Stein Technology e do Denis no Threads e Instagram: texto nasce no Threads, Instagram recebe a versão visual (carrossel/Reel), hook é dor da loja, CTA com palavra-chave leva ao PV, avaliador pré-post e campeões do Space Agent Content guiam a qualidade. Usa quando o Denis pedir post, carrossel, legenda, bio, ideia de conteúdo ou revisão de texto para Threads/Instagram. Postagem está pausada e nada publica sem aprovação dele."
argument-hint: "[tema ou dor] [frente: erp-vitrine|agent-content|funilmaker|bastidores] [formato: threads|carrossel|reel]"
license: MIT
metadata:
  author: Stein Technology
  version: "1.1.0"
  created: "2026-12-12"
---

# Conteúdo Social — Threads e Instagram da Stein

Playbook de conteúdo do Denis e da Stein Technology. Perfil principal:
**@denisstein.ia** (pessoal + negócio + bastidores, fundidos em 2026-12-09).
**@deniss.tech** está estacionado com post e bio de redirect — não postar lá.
Stein Technology é a segunda frente, quando tiver perfil próprio ativo.

## Estado atual (não negociável)

- **Postagem PAUSADA desde 2026-12-10**: nada publica pelo Space nem pelo
  Muse até o Denis dizer que estabilizou. Ele posta direto, natural e
  espontâneo, como antes. Esta skill prepara, avalia e organiza — não posta.
- **Nada publica sem aprovação do Denis**, post a post, mesmo quando a pausa
  cair. Só post **Pronto** pode publicar; rascunho e ideia não.
- Dado real que manda no formato: a era natural/espontânea (29/11–06/12)
  distribuiu 1.286–23.038 views/dia; a era planejada (a partir de 07/12)
  caiu para 403–757/dia. Conteúdo com cara de pauta e de IA distribui mal.
  O Denis traz a notícia/experiência, o Muse avalia e afia — não é 100% IA,
  precisa da mão humana.

## Fontes de verdade

- Space **Agent Content | @deniss.tech** (slug `agent-content-deniss-tech`):
  posts, avaliador, campeões, experimentos, relatórios e leads, via
  `artifact.invoke_action` (`getState`, `evaluatePost`, `generateV2`,
  `getInsights`).
- Números reais de Threads/Instagram: conectores `threads` e `instagram`
  (insights do próprio perfil). Número que a API não retornou é "—".
- Análise de falhas e contrato editorial já entregues:
  `~/workspace/your_files/analise-posts-falhas-2026-12-09.md` e
  `~/workspace/your_files/contrato-editorial-agent-content.md` — ler antes
  de reusar conclusão ou texto.

Pilares: IA na prática · Bastidores da Stein · Varejo e software · Vendas e
aprendizados reais. Tópicos do Threads: ERP e Reforma Tributária.
Tom: "tu", direto, sem clichê de coach, sem cara de robô.

## Passo 1 — Escolher a frente (uma por peça, nunca misturar)

- **ERP / vitrine** (food service): dor de loja, pedido, estoque, produção.
  Nunca prometer piloto, integração ou data do ERP (NOT READY); vitrine é
  demo fictícia até o gate passar — não vender pedido ao vivo por ela.
- **FunilMaker CRM** (pequenos negócios): nunca citar preço ou percentual —
  termos com o dono (F) sem confirmação escrita.
- **Agent Content** (qualquer nicho): nunca citar o preço (pendente de
  validação Gabriel/Bruno) nem oferecer vaga de piloto sem o Denis mandar.
- **Bastidores/pessoal**: história real do Denis; texto que depende da
  experiência dele leva ✋ e só vira Pronto com o "Confirmado por mim" dele.

## Passo 2 — Escrever para o Threads primeiro

O texto nasce nativo no Threads, onde está a distribuição. Limite: **500
caracteres**, um tópico por post.

1. **Hook = dor da loja na primeira linha.** Específico e pessoal vence
   genérico: número real, cena real, erro real. Nada de aula de autoridade
   ("5 dicas para...") — foi o que derrubou a distribuição.
2. **Ponte para software em até 2 frases.** Dor → o que isso custa → como
   software resolve. Sem enrolar.
3. **Uma pergunta só, dentro do CTA.** CTA com palavra-chave visível no post
   raiz: "Comenta ERP que eu te chamo". O CTA nomeia o problema e o que a
   pessoa recebe na conversa.
4. **Funil certo:** post → pessoa comenta a palavra-chave → Denis ou Muse
   chama no PV. Nunca empurrar para o WhatsApp pelo link da bio; a bio leva
   a uma landing page forte apresentando os produtos.
5. Sem placeholder, sem colchete para preencher, sem número sem fonte
   registrada. Se falta um dado real, recuperar do Space/histórico ou
   perguntar ao Denis — nunca inventar para fechar o texto.

## Passo 3 — Avaliar antes de considerar Pronto

Rodar o avaliador pré-post do Space (`evaluatePost`): dois eixos 0–100,
**distribuição** e **trazer cliente**.

- **Ruim** (algum eixo < 60): bloqueado. Reescrever ou descartar; o
  auto-fix roda até 3 rodadas e nunca inventa fato nem limpa o ✋.
- **Bom** (60–79 nos dois): publica só com o "tem certeza?" consciente.
- **Excelente** (80+ nos dois): Pronto, aguardando aprovação do Denis.

Honestidade sobre a ferramenta: o avaliador é **checklist de texto, não
previsor de views** — posts na mesma faixa Bom já deram de 15 a 487 views.
Reescrever sozinho destrava pouco; caso real e número real registrados no
Space são o que leva a Excelente. O patch v2 do avaliador está rascunhado,
**não aprovado e não aplicado** — não tratar como vigente.

## Passo 4 — Versão visual para o Instagram

Instagram recebe a **versão visual da mesma ideia** — carrossel ou Reel —
não a cópia do texto do Threads. E não compartilhar o post do Instagram de
volta no Threads quando o mesmo texto já saiu lá: duplicação mata alcance
(o mesmo post já saiu 2–5 vezes com 12–72 views).

- Carrossel: foto real ou rosto do Denis no slide 1, hook curto e grande,
  um slide = uma ideia, prova dentro do slide (não na legenda), CTA com
  palavra-chave entregando algo concreto. Arte 100% IA, texto miúdo e
  "aula em 8 lições" foi o diagnóstico do fracasso do Gato Tech
  (103 views, 0 likes) — não repetir.
- Legenda do Instagram **mais longa**, para dwell time: contexto e o que
  aquilo significa, sem enchimento, até **2.200 caracteres**. Não alterar
  legenda de post já publicado sem o Denis pedir.
- Imagem gerada por IA: marcar o selo de conteúdo de IA. As ferramentas de
  postagem **não têm esse botão** — o selo só entra no app (editar post).
  Nunca afirmar que foi marcado sem verificar no post ao vivo.
- Bio: sugestão cabe em **150 caracteres contando bio + CTA juntos**, com
  contador N/150; copiar só o texto da bio.

## Passo 5 — Campeões, V2 e experimentos

- Tiers por views do post (melhor marca): 🥉 Bronze 100+ · 🥈 Prata 500+ ·
  🥇 Ouro 1.000+ · 💠 Platina 10.000+ · 💎 Diamante 100.000+.
- Qualquer post com **100+ views** pode gerar **V2** (`generateV2`): mesma
  ideia que funcionou, hook reforçado, CTA com palavra-chave, e versão
  carrossel/vídeo. Repetir o que funcionou vale mais que pauta nova.
- Post fora do nicho não é punido: vai para **Experimentos**, com hipótese
  escrita e veredito depois. Radar fora do nicho precisa de ponte para uma
  dor real de loja e exemplo real do Denis antes de destravar.
- Registrar checkpoints de resultado (1h/24h/48h/7d) com número real;
  campo vazio fica vazio, nunca zero.

## Passo 6 — Aprovação e publicação (quando a pausa cair)

1. Entregar ao Denis: texto exato, frente, nota do avaliador, CTA e onde
   vai sair (Threads e/ou Instagram). Ele aprova, ajusta ou descarta.
2. Publicar só o aprovado, pelo conector, com o card de aprovação dele.
   Agendado também pede confirmação na hora marcada — nada sai sozinho.
3. Depois de publicar: sugerir comentário fixado e continuação, registrar
   o link e acompanhar quem comentou a palavra-chave para chamar no PV
   (cada DM também pede aprovação dele).
4. Se a pausa estiver valendo: entregar tudo pronto e parar aí. Quem posta
   é o Denis, direto no app.

## Roteiro do dia, análise de Insights e teste de horários (EXP-HORA)

Mesclado em 2026-12-12 de `agent-content-threads` (PR #5 do repo
denistein2/Agent-Content), atualizado para o estado atual: perfil principal
@denisstein.ia (@deniss.tech estacionado com redirect) e **postagem pausada**
— enquanto a pausa durar, roteiro e teste são preparação/rascunho e análise do
que o Denis posta direto; nada é publicado ou agendado por esta skill.
Comandos do Denis: "o que tem no roteiro hoje?", "analisa o dia" (com prints do
Insights), "como está o teste de horários?". Resposta em português, "tu",
veredito primeiro; decisões com 🟢🟡🔴 e % de preferência de ação.

### Roteiro do dia

Estrutura: radar de candidatos (não aprovados) → postar (decidido, com hora,
slot, tópico, texto, status, referência de aprovação) → validação (posts que
testam demanda/produto, com sinal esperado) → teste (experimentos ativos:
hipótese, variável, métrica, sucesso em 24h) → pendências de conversa sem nomes.

- Radar: tipo de fonte obrigatório (norma, regulamento, proposta, notícia,
  interpretação — proposta não é regra em vigor), data de publicação e de
  vigência, escopo e exceções; preferir fonte primária; notícia antiga não vira
  "novidade do dia"; fato sem fonte sai; ⚠ no que reconferir na hora de postar.
- Nunca dois posts na mesma hora; todo post com tópico; ✋ no que exige
  experiência real até o Denis confirmar; primeira linha curta, pergunta final
  respondível em uma frase.
- Prioridade do dia: 1) responder conversa com potencial comercial, 2) âncora,
  3) posts de teste. Volume não passa na frente de conversa.
- Status do post só avança com evidência (rascunho → aprovado → publicado com
  horário real; adiado/cancelado com motivo). Sem acesso a uma fonte, entregar
  marcado PARCIAL — nunca dizer que leu/salvou o que não acessou. Conflito entre
  fontes: mostrar versões com data/origem e pedir decisão; proposta em PR não
  mergeado não é decisão.

### Análise do dia (Insights)

- Entrada: prints de visão geral 7 dias, lista de posts do período, Insights por
  post (views, visualizadores, visitas, seguidores) e aba não-seguidores dos
  melhores, horário real/tópico de cada post e horário de cada print (idade).
  Pedir o que faltar, sem estimar.
- Métricas normalizadas: visitas/100 visualizadores, respostas/1.000 views,
  seguidores/visita, seguidores/1.000 views (métrica-chefe) e × típico na mesma
  idade. Denominador ausente/zero ou escopo diferente = NA, nunca zero
  inventado; número cortado no print = NA e pedir o print. Métrica por post e
  agregado da conta em tabelas separadas; razão entre agregados é indicador
  aproximado, não conversão de pessoas. Não extrapolar idade (9h não vira 24h).
- Passos: checagem do que falta → tabela por post → normalizar → plano ×
  execução → ontem × hoje (até 3 padrões, FATO ou HIPÓTESE, nada atribuído ao
  algoritmo sem evidência) → conversas classificadas (comprador/vendedor/par/
  parceiro; vendedor se apresentando não é lead) com resposta que cumpre a
  promessa do post → funil views→visitas→seguidores→conversas→diagnósticos com
  um gargalo só → capacidade (% respondido em até 1h, maior espera) → no máximo
  3 mudanças para amanhã, uma variável cada, com métrica e leitura em 24h.
- Venda só se atribui a post com evidência (UTM, palavra-chave no direct ou
  origem declarada); seguidor novo não é comprador. Observação de métrica é uma
  linha por post + checkpoint (1h/24h/48h); reprocessar atualiza, nunca duplica.
- Formato: veredito em 3 linhas → até 3 ações para as próximas 2h com textos
  prontos → decisões 🟢🟡🔴 → tabela/análise/roteiro de amanhã. Dados de
  terceiros e métricas privadas nunca vão para repositório público.

### Teste de horários (EXP-HORA)

Piloto exploratório de triagem — aponta horários para retestar, não é conclusão
estatística. Só roda com postagem ativa e aprovação do Denis.

- Dia A horas pares (8,10,14,16,18,20,22), dia B ímpares (9,11,13,15,17,19,21),
  alternando; âncora fora da conta; slot vizinho ao âncora marcado e analisado
  com e sem ele. Mesmo formato em todo post de teste (pergunta curta do pilar,
  1–2 linhas, mesmo tópico, sem link/imagem) — só a hora varia. Textos sorteados
  na véspera de um banco de perguntas comparáveis, sorteio registrado.
- Válido ≠ programado: saiu até 10 min do slot, coleta em 24h ± 3h, formato
  seguido, sem evento excepcional. Mostrar por hora programados, válidos,
  valores individuais, mediana e mín–máx; métrica principal views brutas em 24h
  contra a mediana geral dos válidos; fim de semana à parte.
- Triagem: hora forte só com ≥3 válidos em dias úteis e mediana ≥2× a geral;
  fraca com ≥3 válidos e mediana ≤0,5×; resto é inconclusivo. Nunca redefinir a
  grade por diferença pequena ou um post viral.
- Parada/capacidade: comentário esperando >3h em 2 dias ou Denis sem dar conta
  → reduzir para 4 slots/dia mantendo A/B. Conversa comercial passa na frente
  de slot de teste. Fechamento: no máximo 3 horários fortes e 2 fracos com nº
  de válidos, inconclusivos listados, nova grade como opção 🟢🟡🔴; segunda
  rodada só com aprovação, invertendo A/B.

### Spec do avaliador

A fonte de verdade do avaliador pré-post é `analisador.md` na main do repo
denistein2/Agent-Content (v1, 2026-12-08): dois eixos 0–100 (distribuição ×
cliente), termômetro Ruim/Bom/Excelente, heurísticas de gancho (curiosidade,
opinião forte, número concreto), ponte para o nicho, CTA com palavra-chave que
qualifica para software, semelhança com campeões, regra do ✋ e corretor
automático. Esta skill resume a operação; em divergência, vale a spec.
**Patch v2 do avaliador está pendente de aprovação do Denis — não aplicar.**

## Regras duras

- Nunca inventar métrica, depoimento, cliente, preço, prazo ou garantia.
  Número ilustrativo em arte não vira fato em legenda nem em conversa.
- ✋ em tudo que depende da experiência real do Denis; sem confirmação dele,
  não vira Pronto.
- Uma frente por peça; sem preço de FunilMaker/Agent Content; sem data de
  ERP; sem promessa absoluta.
- Texto curto vence texto longo; hook de dor vence lição de autoridade.
- Cliente final não vê menção ao Muse na copy.

## O que esta skill nunca faz

- Publicar, agendar para publicar sozinho ou furar a pausa de postagem.
- Postar no @deniss.tech estacionado ou duplicar a mesma peça nos dois canais.
- Inventar número, história, depoimento ou resultado para "fechar" um post.
- Afirmar que o selo de IA foi marcado sem verificar no post ao vivo.
- Empurrar o leitor para o WhatsApp pelo link da bio.
- Tratar nota do avaliador como previsão de views.
