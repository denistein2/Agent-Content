# AC-P0-RECOVERY-001 — auditoria

## G0 · 08/12/2026

`denistein2/Agent-Content` é público, com remoto HTTPS e branch padrão `main`. O clone inicial estava limpo em `c9419117b2e03c30ab25bd3bc39c3c0cfac593b8`. A main histórica era `9e6a59f1fc9d839027069ba14959bbc5afb8c1e8`, ainda ancestral. O commit de 07/12 substituiu o README inicial pela especificação de rebuild e adicionou documentação funcional, modelo de dados, changelog e duas landings. No baseline, a main tinha oito arquivos e nenhuma rota do aplicativo, suíte de testes ou workflow de CI. A API devolveu zero issues, zero workflows e zero execuções de Actions. O aplicativo descrito no README roda fora do repositório.

A API REST enumerou #1–#11 como abertas, sem merge e sem reviews formais. #1, #2, #3, #6, #7, #9 e #10 eram drafts. Os heads #1–#6 coincidem com o inventário de 05/12. A #7 avançou cinco commits desde `824db13235803dd7a46aee4236ebe4f25c863c51`. O avanço inclui atualização em `CLAUDE.md` e `STATE.md` e os três documentos de consolidação. A branch de correção parte da main atual e não incorpora commits das propostas.

## Cadeia de mudanças

O merge-base das #1–#10 é `9e6a59f1fc9d839027069ba14959bbc5afb8c1e8`. A #11 parte de `c9419117b2e03c30ab25bd3bc39c3c0cfac593b8`. Leitura do diff completo de cada conjunto, nomes e história local de commits. Foram 22 entradas de arquivos nas #1–#6 e 13 na #7. Os identificadores curtos abaixo resolvem univocamente no clone.

