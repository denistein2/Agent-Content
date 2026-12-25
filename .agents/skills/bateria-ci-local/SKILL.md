---
name: bateria-ci-local
description: Validar localmente antes de consumir minutos do CI oficial, com evidência do SHA e isolamento.
---

# Local Quality Gate (LQG) — Agent-Content

Candidato v0.2. Diretriz transversal de Denis em 14/12/2026; correções autorizadas em 17/12/2026. A Factory mantém a metodologia compartilhada. Lifecycle: CANDIDATE — proposta para piloto explicitamente autorizado; nem a presença neste repositório nem o merge do overlay ativam política obrigatória. Promoção somente após ensaio real aplicável, auditoria independente e Gate Humano. As instruções abaixo são procedimentos condicionais do piloto; não alteram os gates vigentes.

## Procedimento de validação

1. Leia instruções, workflows, scripts e contratos no SHA observado; identifique jobs, dependências e critérios de aceite. Não invente ferramentas, testes ou equivalência.
2. Use worktree descartável em HEAD verificado, ambiente sem credenciais, usuário comum, dependências fixadas, portas livres e dados sintéticos. Inspecione código e lifecycle antes de executar. Sem sudo, banco compartilhado, .env real, instalação não autorizada, publicação ou rede externa não autorizada.
3. Antes de push/CI, rode testes aplicáveis em sequência, com RED/GREEN e negativos; falha em pré-requisito bloqueia dependentes. PostgreSQL nativo ou Chrome instalado são opções se compatíveis, nunca requisitos universais. Registre skips e repita suítes flaky em ambiente novo. Draft de evidência de falha continua permitido.
4. Relate SHA, versões, comando, duração, exit code, totais e logs saneados fora do repo, com PASS_LOCAL, FAIL_LOCAL, BLOCKED, NOT_RUN. Teste pulado nunca conta como PASS: ele é NOT_RUN com motivo. Se o recurso existe na máquina, o teste roda de verdade. Encerre somente processos próprios. Uma rodada verde não prova correção de flake.
5. Local não substitui CI hosted nem auditoria independente. Reserve CI oficial para o SHA candidato e integração conforme gates vigentes. Não altere workflow, required checks, permissões, billing, deploy ou merge. Agrupe correções coerentes e meça minutos antes de propor otimizações.

## Adaptação local
A main observada contém especificações e landings, sem package.json nem workflow de CI. Validar referências, consistência dos contratos, HTML e links em navegador isolado com dados fictícios, quando aplicável. Não inventar build/teste npm. Quando o rebuild tiver código, ler scripts reais e CI no SHA; aplicar lint, tipos, unitários, build, contratos e E2E conforme existirem. Testes não publicam posts, não enviam mensagens, não consultam APIs pagas, não acessam clientes nem Supabase real.
