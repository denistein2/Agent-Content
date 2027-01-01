# Agent Content — instruções para agentes

- Leia o README e os documentos funcionais aplicáveis antes de alterar o projeto. Respeite o contrato editorial vigente e a aprovação humana antes de publicar.
- Para pedidos de carrossel, quadrinhos, cards sequenciais, mascote ou adaptação visual, leia `.agents/skills/agent-content-carousel-studio/SKILL.md` antes de gerar ou editar. Execute os gates e consulte `references/README.md` para recuperar as âncoras visuais.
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