| PR e head | Arquivos e objetivo | Evidência, risco e decisão |
|---|---|---|
| [#1](https://github.com/denistein2/Agent-Content/pull/1) `e96ca48` | `README.md`, `AUDIT_CLAUDE.md`, `content/2026/11/29/README.md` e as seis `skills/{radar,copywriter,creative,growth,sales,analytics}/SKILL.md`. Core Golden Lion. | README, Meta/Ofertas/Funil e Custódia, propõe regras comerciais. `radar/SKILL.md`, Saída/Gate, exige Top 5 mas não define lacunas. `analytics/SKILL.md` tem taxa e N/A. README colide com o rebuild em main. Reutilizei os contratos de evidência e N/A. Oferta, ativação e merge dependem de decisão. Runtime da skill `NOT_RUN`. |
| [#2](https://github.com/denistein2/Agent-Content/pull/2) `e845c88` | `cases/2026-11-30/whatsapp.md`, `skills/engenharia-reversa-resultados/SKILL.md`. Método de experimento e engenharia reversa de receita. | Caso, Evidência/Experimento, carece de URL, baseline e denominador. Skill, modos A–C, reforça controle e separação de hipótese. Janela 24/72h é do caso. Reutilizei o princípio dos pares comparáveis, sem reproduzir a captura nem adotar meta/cadência. Runtime `NOT_RUN`. |
| [#3](https://github.com/denistein2/Agent-Content/pull/3) `f008bc8` | `skills/whatsapp-vendas/{HANDOFF.md,KB-whatsapp-vendas.md,SKILL.md,tests/acceptance.md}`. Rascunhos de recuperação comercial. | KB, Proveniência, deixa licença e fonte primária pendentes. SKILL, G0–G4, exige oferta real, evidência, consentimento e revisão. Compatibilidade com #1/#2 é proposta. Adiar integração e disparos. WV-01–13 são documentais e `NOT_RUN`. |
| [#4](https://github.com/denistein2/Agent-Content/pull/4) `f02138f` | `skills/business-radar/{HANDOFF.md,SKILL.md,tests/acceptance.md}`. Qualificação B2B. | SKILL, Fluxo/Gates, depende de fonte institucional e CRM privado, separa interesse de venda. HANDOFF descreve piloto manual e sintético. Caso de fonte indisponível tem cobertura análoga no CLI editorial. Operação B2B e aceite da skill `NOT_RUN`. Adiar ativação. |
| [#5](https://github.com/denistein2/Agent-Content/pull/5) `d060c6e` | `skills/agent-content-threads/{HANDOFF.md,SKILL.md,tests/acceptance.md}`. Operador Threads 0.2.0. | SKILL, Fontes e autoridade, A.4, B Métricas e C Validade, registra divergências e escopo. HANDOFF D1/D2 exige decisão. Reutilizei precedência, rótulos e chave post/checkpoint. T03–T06, T08, T10, T12–T14 têm cenários equivalentes parciais no CLI. T01–T22 no runtime da skill `NOT_RUN`. |
| [#6](https://github.com/denistein2/Agent-Content/pull/6) `5ee7a44` | `docs/STEIN-CAROUSEL-OSS-001.md`. Avaliação de motores, contrato e PoC candidato. | Candidatos/Licenças/Gate sem revisão das licenças por SHA e sem comparação. Checkpoints 1/24/72h pertencem ao experimento de formato. PoC e dependências de mídia ficam adiadas. Nenhuma licença presumida. |
| [#7](https://github.com/denistein2/Agent-Content/pull/7) `2de95b1` | `AGENTS.md`, `CLAUDE.md`, `STATE.md`, quatro `content/2026/12/{02,03,04,05}/radar.md`, `docs/recovery/2026-12-05/{HANDOFF,INVENTORY,EXPERIMENTS}.md` e `docs/consolidation/2026-12-05/{AUDIT,INTEGRATION,VALIDATION}.md`. | `AGENTS.md` exige fonte, privacidade e custódia. Radares são históricos. AUDIT F01–F10, INTEGRATION D1–D6 e VALIDATION S01–S08 foram confrontados com a main. Reutilizei os contratos pertinentes e mantive as decisões abertas. Revisão Claude ainda pendente. |
| [#8](https://github.com/denistein2/Agent-Content/pull/8) `ef5c92b` | `handoffs/2026-12-05_HANDOFF-DOMINIO-REVOLUCIONAR.md`, `skills/domain-check/SKILL.md`. | A disponibilidade de domínio é datada, e a proposta depende de ferramentas de preço e registro. Fora do recovery editorial. |
| [#9](https://github.com/denistein2/Agent-Content/pull/9) `7f2e24a` | `skills/animated-gif-carousel/{README.md,SKILL.md,scripts/assemble.py,tests/test_assemble.py}`. | Montagem local opcional. Testes de grid, ordem e imagens estáticas passaram em worktree no head da PR. A suíte preserva QA humano de reprodução. Fora do aceite P0 de Markdown/PDF. |
| [#10](https://github.com/denistein2/Agent-Content/pull/10) `2490e85` | `docs/STEIN-AGENT-AFFILIATE-001.md`. | A própria missão de afiliados distingue benchmark não auditado de receita. Tem gate comercial próprio e não substitui o funil editorial. |
| [#11](https://github.com/denistein2/Agent-Content/pull/11) `a96f419` | `docs/handoffs/2026-12-08-AC-HANDOFF-PILOTO-001.md`. | Descreve custódia documental do guia de onboarding. Sem comprovação operacional, edição do runtime ou decisão sobre o EXP-HORA. |

Reprodução do inventário: `gh api --paginate 'repos/denistein2/Agent-Content/pulls?state=all&per_page=100'`, `git merge-base BASE HEAD`, `git log BASE..HEAD` e `git diff --full-index BASE HEAD` para cada PR. Para o avanço do handoff, `git diff --name-status 824db13..2de95b1`. Os comandos de teste e os limites de cobertura estão no [relatório de testes](AC-P0-RECOVERY-001-TEST-REPORT.md).

## Revalidação por P0

| P0 | Estado G0 | Evidência e risco residual | Responsável e próxima prova |
|---|---|---|---|
| 01 · Auditoria e cadeia | OPEN | Histórico auditável, mas revisão independente e fontes históricas privadas indisponíveis. | Auditor independente, revisar SHAs e casos de aceite conforme `CLAUDE.md` da #7. |
| 02 · Governança | BLOCKED | #1/#5/#7 divergem sobre regras com efeito editorial. Sem autoridade, o gate marca bloqueio. | Mantenedor, registrar fontes e as cinco decisões da matriz. |
| 03 · Custódia | OPEN | O rebuild descrevia armazenamento futuro e #7 definia o controle em prosa. A correção oferece versão, erro explícito, exportação e recuperação. | Operador de custódia, repetir a prova em cada entrega diária. Uma prova persistente com conteúdo sintético foi executada no ambiente autorizado. |
| 04 · Radar | OPEN | O #7 tinha quatro radares históricos sem revalidação. A busca ao vivo e a classificação rodaram; cobertura factual e interface de comunidades ainda parciais. | Operador editorial, revisar fontes diretas, corroboração e comunidades. |
| 05 · Lab | BLOCKED | Foi possível ler as abas solicitadas, mas os IDs e as observações da missão não constam da versão encontrada. A calculadora funcional também não foi comprovada. | Mantenedor do Lab, apontar fonte operacional com IDs e coleta observada; atestar ferramenta para GL-20261205. |
| 06 · Qualidade | OPEN | A main tinha contratos narrativos, sem gate executável. O gate manual roda e bloqueia promoções; gate completo do fluxo real segue parcial. | Operador e auditor, executar a edição real com decisões, métrica e revisão humana. |

## Fontes e privacidade

Os dois anexos da missão foram lidos. O PDF de radar de 05/12 e o ZIP histórico não vieram como anexos e não foram localizados pelas buscas direcionadas. A equivalência do radar e os hashes internos do ZIP ficaram sem verificação. As três fontes do projeto Claude citadas pela #5 também não estavam disponíveis nas conexões consultadas. A prova da recuperação sintética, as referências privadas e o relatório integral da execução estão no handoff entregue ao mantenedor, fora do Git público.

## Verificação factual em 08/12

O coletor registrou candidatos nas fontes acessíveis e erros separados. Na edição real de recuperação uma pauta chegou a `VERIFIED_RECENT`, com quatro posições abertas. A alegação é o anúncio público da ampliação da colaboração da OpenAI com a Millennium em 08/12. A edição não promove outras alegações oriundas dos feeds. [Comunicado original](https://openai.com/index/millennium-expands-openai-access/)

| Referência histórica | Evidência consultada e disposição |
|---|---|
| Buffett | O PDF da Berkshire informou o falecimento em 01/12/2026, fora da janela recente. [Berkshire](https://www.berkshirehathaway.com/news/dec0126.pdf) |
| AWS/OpenAI | Os endereços candidatos a comunicado direto retornaram 404. A referência histórica precisa de URL canônica e data recuperadas para reutilização. O feed AWS acessível não confirmou a alegação na janela revisada. |
| Criptografia | O comunicado NSA de 02/12 recomenda transição pós-quântica para sistemas de segurança nacional. NIST descreve o projeto de criptografia pós-quântica. Nenhuma dessas fontes comprova quebra da criptografia atual. [NSA](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/) · [NIST](https://csrc.nist.gov/projects/post-quantum-cryptography) |
| Economia e legislação | O SIDRA respondeu e é fonte para séries; o acesso à página direta de notícias do IBGE encontrou 403. As alegações antigas de PIB, energia ou legislação sem referência original continuam retidas. [SIDRA](https://sidra.ibge.gov.br/tabela/5932) |
| GTA VI | O lançamento é de 19/11 e a nota da loja de 03/12. Ambos ficam fora de 48h. A alegação histórica de quantidade ou remoção de conteúdo em GitHub segue sem evidência direta. [Rockstar — lançamento](https://www.rockstargames.com/newswire/article/39akk424a9oo53/grand-theft-auto-vi-now-available) · [Rockstar — nota da loja](https://www.rockstargames.com/newswire/article/759127o57o8148/) |
| Outros vínculos históricos | A referência Anthropic respondeu com publicação de 30/11. Agents SDK, JPEG XL, WebP e ADB abriram como documentação ou material de referência. [Anthropic](https://www.anthropic.com/research/server-firmware-vulnerability) · [Agents SDK](https://openai.github.io/openai-agents-python/) · [JPEG XL](https://jpeg.org/jpegxl/) · [WebP](https://developers.google.com/speed/webp) · [ADB](https://developer.android.com/tools/adb) |

Interface de comunidade, sinais oficiais de algoritmo e cobertura factual completa permanecem sem prova nesta edição. A abertura de um URL prova acesso à página consultada, e a verificação de uma alegação requer suporte no texto e data do evento.

## Revalidação da base antes do handoff

Durante a missão, a main de destino avançou para `6fc34679e3e569e9dd7be1b48465b0c979d91503`. `670c7acfa9aab067837406551eea94e62730e3e9` acrescentou `analisador.md` e `6fc3467` acrescentou `skills/carrossel-com-imagens/SKILL.md`. Os dois arquivos foram lidos e não se sobrepõem aos caminhos da correção.

- O avaliador descreve os critérios do Space, a confirmação humana e uma restrição de volume planejado atual. A instrução de CTA do avaliador tem escopo de publicação do produto. A rotina histórica de horários deve ser reconciliada com esse limite antes de iniciar um piloto. Os dois sistemas continuam com fronteiras explícitas: o gate da missão verifica evidência editorial e custódia; o avaliador do produto trata da qualidade pré-publicação.
- A skill de imagens registra produção de carrosséis em 05/12. Isso amplia a cadeia documental e exige reconciliar o relato com os PNGs originais quando estiverem disponíveis. A missão não recuperou esses arquivos nem operou o renderizador Muse. A produção em PNG pertence ao escopo de mídia já adiado.
- A comparação usa a base de abertura da branch `c941911` e a base atual da PR `6fc3467`. O diff foi aplicado somente em um worktree local destacado para conferir integração sem criar commit de merge.
