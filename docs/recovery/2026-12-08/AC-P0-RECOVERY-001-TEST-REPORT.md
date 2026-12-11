# AC-P0-RECOVERY-001 — relatório de testes

## Ambiente e referência

Linux, Python 3.12.14 e Pillow 13.0.0 na suíte histórica. Pandoc, XeLaTeX, Poppler (`pdftotext` e `pdfinfo`) e Git estavam disponíveis no ambiente. Base `c9419117b2e03c30ab25bd3bc39c3c0cfac593b8`. A revisão da correção pode ser vinculada ao head da PR. A main não tinha workflow, suíte de aplicação ou código do aplicativo Muse. Foram verificadas a interface local e a suíte pertinente disponível na #9.

| Comando | Resultado observado |
|---|---|
| `PYTHONDONTWRITEBYTECODE=1 python -m unittest discover -s skills/editorial-recovery/tests -v` | 18 testes concluídos com `OK` na revisão final. A matriz abaixo descreve os principais cenários. |
| `PYTHONDONTWRITEBYTECODE=1 python -m unittest discover -s <worktree-7f2e24a>/skills/animated-gif-carousel/tests -v` | 4 testes históricos com `OK`, sem instalar motores externos nem integrar a #9. |
| `git diff --check` | Sem inconsistência de whitespace após preparação da correção. |
| `python skills/editorial-recovery/scripts/discover.py --hours 48` | RSS/Atom reais consultados. Os retornos do coletor são candidatos. Falhas de origem e ausência de leitura direta ficam no gate. |
| `editorial.py stage …` e `editorial.py recover … --expected-manifest-sha256 …` | Renderização e leitura de arquivos reais em fixture. Uma execução de custódia usou upload privado, download em segunda operação, comparação do ZIP, recuperação em diretório separado e equivalência do texto integral extraído do PDF. O gate persistente ficou comprovado para o ensaio, com global parcial em modo TEST. |
| `pdftotext`, `pdfinfo`, `sha256sum` e `cmp` | Leitura do PDF, hash do ZIP e comparação binária da prova sintética. Relatório de custódia separado entregue em privado. |

## Cobertura

| Cenário | Disposição verificada |
|---|---|
| Entrega sintética válida, ranking curto, sem revisão | Lista factual com uma pauta, quatro posições abertas, `READY_FOR_HUMAN_REVIEW` e global `PARTIAL`. |
| Link inválido, fonte indisponível, rumor, evento antigo republicado, evento sem data, afirmação sem trecho e fonte única em pauta sensível | Ficam fora do ranking e uma alegação referenciada na copy bloqueia o rascunho. |
| Evergreen e comunidade não verificada | Evergreen com evidência tem uso atemporal; comunidade fica com bloqueio mesmo quando há tag candidata. |
| Revisão humana desatualizada, disputa comercial e efeito externo declarado | Digest invalida aprovação após alteração da evidência; autoridade ausente gera pendência; efeito editorial fora de escopo falha. |
| Lab inacessível, metricamente ausente e denominador zero | Resultado parcial; N/A com escopo diferente, valor ausente ou zero no denominador. Numerador observado zero é válido. |
| Checkpoint inválido, duplicidade, pares abaixo do mínimo e calculadora ausente | Checkpoint inválido ou repetido falha. Comparação de três pares tem leitura descritiva e exige alternância. Experimento 05 com publicação exige calculadora verificada. |
| Corrida, colisão, revisão incompleta, falha de gravação/render e hash divergente | Uma revisão vence a corrida e a segunda execução retorna o recibo existente. Colisão não sobrescreve. Não há revisão parcial após erro de render. A recuperação falha para manifesto ou arquivo adulterado. |
| Privado rumo a destino público | Stage falha antes de gravar. |

S01–S04 foram reproduzidos no cálculo por mil do CLI. S05–S08 foram repetidos em função de referência isolada, com resultados forte, fraca, inconclusivo e inconclusivo. O piloto EXP-HORA não foi iniciado. O classificador de horários não integra o CLI do recovery. Os checklists T01–T22, WV-01–13, Business Radar, PoC de motores e revisão independente ficam `NOT_RUN` em seus runtimes específicos. A coleta ao vivo e a exportação comprovam o percurso local executado. A cobertura de notícias, a autorização canônica e a revisão humana continuam parciais.

A base de destino avançou durante a missão. Foi preparado outro worktree local com checkout destacado em `6fc34679e3e569e9dd7be1b48465b0c979d91503` e `git apply --index` do diff da branch em relação à base de abertura. As mesmas 18 regressões foram reexecutadas nessa composição.
