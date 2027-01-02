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

## Ambiente de testes do QA (§ 2, item 2)

- Antes de testar, o QA cria um clone ou worktree próprio do repositório ou solicita e aguarda uma cópia. O QA confere a versão e testa apenas na própria cópia. A pasta de trabalho de outro agente serve apenas como origem da cópia.

## Correção de falhas de processo (§ 4.1)

1. Registre o esperado, o observado, o impacto e a evidência. Procure uma tarefa equivalente antes de abrir outra.
2. Na mesma interação, encaminhe a falha ao executor ou responsável da área pelo canal autorizado. Informe escopo, prova esperada, critério de aceite e próxima conferência. Registre responsável, referência do envio e estado. Uma mensagem na fila ainda aguarda aceite.
3. O executor devolve o resultado com prova ou indica o bloqueio e a próxima ação. A coordenação confere a entrega e cobra pendências na próxima rodada. Se faltar resposta ou a correção falhar, reencaminha ou redistribui e registra a causa. Só leva ao titular decisões reservadas ou bloqueios que dependam dele. Mantém o restante em andamento.
4. Preserve a revisão independente. Em PRs, o QA avalia cada versão em cópia própria e a coordenação confere a cobertura por repositório, PR e SHA. Contagem isolada não conclui revisão. Registre repositório, PR, SHA, base, condições e parecer. Reaproveite provas do mesmo escopo, versão e condições. Identifique o responsável e a próxima ação de cada pendência.
5. Encerre a ocorrência somente com a correção comprovada. Na próxima execução comparável, verifique e registre se a falha voltou.

## Distribuição de mudanças de fluxo (§ 4.3)

- Ao criar ou alterar um fluxo, avise a coordenação pelo canal autorizado. Ela registra a mudança e atualiza as instruções de todos os agentes, respeitando funções, permissões e desativações.
- Distribua a regra somente nos 12 repositórios da lista fechada mantida pela coordenação, que prevalece sobre ordens anteriores. Confirme cada destino na lista vigente. Não inclua novos projetos automaticamente. Os demais passam por avaliação individual de autoria, utilidade, sobreposição e possibilidade de demonstração no portfólio. Propor inclusão, melhoria ou consolidação. Antes de arquivar os sem utilidade, verificar trabalho aberto, uso e dependências, registrar prova e preservar histórico. Não publicar material privado.
- Preserve as regras locais. Confira os guias equivalentes e crie AGENTS.md se faltar. Teste localmente antes de enviar ao GitHub. Reutilize uma PR compatível ou abra um rascunho no próprio repositório. Não altere a origem de um fork nem desarquive projetos.
- Envie cada PR e SHA ao QA. A coordenação confere por destino a versão, a prova, o estado, o responsável e a próxima ação. Distinga edição local, PR aberta e integração na base. Reconcilie o inventário na rodada seguinte, mantenha pendentes os itens sem comprovação e trate omissões, divergências e bloqueios pelo § 4.1.
- Mantenha os requisitos de CI, revisão, votos e autorização do titular. Este fluxo não autoriza merge, publicação ou deploy.

## Encerramento de tópicos com evidência (§ 4.4)

Os responsáveis informam resultado e prova no retorno, sem aguardar a rodada de conferência.

1. Use um ID por entrega e confira o registro mais recente antes de atuar. Priorize concluir o que já começou. Encaminhe falhas pelo § 4.1 na tarefa existente. Se a próxima conferência vencer sem avanço, cobre ou redistribua e registre a causa.
2. Encerre somente após conferir o critério de aceite na fonte e na versão corretas. Registre data, responsável, prova e SHA aplicável. Distinga uma etapa entregue do objetivo completo. Reabra em caso de regressão ou prova invalidada.
3. Sem aceite, registre a lacuna, o responsável, a ação e a próxima conferência. Separe as decisões reservadas ao titular. Não repita avisos sem novidades. Não arquive conversas nem execute ações externas fora da esteira; PRs seguem QA, votos e CI.
4. Na rodada seguinte, confira encerramentos indevidos, reaberturas, atrasos e cobranças duplicadas. A distribuição desta regra respeita os limites do § 4.3.

Não publique dados internos.
