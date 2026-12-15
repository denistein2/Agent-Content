# Auditoria — 20 skills de marketing e comercial (2026-12-12)

Auditor: Claude, a pedido do Denis. Fonte auditada: `skills-custom-stein-2026-12-12.zip`
(pasta "Stein — Auditoria de Skills 2026-12-12" no Drive), conferida byte a byte em
tamanho contra as cópias `.md` da pasta "01 Comercial". Repo comparado:
`denistein2/agent-content`, main `abd03ae` + 10 PRs abertas lidas via API.

## Veredito

**Aprovadas com correções: 20 de 20.** Nenhuma skill reprovada no mérito: todas
respeitam o limite de autonomia (nada envia, publica ou gasta sem o Denis), não
prometem ERP e não inventam métrica. Mas **nenhuma podia entrar como estava**: o
repositório é **público** e 17 das 20 carregavam dado que não pode ir a público
(preço pendente, percentual do FunilMaker, valor do contrato completo, telefone,
e-mails e nomes de leads/pilotos). Foram 32 correções de guardrail, todas listadas
abaixo. Mudança de método não foi feita: ficou como proposta (seção 4).

## 1. Achados por severidade

### Alta — corrigidos antes de adicionar

| # | Skill / seção | Evidência | Correção |
|---|---|---|---|
| A1 | 13 skills (abordagem, cadência, conteúdo, vídeo, landing, tráfego, e-mail, qualificação, demonstração, posicionamento, parcerias…) — blocos "Agent Content" | Valor comercial escrito, mesmo como "não citar" | Valor removido; ficou "preço pendente de validação comercial" |
| A2 | parcerias-indicacao — description, "O limite", "Nunca faz" | Percentuais de comissão de parceiro escritos | Percentuais removidos ("comissão sobre venda e implementação"); trava do F mantida |
| A3 | qualificacao, proposta, negociação, pós-venda, posicionamento — "peixe grande" | Valor do contrato completo escrito | Valor removido: "valor definido pelo Denis" |
| A4 | abordagem-whatsapp, cadencia-outbound, seo-presenca-local | Número comercial completo | Removido ("número comercial da Stein") |
| A5 | email-marketing — Fontes de verdade, Passo 3, Passo 5 | E-mails e nomes de dois leads com proposta enviada | Removidos; referência às notas do lead no Space |
| A6 | domain-check — Parte B; geracao-de-leads — Passo 5 | Nome real de confeitaria e de doceria em exemplo | Trocados por descrição genérica / "Doceria Exemplo" |
| A7 | posicionamento-icp — Frente 3 | Nomes de dois pilotos | Removidos ("nomes só no CRM privado") |
| A8 | demonstracao, posicionamento-icp — FunilMaker | Alegação sobre a clínica de familiar de um terceiro | Generalizado: "alegação de terceiro não demonstrada" |
| A9 | qualificacao-diagnostico — tier B | Nome de cliente no varejo | Generalizado: "já há cliente Stein no segmento" |

### Média — não corrigidos (mudança de método = decisão do Denis)

| # | Skill / seção | Evidência | Proposta |
|---|---|---|---|
| M1 | abordagem-whatsapp Passo 5 × cadencia-outbound Passo 2 | Abordagem: 1 follow-up em 3 dias e depois revisita mensal. Cadência: 8 toques em 21 dias e diz que "o follow-up antigo vira o fim da cadência" — mas a abordagem não foi atualizada | Abordagem vira só o toque 1 e delega a sequência à cadência (ou fundir as duas) |
| M2 | email-marketing Passo 5 × cadencia dia 2 × proposta-comercial Passo 5 | E-mail: 1º follow-up em 4–7 dias. Cadência: e-mail no dia 2. Proposta: follow-up em 3 dias | Uma regra só por situação (frio = cadência; proposta enviada = X dias) |
| M3 | geracao-de-leads Fontes × metricas-revops × síntese 00 | Geração mantém job de 300/dia; a própria auditoria do Muse diz que o gargalo é abordagem (~20/dia, 11.594 em estoque) e recomenda pausar | Pausar/reduzir o job e ajustar o texto da skill |
| M4 | qualificacao-diagnostico, seção Business Radar | Funil próprio (descoberto → pesquisado → … → ganho/perdido) diferente do funil do Space (Novo → … → Cliente) | Mapear um no outro ou manter só o do Space |
| M5 | carrossel-com-imagens (seção personagem) × `.agents/skills/agent-content-carousel-studio` (main) | Mesmo método resumido em dois lugares; o AGENTS.md aponta o Studio como fonte | Na carrossel-com-imagens, deixar só o roteamento e apontar o Studio como fonte de verdade |
| M6 | Repo README (seção Preço) × guardrail desta missão | README da main já publica um preço de oferta pública (detalhe mantido apenas no relatório privado); o guardrail diz que o preço não pode ser publicado | Denis decide: tirar do README ou atualizar o guardrail |
| M7 | negociacao/pos-venda (aceite por checkbox + e-mail, "sem assinatura gov.br") × README ("Termo de Piloto assinado") | Linguagem divergente sobre o aceite do piloto | Alinhar o README ao fluxo de checkbox, se esse é o vigente |

### Baixa

