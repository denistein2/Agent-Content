# Prompt — Implementar a API v1 do Agent Content (central de conhecimento dos agentes)

**Para:** ChatGPT (hora do ERP + AgentFactory) ou Claude (hora do Extense + Stein Brain) — quem pegar primeiro.
**Contexto:** o Denis pediu para centralizar o conhecimento dos agentes numa API, em vez de cada agente carregar sua própria cópia das regras. A especificação já existe; este prompt é só a implementação.

## O que já existe (ler antes de escrever código)

- Repositório `denistein2/Agent-Content`, branch `main`.
- Especificação OpenAPI: `docs/api-agent-content.yaml` — endpoints, formatos e regras. Seguir ela à risca.
- Fonte de verdade: os `.md` do repositório — `docs/relatorio-geracao-video-naruto.md` (heurísticas H1–H12, processo de vídeo, custos), `analisador.md` (avaliador), `docs/arquitetura-externa.md` (banco único multi-tenant, a visão de longo prazo).
- Relatório completo do primeiro caso de uso (o Reel Naruto/Jiraiya): `docs/relatorio-geracao-video-naruto.md`, seção 8.

## O que construir

Uma API v1 pequena, com os 6 endpoints da especificação:

- `GET /v1/heuristics` (+ filtros `tema`, `status`)
- `GET /v1/heuristics/{id}`
- `GET /v1/processes/video-generation`
- `POST /v1/generations`
- `GET /v1/generations`
- `GET /v1/costs/summary`

## Regras obrigatórias

1. **A API lê os `.md` do repositório como fonte** — não copiar as heurísticas para dentro do código nem para um banco separado nesta v1. Se um `.md` mudar, a API passa a servir o novo conteúdo sem deploy.
2. **Nunca inventar dado.** Campo sem valor vem nulo — nunca estimado. Isso inclui `custo_tokens`: só preencher quando a ferramenta informar.
3. **Heurística nunca é apagada** — só depreciada, com motivo e data.
4. **Sem banco pesado na v1.** Persistência do ledger (`generations`) em arquivo JSON versionado no repo ou arquivo local do serviço — o suficiente para começar. Nada de provisionar banco novo sem falar com o Denis.
5. **Autenticação simples na v1:** token fixo por variável de ambiente, só para os agentes da Stein. Nada de OAuth nesta v1.
6. **Nada de dado real de cliente** nesta v1 — só heurísticas, processos e o ledger de gerações.
7. **Não prometer prazo de produção.** Entregar o código + como rodar localmente + o que falta para subir em produção (o Denis decide o deploy).

## Stack (sugestão, não obrigação)

Node.js (Express/Fastify) ou Python (FastAPI) — o que for mais rápido de entregar com qualidade. O importante é: ler os `.md`, servir o OpenAPI, e os 6 endpoints funcionarem com os exemplos da especificação.

## Entrega

1. Código no repositório (pasta nova, ex.: `api/`), com README de como rodar.
2. Exemplos de requisição/resposta de cada endpoint (curl).
3. O ledger já populado com a primeira geração: o Reel Naruto/Jiraiya — 16 clipes, 156 s, ~71,2 MB, ferramenta `media.generate_video`, verificação por quadros + transcrição (ver seção 6 do relatório).
4. Lista do que ficou pendente para produção (deploy, domínio, token por agente).

## Guardrails (não negociar)

- Não inventar métricas, preços, prazos ou garantias.
- Não expor nada do Muse, do Space ou de contas pessoais na API.
- Não mudar o `analisador.md` nem as heurísticas — a API só serve o que já está documentado.
- Se alguma parte da especificação for inviável, explicar o porquê e propor a alternativa — não improvisar em silêncio.
