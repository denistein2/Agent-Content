# STEIN-CAROUSEL-OSS-001 — Avaliação e integração
Data: 2026-12-02. Status: proposta, sem execução de código externo.
## Evidências e candidatos
- https://github.com/social-media-skills/instagram-carousel-skill — MIT, Python/Pillow, JPEG 1080x1350, manifest, contact sheet e revisão editorial. Primeiro candidato para PoC. Desabilitar publicação WoopSocial.
- https://github.com/amigoscode/skills — MIT, skill carousel com Playwright, PNG, FFmpeg, PDF e legendas. Segundo candidato: rebranding, remover ativos de terceiros sem autorização, testar saída silenciosa.
- https://github.com/alexgusevski/carouselbot — MIT, editor local e MCP, exportação PNG; candidato a interface humana após PoC CLI.
- https://github.com/qwaverob/animated-carousel-skill — MIT, HyperFrames/FFmpeg, QA de MP4; candidato posterior, verificar licenças transitivas.
- https://github.com/BlackBoxVision/carousel-generator e https://github.com/hadagalberto/FeedGenie — pesquisa somente, licença não confirmada; não incorporar.
Licenças indicadas nas páginas públicas, não auditadas em commits fixados. Sem benchmarks, testes, instalação ou fork realizados.
## Decisão proposta
Manter Agent-Content como orquestrador; implementar adaptador CLI primeiro, MCP depois. Não copiar repositórios inteiros; fixar SHA, registrar LICENSE, NOTICE, procedência, dependências, direitos de fontes/imagens e alterações em THIRD_PARTY_NOTICES.md. Fork apenas se manutenção própria justificar. Não executar scripts de instalação antes de revisão.
## Missão Codex
1. Inventariar main e PRs abertas; não sobrescrever skills ou documentos existentes. Ler README e criar AGENTS.md/CLAUDE.md apenas se ausentes e necessários, em branch de trabalho.
2. Clonar candidatos MIT em diretório isolado; registrar commit SHA, revisar scripts, dependências, chamadas de rede, execução de shell, envio de dados e licenças. Não usar credenciais nem publicação.
3. Renderizar a mesma pauta sintética em Instagram Carousel Skill e Amigoscode carousel, sem rede após dependências revisadas. Comparar qualidade, tempo, bytes, repetibilidade e facilidade de uso. Não declarar testes verdes sem logs.
4. Definir schema JSON de entrada independente (data, horário BRT, plataforma, objetivo, tema, fontes, slides, CTA, legenda, brand). Adaptador deve preservar textos em português e suportar exportação PNG/JPEG numerada, manifesto, preview, legenda e ZIP; MP4 opcional. Sem publicação automática.
5. Testar resolução, ordem, texto cortado, contraste, ausência de dados fictícios, fontes das afirmações, links, integridade ZIP e saída por horário. Avaliar imagem em tela móvel; exigir revisão humana.
6. Entregar uma PR draft com evidências, testes, decisão e handoff. Não fazer merge, deploy, publicar, enviar dados ou ativar MCP sem gate.
## Contrato de saída
`output/AAAA-MM-DD/HHhMM/{01.png,02.png,legenda.md,manifest.json,preview.png}` (JPEG permitido se explicitado). ZIP diário, sem credenciais, leads ou dados privados no Git público. Saída local enquanto Drive indisponível.
## Hipótese editorial
Comparar texto vs carrossel e vídeo em blocos horários rotativos. Medir views, likes, respostas, reposts e seguidores por 1000 views se atribuíveis. Coletar 60 min, 24h, 72h. Não confundir formato, tema e horário. Evitar aparência genérica com experiência real, fotos/prints próprios autorizados e voz pessoal; não inventar relatos.
## Gate
PoC com 2 motores, comparação reproduzível, licenças verificadas e revisão independente. Só depois escolher integração, fork ou MCP.
