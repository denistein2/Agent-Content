# Agent Content — instruções para agentes

- Leia o README e os documentos funcionais aplicáveis antes de alterar o projeto. Respeite o contrato editorial vigente e a aprovação humana antes de publicar.
- Para pedidos de carrossel, quadrinhos, cards sequenciais, mascote ou adaptação visual, leia `.agents/skills/agent-content-carousel-studio/SKILL.md` antes de gerar ou editar. Execute os gates e consulte `references/README.md` para recuperar as âncoras visuais.
- Para arte única de feed no padrão da marca (o que faz / o que vende, vitrine de produtos, resposta visual a um post), siga `.agents/skills/arte-marca-stein/SKILL.md`.
- Arquive cópias das entregas (artefatos e imagens) na estrutura existente do Google Drive do Agent Content. Verifique a cópia e registre bloqueios; não altere compartilhamento sem autorização.
- Não trate especificações como funcionalidades implementadas. Não invente métricas, depoimentos, execução ou aprovação.

- Local Quality Gate (candidato a piloto, não política vigente): em missão que autorize o piloto, consulte `.agents/skills/bateria-ci-local/SKILL.md` e aplique a validação local pertinente. Não altera gates, publicação ou autoriza execução; promoção exige nova decisão humana.

## Vídeos em Criar → Edição de vídeo

- Para vídeo mudo, cortes, repetições ou extensões de uma mesma tomada, comece por `.agents/skills/agent-content-video-diagnostico/SKILL.md`.
- Para remontar uma sessão, reparar frases, editar uma apresentação, sincronizar imagem e voz ou preparar legendas, siga `.agents/skills/agent-content-video-montagem/SKILL.md`. Recupere primeiro o roteiro, as referências autorizadas e o diagnóstico.
- Antes de entregar um vídeo, aplique `.agents/skills/agent-content-video-revisao/SKILL.md`. Separe medições de revisão humana. Preserve os originais e mantenha brutos e falas privadas fora do Git.

## PR com conflito pode ser fechada automaticamente (decisão do Denis, 01/01/2027)

- PR aberta com status `merge: conflicting` pode ser fechada automaticamente, sem pedir o sim do Denis.
- Ao fechar: manter o branch preservado, registrar no fechamento que o motivo é o conflito e, se o conteúdo útil já tiver sido preservado em outra PR, citar qual.

## Testes locais antes do GitHub Actions (decisão de Denis, 23/12/2026)

1. Antes de cada push, rode localmente as validações que o projeto já tem (lint, tipos, testes, build).
2. Em commits intermediários, escreva `[skip ci]` na mensagem, para o push e a PR não dispararem workflows.
3. Use o GitHub Actions (minutos pagos) só para fechar a auditoria: com o local verde no SHA candidato, faça o commit final sem `[skip ci]` (pode ser vazio).
4. O que não der para rodar localmente é `NOT_RUN` ou `BLOCKED`, nunca `PASS`.
5. Esta regra não muda gates, checks obrigatórios, revisão independente nem quem faz merge.

## Encaminhamento ao QA (decisão do Denis, 01/01/2027)

- Sempre que houver necessidade de revisão independente de requisitos, elaboração de planos de teste ou análise de PRs, encaminhe a demanda ao QA. Informe o tópico e, quando houver, o repositório, a PR e o SHA. Reaproveite a análise existente se o escopo e a versão forem os mesmos.
- O parecer do QA preserva a revisão e o voto próprios dos responsáveis. Não autoriza merge, deploy nem execução fora do escopo aprovado.
