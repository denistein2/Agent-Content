---
name: editorial-recovery
description: Executar o radar e verificar uma entrega diária do Agent Content, da evidência à recuperação privada.
---

# Entrega editorial diária

Use este fluxo para preparar a pauta manual do Agent Content. A main é a especificação do rebuild e o aplicativo atual roda fora deste Git. O operador executa os comandos abaixo entre a pesquisa, a montagem do roteiro e o handoff. Consulte a [matriz de decisões](../../docs/recovery/2026-12-08/AC-P0-RECOVERY-001-DECISIONS.md) antes de aplicar política editorial ou comercial.

## Execução

Requisitos para validação e descoberta: Python 3.11 ou superior em Linux. Para exportação e recuperação, o caminho usa Pandoc, XeLaTeX e `pdftotext` no PATH. Faça entrada, saída e leitura de volta em áreas privadas separadas e fora de um checkout Git.

1. Execute `python skills/editorial-recovery/scripts/discover.py --hours 48` e guarde o JSON de descoberta na custódia local. A busca cobre Brasil e mundo. Cada candidato sai como `UNVERIFIED`. Complete com fonte primária, leituras diretas e corroboração. Use a página oficial de [GTA VI](https://www.rockstargames.com/VI) quando o feed falhar. Registre o motivo de indisponibilidade e quantas posições de ranking ficaram abertas.
2. Preencha o contrato abaixo com fatos, evidências e um rascunho que referencia seus IDs. Compile sem efeito externo com `python skills/editorial-recovery/scripts/editorial.py check ENTREGA.json`. Dados comerciais em conflito mantêm `DECISION_REQUIRED`.
3. Durante a revisão humana, revise o texto e cada alegação vinculada. Grave a referência da autorização, o horário e o valor de `draft_digest(entrega)` como `draft_sha256`. Alteração do rascunho ou de evidência vinculada invalida aquele aceite. O status de revisão nunca aciona uma publicação.
4. Rode `python skills/editorial-recovery/scripts/editorial.py stage ENTREGA.json PASTA_PRIVADA`. A pasta deve existir, pertencer ao operador e ter modo 0700. O resultado traz o digest do manifesto. Revisões idênticas devolvem os arquivos existentes. Alteração de conteúdo exige um novo número de revisão.
5. Transfira a revisão inteira somente após confirmar o destino privado autorizado. A rotina não inclui um cliente de upload. Use um nome de objeto que inclua identidade, versão e prefixo do digest do manifesto. Pesquise colisão de nome antes de gravar. Baixe o objeto pelo provedor em uma segunda operação, em uma área de leitura separada. Confira o hash de transporte e extraia somente os cinco arquivos esperados. Rode `python skills/editorial-recovery/scripts/editorial.py recover REVISAO_LIDA PASTA_PRIVADA_RESTAURADA --expected-manifest-sha256 SHA_ORIGINAL`. Registre destino, hora, manifesto e prova de leitura em custódia privada. O arquivo local mantém `NÃO SALVO` na ausência desse recibo externo. Em caso de transferência incompleta, preserve a revisão de origem e repita a verificação antes de atualizar seu status.
6. Após a leitura externa, rode `python skills/editorial-recovery/scripts/editorial.py check-readback REVISAO_LIDA --expected-manifest-sha256 SHA_ORIGINAL --provider-ref URL_PRIVADA_DO_OBJETO --downloaded-at HORARIO_ISO` para avaliar o gate final. Os bytes e o texto completo do PDF são conferidos com o manifesto e o Markdown. A referência e o horário são atestações do operador, fundamentadas na operação de download e na checagem das permissões. Guarde o recibo fora do Git. O modo `TEST` continua parcial após a leitura, e uma execução `LIVE` exige todos os gates aplicáveis para aprovação global.
7. Capture Lab somente em leitura e após a janela aprovada. Sem publicação ou coleta comprovada, mantenha ausência e explique no handoff. Nenhum dos comandos tem acesso a credenciais de Meta ou a APIs de escrita editorial.

Os códigos do comando diário são 0 para recuperação local verificada ou avaliação final integral, 1 para falha ou violação e 2 para avaliação/estágio parcial. O estágio local sempre deixa a comprovação persistente em aberto. Para reproduzir a suíte, rode `PYTHONDONTWRITEBYTECODE=1 python -m unittest discover -s skills/editorial-recovery/tests -v`.

## Contrato JSON versão 1

| Campo | Conteúdo |
|---|---|
| `schema_version, id, revision, created_at, timezone, mode` | Versão do schema 1, ID opaco, revisão inteira positiva, timestamp ISO 8601 com offset local e timezone `America/Sao_Paulo`, modo `LIVE` ou `TEST`. |
| `classification, destination` | `PRIVATE` ou `SANITIZED` para classificação. O estágio exige destino `PRIVATE` para qualquer conteúdo. |
| `hypotheses, pending, next_steps, run_refs` | Listas de texto, com pelo menos uma referência de execução. |
| `radar.window_hours, radar.searches` | 24–48 horas, buscas com `region` BR/WORLD, `topic`, `url`, `consulted_at`, `result` e `note`. Após leitura factual use `REVIEWED`, `NO_CONFIRMED_EVENT` ou `UNAVAILABLE`. Transfira os registros de descoberta após a triagem. |
| `radar.items` | Objetos com `id, topic, region, kind, sensitive, claim, event_at, evidence`. Use os tópicos de `editorial.TOPICS`, `NEWS/EVERGREEN/RUMOR` e data do evento com hora/fuso ou `null`. |
| `radar.items[].evidence` | `READ` com URL original, título (`title`), fonte (`publisher`), `published_at, consulted_at, primary, independence_group, claim, excerpt`. Para `UNAVAILABLE` inclua o endereço tentado, horário e erro. Os grupos de independência identificam origens editoriais distintas, mesmo quando há republicação em hosts diferentes. |
| `draft` | `text, claim_ids, subject, audience, comment_motivation, candidate_tag, trending_now_ref, community`. Os dois últimos valores de referência/tag aceitam null. Para `community`, use status `VERIFIED/NOT_VERIFIED/N/A`, `note` e, se verificada, `name, official_interface_ref, checked_at`. Trending Now permanece separado. |
| `human_review` | `PENDING/REJECTED/APPROVED`. Aprovação exige `reviewer, ref, reviewed_at, draft_sha256`. |
| `policy_decisions` | Lista por ID `funnel/script_path/pilot_duration/observation_windows/threads_scope`. Para `APPROVED`, informe `authority, approval_ref, approved_at, value`. Use `DECISION_REQUIRED` diante de conflito. |
| `lab, official_algorithm, microbenchmark, external_calculator` | Gate com `status, note` e, no PASS, `ref, checked_at`. Lab em PASS exige `tabs_read`. Algoritmo em PASS exige fonte oficial Meta e `published_at`; calculadora em PASS exige endereço e descrição da verificação funcional. |
| `posts, observations, experiment_protocols` | Podem ficar vazios quando não há dado reconciliado. A seguir, os campos de cada lista. |
| `publication_executed, scheduling_executed` | Booleanos para efeitos desta execução. O gate diário requer ambos em `false`. Eventos históricos comprovados ficam em `posts`. |

- **Post** `id, experiment_id, status` (`PLANNED` ou `PUBLISHED`). Post publicado exige `url, published_at, record_ref`. Pares exigem também `variant` A/B e `controls_ref`.
- **Observação** `post_id, checkpoint_hours, observed_at, scope, ref, views, events`. `scope` admite POST ou ACCOUNT. As chaves de `events` estão em `editorial.METRICS`. Use null para contagens ausentes. Vendas observadas exigem `sales_attribution_ref`.
- **Protocolo** `id, approval_ref, checkpoints_hours, tolerance_minutes`. Para comparação, inclua `comparison_checkpoint_hours, variable` e `pairs` com IDs de posts A e B na ordem cronológica dos blocos. Três pares equivalentes e alternados permitem diferença descritiva na mesma idade do post. Taxa indisponível aparece como `null`/N/A. Guarde as metas candidatas e os controles no ambiente privado.
- **Janela e ranking** A atualidade usa as datas do evento e da publicação, e a leitura dentro da janela. Quando o evento é o anúncio, use o instante comprovado do anúncio. A nota ordena somente `VERIFIED_RECENT`. Uma notícia antiga republicada e um evento sem data suficiente ficam fora. Para política, segurança e economia, o gate exige fonte primária e corroboração independente.
- **Responsabilidade** O validador confere consistência e proveniência declarada. A qualidade semântica dos trechos, a descoberta de alegações na copy, a realidade da revisão humana e a verificação de permissões no provedor dependem de operador e auditor. O ranking pode conter entre zero e cinco itens.

O corpus sintético nos testes cobre o formato e todos os caminhos básicos. Os dados editoriais saem em JSON, Markdown e PDF com manifesto. Os estados dos gates e as referências de leitura ficam no relatório de avaliação e no handoff.