- **Runtime Muse:** caminhos `~/workspace/...`, `/opt/hatch/bin/local-search`, `/opt/hatch/connectors/...`, "ffmpeg 8.1.2 nesta VM" e a palavra "Muse" só existem no ambiente do Muse. Em Codex/Claude Code esses passos não rodam como escritos. Registrado no índice.
- **Ações do Space** (`getState`, `updateLead`, `importLeadsFile`, `startVideoEdit`, `createSupportTicket` etc.): nenhuma está nomeada no repo. `docs/funcionalidades.md` confirma as **funcionalidades** (importar lote, edição de vídeo, Maps, tickets "Aguardando SSD", campanhas Meta), mas não os identificadores. Ver seção 5.
- **Exemplo com colchete:** abordagem-whatsapp (`[Doceria]`) e posicionamento-icp (molde da proposta de valor). São modelos rotulados, não conteúdo final. Mantidos.
- **Métricas do próprio perfil** (views/dia das eras natural × planejada, Reel do Naruto) em conteudo-social e video-curto. São números do Denis, não de terceiros, e o relatório do Naruto já está no repo. Mantidas. Se o Denis considerar privadas, sai numa linha.
- **video-curto**: o Space se chama "Agent Content | @deniss.tech", mas o perfil ativo é @denisstein.ia. Isso está coerente com conteudo-social (o nome é do Space, não do perfil).

## 2. Executabilidade com as ferramentas reais

- **ffmpeg** (edicao-video): comandos corretos (ffprobe, concat demuxer × filtro, `subtitles`, `loudnorm -14 LUFS`, `+faststart`). OK.
- **assemble.py** (carrossel animado, vindo da PR #9): idêntico ao da PR. Teste de fumaça aqui: spritesheet 3×3 → GIF + MP4 gerados. OK (requer Pillow + ffmpeg).
- **local-search / importLeadsFile** (geracao-de-leads): o fluxo de importação em lote markdown está em `docs/funcionalidades.md`. O binário `local-search` é do Muse.
- **Vercel / DNS Doctor** (domain-check): o método da PR #8 usa `get_bulk_availability`/`get_bulk_price`. A versão nova aponta para os CONNECTOR.md do Muse. Nos dois casos, compra só com "sim, compra X".
- **Nenhum passo promete algo que a ferramenta não faz**: envio de WhatsApp, DM no Threads e selo de IA estão corretamente marcados como manuais/inexistentes.

## 3. O que já existe no repo

| Skill nova | No repo | Situação |
|---|---|---|
| carrossel-com-imagens | main `skills/carrossel-com-imagens` | **Atualizada no lugar** (v1.0.0 → v1.1.0 + `scripts/assemble.py`) |
| conteudo-social | PR #5 `agent-content-threads` | Supera a PR #5 (mescla atualizada pós-fusão de perfis e pós-pausa) |
| abordagem-whatsapp | PR #3 `whatsapp-vendas` | Supera a PR #3 (estados de intenção e gates mesclados) |
| qualificacao-diagnostico | PR #4 `business-radar` | Supera a PR #4 (gates de privacidade mesclados) |
| carrossel-com-imagens (animado) | PR #9 `animated-gif-carousel` | Supera a SKILL.md da PR #9; os testes da PR #9 não vieram no zip |
| domain-check | PR #8 `skills/domain-check` | Supera a PR #8 (método preservado + uso comercial) |
| funil (geração → pós-venda) | PR #1 (6 stubs Golden Lion) | Supera os stubs |
| — | PR #2 ERR, PR #20 document-completeness/cross-project | Sem equivalente; não tocadas |

Fechar ou não essas PRs é decisão do Antônio. Esta auditoria não fecha nem altera nenhuma PR.

**Divergência de estrutura na main:** existem `.agents/skills/` (carousel-studio) e `skills/` (carrossel-com-imagens). Segui `.agents/skills/` para as novas e atualizei a carrossel-com-imagens onde ela já está, para não duplicar. As PRs #1–#5, #8, #9 e #12 usam `skills/`; a #20 usa `.agents/skills/`. Os `skill.yaml` do Muse não foram trazidos (o padrão do repo é só SKILL.md).

## 4. Corte e fusão para 1 pessoa (proposta, nada foi cortado)

- **Núcleo diário (8):** geracao-de-leads (reduzida), qualificacao-diagnostico, abordagem-whatsapp + cadencia-outbound (**fundir**), conteudo-social, carrossel-com-imagens, video-curto + edicao-video (manter separadas: geram × editam), metricas-revops.
- **Sob demanda (6):** posicionamento-icp, domain-check, landing-pages, email-marketing, parcerias-indicacao e um bloco "fechamento" que **funde** demonstracao + proposta-comercial + negociacao-fechamento (três skills para uma conversa que o Denis faz sozinho).
- **Congeladas até haver gatilho (3):** trafego-pago (sem verba e com postagem pausada), pos-venda-retencao (sem cliente em onboarding), seo-presenca-local (a Parte B duplica a qualificação; fundir lá e manter só a Parte A).

## 5. O que não consegui verificar

- Se os nomes das ações do Space existem como escritos: elas vivem no Space do Muse, fora do repo e fora do meu alcance.
- O conteúdo dos relatórios 02–04 da auditoria do Muse: li a síntese (00) e o inventário do GitHub (01). Os demais foram usados só via síntese.
- Os testes da PR #9 (`tests/test_assemble.py`): não vieram no zip e não foram trazidos.
- Se o preço do README (M6) foi validado após a data de auditoria.

## 6. Correções feitas (registro completo)

32 substituições, todas de guardrail, nenhuma de método. Por skill: posicionamento-icp 5, email-marketing 4, parcerias-indicacao 4, qualificacao-diagnostico 3, abordagem-whatsapp 2, cadencia-outbound 2, demonstracao 2, e 1 em cada uma das skills conteudo-social, video-curto, landing-pages, trafego-pago, seo-presenca-local, geracao-de-leads, proposta-comercial, negociacao-fechamento, pos-venda-retencao e domain-check. Sem correção: edicao-video, metricas-revops, carrossel-com-imagens. Tipos: A1–A9 da seção 1.
