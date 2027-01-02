# Changelog — Agent Content

Regra: toda atualização tem data, descrição do que mudou e o que foi mexido.
Registro oficial a partir de 07/12/2026.

## 29/12/2026

- **Vídeos verticais com arte 2D e economia de tokens**
  (`.agents/skills/videos-verticais-com-arte-2d/SKILL.md` e
  `.agents/skills/economia-de-tokens-em-video/SKILL.md`): entram o método
  local para vídeo 9:16 com arte oficial 2D, HTML/CSS/JS, preview, render
  parcial, áudio, montagem, QA e entrega, e a skill de contexto para registrar
  estado, reaproveitar quadros por intervalo e retomar sem reler logs ou
  imagens já aprovados. A segunda inclui modelo de estado, script de
  inventário somente leitura e testes locais. Índice de skills atualizado.
## 16/12/2026

- **Métricas vazias sem zero no banco (`003_metricas_sem_zero.sql`):** `views`,
  `likes`, `replies`, `comments` e `reposts` em `insight_days` e `insight_posts`
  passaram a aceitar `NULL` e perderam `DEFAULT 0`. Zeros históricos não foram
  alterados porque não há como distinguir zero real de campo vazio.
- **Relatórios manuais gravando `null` (`site/app/app.js`):** removidos os
  fallbacks `?? 0` de `views`, `likes` e `replies` em `renderRelatorios`. Campo
  em branco grava `null` e exibe `—`; `0` digitado continua sendo gravado como
  `0`.
- **README atualizado para o estado real (`README.md`):** seção Status,
  Stack (incluindo ordem de aplicação da `003_metricas_sem_zero.sql` antes do
  app) e Estrutura de pastas.

## 15/12/2026

- **Peça de conversão (AC-VENDA-INTEGRATION-001)**, só skills e docs:
  `conteudo-social` 1.2.0 ganha a ficha opcional da peça de conversão (dor,
  objeção, evidência, oferta, CTA único) e um exemplo sintético;
  `agent-content-carousel-studio` 1.1.0 ganha função por card, quantidade
  livre, checagem de glifo e regressões R13–R17; `carrossel-com-imagens` 1.1.1
  ganha a tabela de proporção por modo; `qualificacao-diagnostico` 1.2.0 ganha
  a triagem de comentário/DM inbound; `metricas-revops` 1.0.1 e
  `engenharia-reversa-resultados` 0.1.1 ganham as regras de atribuição e o
  teste candidato. Índice alinhado à `PRECEDENCIA-CADENCIA.md`. Proposta e
  experimento em `docs/operacao/PROPOSTA-AC-VENDA-INTEGRATION-001.md`.
  Testes em `tests/skills/`. Avaliador (`analisador.md`) sem mudança; nada
  publicado.

## 09/12/2026

- **Roadmap 2027 dos 7 pilares** (`docs/roadmap/AC-ROADMAP-2027.md`): meta de
  ter marketing, branding, design, conteúdo, distribuição, automação e prova
  rodando num negócio real até o Natal de 2027. Situação de cada pilar,
  fluxograma do projeto e linha do tempo em Mermaid, critérios de pronto por
  trimestre, decisões pendentes (D1–D5) e riscos. Só documentação.

## 07/12/2026

- **Termômetro do avaliador + trava + corretor automático**: sai o 0–100,
  entra Ruim / Bom / Excelente (Excelente a partir de 80); post Ruim (<60)
  não publica; avaliação automática; botão "Corrigir automaticamente"
  reescreve o post até Excelente.
- **Correção do botão "Publicar no Threads" + CTA duplicado:** os 6 posts da
  pauta do Dia 7 foram gravados com canal "Threads" em vez de "threads" e o
  botão nem aparecia; servidor passou a normalizar o canal. O CTA não é mais
  anexado de novo quando o fio já termina com ele (prévia, "Copiar texto" e
  publicação).
- **Piloto automático de posts:** painel no topo da Agenda — ideia + canal →
  post completo (gancho, variações, fio, CTA) com avaliador rodado, salvo
  como rascunho.
- **Diagnóstico automático de leads:** toda importação e todo lead criado
  enfileiram a análise de Oportunidades; botão "Analisar todos sem
  diagnóstico" drena o backlog em rodadas de 30.
- **Painel Oportunidades no Leads:** diagnóstico por canal (Site, Instagram,
  Threads, Facebook, Google Maps) com situação e "O que oferecer"; Arte no
  Doce entrou com o diagnóstico verificado.
- **Menu em grupos:** Planejar, Criar, Publicar, Vender, Medir, Ajustes.
- **Follow-up "Precisa cutucar":** leads parados 3+ dias com texto pronto.
- **Produtos e Serviços, Cadastros, Integrações, Clientes, Financeiro,
  Piloto + Termo de Piloto, Feedback, Contrato/LGPD, línguas PT/EN/ES.**

## 06/12/2026

- **v2:** botão "Publicar no Threads" (só Pronto, com confirmação por toque),
  agendamento com confirmação, campeões (1.000+ views) com V2, Experimentos,
  avaliador pré-post, sugestões de bio e pós-publicação.
- **Relatórios:** números reais de Threads/Instagram, atualização manual e
  noturna.
- **Leads:** funil de 8 estágios, importação em lote (80 leads: 50 docerias,
  10 restaurantes, 20 lancherias).

## 05/12/2026

- **Criação do Space:** caderno editorial para Threads (principal) e
  Instagram (reaproveitamento); lembrete diário 11:45 antes da âncora 12:15;
  fixado nas abas principais.

## Nota sobre o código

O Space não é um site de arquivos HTML/CSS/JS soltos — é um aplicativo
fullstack (TypeScript, servidor e banco de dados) que roda na plataforma do
Muse, por isso o código-fonte dele não pode ser exportado nem subido no
GitHub como está. O caminho para ter o código próprio é o rebuild descrito
no README deste repositório: mesmo produto, código próprio, hospedagem
própria. Páginas estáticas (landings, em `landing/`) podem ser exportadas
como HTML único.
