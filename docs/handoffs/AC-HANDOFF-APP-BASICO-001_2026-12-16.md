# AC-APP-BASICO-001 — Relatório (PR A)

- **Branch:** `fix/ac-app-basico-001`
- **SHA base:** `7f01144` (`main`, merge da PR #26)
- **SHA de código validado (A1–A5):** `e4b5d45` (com atualização posterior em `tests/db/test_migrations.py` e neste relatório)
- **Voltas do loop:** 3 voltas (1ª volta: implementação + bateria 1–4 + tentativa de item 5 travada no sandbox; 2ª volta: timeout de 60s e limpeza de temporários do Postgres; 3ª volta: `GRANT ALL ON TABLE auth.users` no stub `auth`, falha explícita quando Postgres existe mas não inicia/conecta, e `AC_SKIP_DB_TESTS=1` para skip intencional)
- **PR B (`fix/ac-acesso-banco-001`):** não iniciada por instrução explícita do Denis para parar após abrir a PR A em draft.

## O que mudou (arquivo → por quê)

- `supabase/migrations/003_metricas_sem_zero.sql` (A1): remove `NOT NULL` e `DEFAULT 0` de `views`, `likes`, `replies` em `agent_content.insight_days` e de `views`, `likes`, `comments`, `reposts` em `agent_content.insight_posts`, alinhando o banco à Regra nº 1 (`NULL` → `—`, sem converter zeros históricos e sem mexer em `campaign_fetches.leads_imported` nem `catalog_items.position`).
- `site/app/app.js` (A2): em `renderRelatorios`, remove `?? 0` de `views`, `likes` e `replies` para gravar `null` quando o campo estiver em branco e manter `0` quando digitado.
- `AGENTS.md` (A3): remove apenas as duas linhas soltas de sobra de merge (`docs/local-quality-gate-20261214` e ` main`).
- `README.md` (A4): atualiza a seção Status com o app v1 em `site/app/` (8 telas funcionando e restante "em breve"), separa em Stack o que existe hoje da arquitetura-alvo (Next.js marcado como alvo, não decidido) e atualiza a Estrutura de pastas para a árvore real, preservando Preço, Regras invioláveis e Limites honestos.
- `CHANGELOG.md` (A5): adiciona entrada `## 16/12/2026` no topo resumindo A1–A4.
- `tests/db/test_migrations.py` (item 5, sem credenciais): suíte descartável para PostgreSQL local com timeout de 60s, `GRANT ALL ON TABLE auth.users TO anon, authenticated, service_role`, `SkipTest` apenas quando PostgreSQL não existe na máquina ou quando `AC_SKIP_DB_TESTS=1` está ativo, e falha explícita (sem mascarar como skip) quando o PostgreSQL existe mas não inicia/conecta.
- `docs/handoffs/AC-HANDOFF-APP-BASICO-001_2026-12-16.md`: este relatório.

## Bateria (PR A)

| Item | Comando | Exit | Status | Duração |
|---|---|---|---|---|
| 1. Sintaxe do app | `Copy-Item site/app/app.js <scratch>\app.mjs -Force; node --check <scratch>\app.mjs` | 0 | `PASS_LOCAL` | 0.17s |
| 2. Quality gate do repo | `python -I scripts/quality_gate.py --root .` | 0 | `PASS_LOCAL` | 0.99s |
| 3. Testes do carrossel | `python -I -m unittest discover -s skills/carrossel-com-imagens/tests -v` | 1 | `BLOCKED` | 0.33s |
| 4. Checagens da missão | Verificação Python equivalente a `! grep` (`?? 0` em `app.js`, sobras em `AGENTS.md`, `Nenhum código de aplicativo` em `README.md`) | 0 | `PASS_LOCAL` | 0.09s |
| 5. Banco local descartável | Sem `AC_SKIP_DB_TESTS=1`: `python -I -B -m unittest discover -s tests/db -v` (falha porque Postgres existe e o sandbox bloqueia bind de socket). Com `AC_SKIP_DB_TESTS=1`: `OK (skipped=1)` (`Pulado intencionalmente via AC_SKIP_DB_TESTS=1`) | 1 (sem flag) / 0 (skip com `AC_SKIP_DB_TESTS=1`) | `NOT_RUN` | 4.45s / 0.18s |
| 6. Olho no navegador | Não executado (escopo reduzido para itens 1–4 + fechar PR A em draft) | — | `NOT_RUN` | — |

Checagens complementares locais (fora dos itens numerados):
- `pglast.parse_sql` em `supabase/migrations/003_metricas_sem_zero.sql`: `PASS_LOCAL` (`exit=0`, `0.61s`–`2.61s`, 2 comandos `ALTER TABLE` parseados).
- Verificação Node de `n("") === null`, `n("0") === 0`, `dash(null) === "—"`, `dash(0) === "0"` extraído de `site/app/app.js`: `PASS_LOCAL` (`exit=0`, `0.23s`).

## Decisões que tomei (e por quê)

- Conferi todas as colunas de `insight_days` e `insight_posts` em `001_initial_schema.sql` e `002_spec_gaps.sql`: apenas `views`, `likes`, `replies` (`insight_days`) e `views`, `likes`, `comments`, `reposts` (`insight_posts`) tinham `NOT NULL DEFAULT 0`. As colunas adicionadas na `002` (`accounts_reached`, `link_clicks`, `shares`, `quotes`) e `followers`/`bio_link_taps` já aceitam `NULL`.
- Mantive `tests/db/test_migrations.py` com timeout de 60s (`initdb`, `pg_ctl -w -t 15`, `psql`), `GRANT ALL ON TABLE auth.users` no stub `auth`, e `unittest.SkipTest` restrito a dois casos: ausência de PostgreSQL na máquina ou `AC_SKIP_DB_TESTS=1` ligado. Quando o PostgreSQL existe e falha ao iniciar/conectar, o teste falha explicitamente com o log do servidor (teste pulado nunca conta como `PASS`).
- Não instalei `Pillow` nem `ffmpeg` localmente por respeito à regra de não fazer instalação não autorizada na bateria local (`bateria-ci-local`).
- Deixei o arquivo `AC-APP-BASICO-001_Missao-Loop.md` fora do Git (untracked), sem alteração nem commit, para não sujar o escopo da PR.

## O que ficou BLOCKED / NOT_RUN (e o que destrava)

- **Item 3 (`skills/carrossel-com-imagens/tests`):** `BLOCKED` localmente por ausência do pacote `Pillow` (`ModuleNotFoundError: No module named 'PIL'`) e do binário `ffmpeg` no ambiente Python 3.14 Windows. **O que destrava:** rodar no CI oficial do GitHub Actions (`.github/workflows/quality-gate.yml` instala `ffmpeg` e `pillow`) ou autorizar instalação local de `pillow`.
- **Item 5 (`tests/db/test_migrations.py`):** `NOT_RUN` (nunca `PASS`). Sem `AC_SKIP_DB_TESTS=1`, o teste detectou o PostgreSQL 18.4 local e falhou em 4.45s (`exit=1`) porque o sandbox bloqueou o bind do socket (`could not bind Unix address .../.s.PGSQL.*: Permission denied`). Nesse ambiente bloqueado, foi executado com `AC_SKIP_DB_TESTS=1` (0.18s, `OK (skipped=1)` — `Pulado intencionalmente via AC_SKIP_DB_TESTS=1`). A sintaxe SQL da `003` e do `AUTH_STUB_SQL` foi validada offline via `pglast`, mas a execução runtime contra PostgreSQL **não** ocorreu. **O que destrava:** rodar `python -I -B -m unittest discover -s tests/db -v` (sem `AC_SKIP_DB_TESTS=1`) em terminal local com PostgreSQL fora do sandbox ou no Supabase de staging/dev.
- **Item 6 (navegador isolado):** `NOT_RUN` por encerramento antecipado após itens 1–4. **O que destrava:** servir `site/` com `python -m http.server` e abrir `/app/` no navegador verificando o console.
- **PR B (`fix/ac-acesso-banco-001`):** `NOT_RUN` conforme instrução de parar após a PR A em draft.

## O que o Denis precisa fazer

1. **Antes do merge:** aplicar `supabase/migrations/003_metricas_sem_zero.sql` no Supabase (SQL Editor do projeto `oczbekngpvutbjwdcwvf`) e conferir que as colunas `views`, `likes` e `replies` de `agent_content.insight_days` e `views`, `likes`, `comments` e `reposts` de `agent_content.insight_posts` aceitam `NULL` (sem `NOT NULL`/`DEFAULT 0`). O app novo grava campo vazio como `NULL`; sem a `003` o banco recusa e o salvamento falha. O app antigo continua funcionando com a `003` aplicada porque grava `0` explícito em `views`, `likes` e `replies`; a `003` só relaxa `NOT NULL`/`DEFAULT` e não apaga dados nem converte zeros antigos.
2. Revisar e mergear a PR A (`fix/ac-app-basico-001`), conferindo o resultado do CI oficial no GitHub Actions (especialmente o item 3 com `pillow`/`ffmpeg`).
3. Decidir quando iniciar a PR B (`fix/ac-acesso-banco-001`: `004_acesso_no_banco.sql`, `hasAccess()` com `free_until` e unificação da skill `domain-check`).

## Riscos

- Zeros antigos em `insight_days` e `insight_posts` continuam `0` (não dá para distinguir se eram `0` reais ou campo vazio gravado antes da `003`).
- A migration `003` foi validada por parser AST (`pglast`) e revisão contra `001`/`002`, mas **não** foi executada em PostgreSQL em execução devido ao bloqueio de porta do sandbox.
