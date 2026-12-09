# Relatório — Geração do Reel Naruto / Jiraiya (live-action por IA)

- **Data:** 2026-12-09 (trabalho entre 04:32 e 09:30, America/Sao_Paulo)
- **Autor:** Muse (agente do Denis Stein / Stein Technology)
- **Projeto:** Agent Content — experimento de entretenimento off-nicho
- **Entrega final:** Reel vertical de 38 s, 4 cenas, live-action gerado por IA
- **Publicado:** Instagram @denisstein.ia — https://www.instagram.com/reel/DguYnV1uHhw/ (2026-12-09)
- **Status:** documento vivo — as heurísticas aqui devem ser versionadas por data, nunca apagadas, só depreciadas.

## 1. Resumo

Um meme de Naruto (Kakashi avisando para não olhar o Itachi nos olhos; Jiraiya perguntando o preço da lente no meio da luta) virou um Reel live-action de 4 cenas, todo gerado por IA:

1. Itachi e Kisame chegando na Aldeia da Folha.
2. Kakashi avisando Asuma e Kurenai para não olharem o Itachi nos olhos.
3. Itachi com o Sharingan e corvos saindo.
4. Jiraiya com o Itachi: "E essa lente aí, comprou na Shopee?"

Foram **6 versões montadas (v1–v6)** e **16 clipes gerados** até chegar na versão final. Cada versão corrigiu um defeito apontado pelo Denis — e quase sempre introduziu outro, o que virou a heurística H11. O Reel foi publicado no perfil pessoal (@denisstein.ia, 1.818 seguidores) por decisão do Denis após análise dos dois Instagrams, com a marca d'água @deniss.tech na cena final e legenda apontando para o perfil de negócio. O texto para o Threads foi preparado junto.

## 2. Ferramenta usada

| Item | O que foi usado |
|---|---|
| Gerador de vídeo | `media.generate_video` — pipeline de geração de vídeo do Muse (subagente especializado em vídeo). Entrada: lista ordenada de `{text}` e `{image}`. Saída: clipe de ~8–10 s, 720×1280, h264 + aac, 24 fps. |
| Limite | No máximo **6 vídeos por mensagem** do usuário. |
| Montagem | `ffmpeg` concat (`-c copy`, sem re-encode): junta os clipes na ordem das cenas. |
| Verificação de imagem | `ffmpeg -ss <segundo> -i <clipe> -frames:v 1 <quadro>.jpg` + leitura visual dos quadros. |
| Verificação de áudio | faster-whisper (modelo `tiny`, CPU, `int8`) — ver seção 5. |
| Não usado | Flow (o Denis testaria lá por conta própria); video-to-video (não suportado pela ferramenta); referência de vídeo (não suportada — só imagem estática). |

**Atenção:** o modelo subjacente exato do gerador de vídeo **não é exposto** pela ferramenta. Não afirmar que é Veo, Runway, Sora ou qualquer outro — o que se sabe é só "pipeline de vídeo do Muse". Se um dia a ferramenta passar a informar o modelo, registrar aqui.

## 3. Processo — as 6 versões

| Versão | Duração | Composição | O que o Denis apontou → próxima ação |
|---|---|---|---|
| v1 | 16 s | Cena 1 anime (meme como referência visual) + cena 2 Jiraiya live-action | Cena 1 saiu live-action também. O meme como referência visual puxou o estilo → H1, H2. |
| v2 | 18 s | Cena 1 refeita **só com texto**, anime; Kakashi fala | Denis quis tudo live-action; e a boca do Kakashi falava **por cima da máscara** → H5. |
| v3 | 18 s | Cena 1 live-action, Kakashi de máscara | Denis pediu 4 cenas, arrumar a roupa da Kurenai, e o Kakashi sem falar com a boca (só gesticular com o queixo) → H9, H5. |
| v4 | 38 s | 4 cenas: Itachi/Kisame chegando; Kakashi avisa (narração em off); Itachi Sharingan + corvos; Jiraiya | Kisame errado; estilo diferente da cena 4; Asuma e Kakashi falando ao mesmo tempo; cena 3 com 2 cortes → H4, H6, H7. |
| v5 | 38 s | Cenas 1–3 refeitas com um quadro da cena 4 como referência de estilo; Kakashi volta a falar; cena 3 em plano único | Cena 1 com cara de boneco de borracha; Asuma falando com o Kakashi (áudio); Kurenai duplicada num quadro da cena 2 v3 → H8, H10. |
| **v6 (final)** | **38 s** | Cena 1 mais humana; cena 2 v4 (menor defeito de boca); cena 3 plano único; cena 4 Jiraiya | Publicada. Resíduo conhecido: um risquinho de boca na máscara no instante da fala (ver §5). |

O arquivo publicado no Instagram (37,5 s) é uma edição do Denis a partir da v6, com textos na tela ("E se Naruto ganhasse um live-action? FAN CONCEPT • IA" e "Tu assistiria a esse live-action? @deniss.tech").

## 4. Heurísticas aprendidas

Regras numeradas, com a evidência de onde cada uma nasceu. Toda heurística nova entra aqui com data e evidência; nada aqui é "achismo" — é o que aconteceu de fato.

- **H1 — Referência visual domina o estilo.** Uma imagem passada como referência pode sobrescrever o estilo pedido em texto. Evidência: a cena 1 saiu live-action (quando deveria ser anime) porque o meme — cujo painel de baixo é live-action — foi passado como referência visual.
- **H2 — Meme é roteiro, não referência visual.** Usar o meme só para o texto/roteiro. Nunca passar a imagem do meme como referência quando o estilo importa.
- **H3 — Arte anime como referência empurra para anime.** Para live-action, descrever o figurino em texto a partir da imagem de referência, sem passar a imagem. Evidência: as imagens dos personagens (Itachi, Kurenai, Asuma, Kisame) foram usadas como descrição de figurino em texto, não como referência visual — para não repetir o erro da H1.
- **H4 — Consistência entre cenas: referenciar a cena-âncora.** Extrair um quadro da cena que define o estilo (aqui, a cena 4, do Jiraiya) e passá-lo como imagem de referência nas demais cenas. Evidência: as cenas 1–3 da v5 foram geradas com um quadro da cena 4 como referência e passaram a casar no mesmo layout.
- **H5 — Boca com máscara: o modelo desenha boca quando o personagem fala.** Mesmo pedindo "máscara sólida, sem abertura, sem boca visível", o modelo insiste em desenhar uma boca no instante da fala (lip-sync através da máscara). Mitigações, em ordem de eficácia observada: (a) o personagem não falar com a boca — só gesticular com o queixo — e a fala sair em narração em off; (b) descrever a máscara como "tecido preto opaco e liso, região da boca imóvel"; (c) aceitar um resíduo mínimo e escolher a versão com o menor defeito. Evidência: 5 tentativas de cena 2 (v4, v5, v3, v4, v5); nenhuma zerou o defeito.
- **H6 — Um só falante por cena.** Declarar explicitamente quem fala e que os demais ficam "de boca fechada e em silêncio o tempo todo". Evidência: na v4, Asuma e Kakashi falaram ao mesmo tempo; na v6, só a voz do Kakashi (confirmado por transcrição, §5).
- **H7 — Plano único tem que ser pedido.** "Um único plano contínuo sem cortes, sem trocar de cena e sem trocar de ângulo". Evidência: a cena 3 da v4 tinha 2 cortes (close do olho → corvos no escuro); a v6 manteve o mesmo enquadramento do início ao fim.
- **H8 — Humanos realistas: dizer o que NÃO é.** "Atores humanos reais de verdade, pele humana real com textura, nada de boneco de borracha, nada de CGI plástico". Evidência: a cena 1 da v5 parecia "boneco de borracha" (palavras do Denis); a v6, com o pedido explícito, ficou humana.
- **H9 — Figurino e aparência por extenso.** Escrever cores e detalhes no prompt: Kurenai = cabelo preto longo e liso, vestido branco com tiras pretas na diagonal, mangas vermelhas; Asuma = cabelo preto curto e espetado, barba, cigarro, colete verde; Kisame = pele azul-acinzentada, guelras no rosto, cabelo azul escuro espetado, espada Samehada enrolada em bandagem nas costas. Evidência: sem isso, a Kurenai saiu de cabelo vermelho e o Asuma de cabelo comprido amarrado.
- **H10 — Contar as pessoas.** Declarar o número exato ("apenas três pessoas na cena, sem duplicar ninguém"). Evidência: a cena 2 v3 duplicou a Kurenai (duas mulheres idênticas num quadro).
- **H11 — Regenerar é loteria.** Cada correção pode introduzir outro defeito. Verificar cada versão e ficar com a **melhor**, não com a última. Evidência: a cena 2 final é a v4, não a v5 — a v5 tinha a boca mais visível que a v4.
- **H12 — Verificar antes de entregar.** Regra do Denis (2026-12-09, registrada no MEMORY.md): nenhum vídeo vai para o Denis sem verificação prévia — quadros extraídos e lidos + áudio transcrito. Ver §5.

## 5. Verificação (método)

### 5.1 Imagem — quadros extraídos

```sh
ffmpeg -y -v error -ss 3 -i <clipe>.mp4 -frames:v 1 <ver>-3s.jpg
ffmpeg -y -v error -ss 7 -i <clipe>.mp4 -frames:v 1 <ver>-7s.jpg
```

Cada quadro foi lido visualmente antes da entrega. O que foi checado por cena na v6: cena 1 — Kisame correto (pele azul, guelras, Samehada nas costas) e rostos humanos; cena 2 — máscara sólida no fim, uma Kurenai só, cabelo do Asuma curto e espetado, os três de olhos fechados; cena 3 — mesmo enquadramento em 3 s e 7 s, corvos no mesmo plano, sem corte.

### 5.2 Áudio — transcrição com Whisper local

O Denis pediu para verificar o bug "Asuma falando com o Kakashi" na cena 2. Não havia transcritor instalado, então foi montado um:

- Ambiente: `~/workspace/.venv-whisper` (venv Python 3.12), `faster-whisper 1.2.1`, modelo `tiny`, CPU, `int8`.
- Armadilha encontrada: `pip` instalou `av 19.0.2`, que quebrou o `decode_audio` do faster-whisper (`TypeError: open() got an unexpected keyword argument 'metadata_errors'`). Correção: fixar `av==12.3.0`.
- Comando:

```sh
~/workspace/.venv-whisper/bin/python -c "
from faster_whisper import WhisperModel
m = WhisperModel('tiny', device='cpu', compute_type='int8')
segs, info = m.transcribe('<clipe>.mp4', language='pt')
for s in segs: print(f'[{s.start:.1f}-{s.end:.1f}] {s.text}')
"
```

- Resultados (cena 2):
  - v5: `[0.0-7.0] Fecha em os olhos, não encarem o charingão, não olhem o itacho nos olhos.`
  - v4: `[0.0-7.0] Feche os olhos, não encarem o charingano, não olhem o itato e nos olhos.`
  - Conclusão: **só a fala do Kakashi** nas duas versões — nenhum diálogo do Asuma. O bug de áudio estava resolvido nas duas; a v4 foi escolhida pelo menor defeito visual (H11).
- Limites da verificação: o modelo `tiny` ouve mal ("Sharingan" vira "charingão"/"charingano"); a transcrição não atribui falante — se duas vozes falassem a mesma frase, ela não distinguiria. Para checar falantes distintos, usar modelo maior (`small`) ou diarização no futuro.

### 5.3 Resíduo conhecido (não resolvido)

No instante exato da fala do Kakashi ainda aparece um risquinho de boca na máscara (H5). Foi comunicado ao Denis na entrega da v6, com a alternativa de o Kakashi falar de costas ou só gesticular com o queixo.

## 6. Custos

### 6.1 Gerações de vídeo

16 clipes gerados (todos 720×1280, h264 + aac, 24 fps):

| # | Arquivo | Duração | Tamanho |
|---|---|---|---|
| 1 | media-generation-jiraiya-shopee-clip2-0-72709bc6….mp4 (cena 4 — Jiraiya) | 8 s | 3,8 MB |
| 2 | media-generation-naruto-cena1-aviso-0-524c5eae….mp4 (cena 1 v1) | 8 s | 3,4 MB |
| 3 | media-generation-naruto-cena1-anime-0-814c48de….mp4 (cena 1 v2, anime) | 10 s | 2,6 MB |
| 4 | media-generation-naruto-cena1-liveaction-0-b0a5cd36….mp4 (cena 1 v3) | 10 s | 3,4 MB |
| 5 | media-generation-naruto-cena1-itachi-kisame-0-97d64130….mp4 (v4 cena 1) | 10 s | 5,9 MB |
| 6 | media-generation-naruto-cena2-kakashi-aviso-0-2cd26853….mp4 (v4 cena 2) | 10 s | 2,8 MB |
| 7 | media-generation-naruto-cena3-itachi-corvos-0-12a23832….mp4 (v4 cena 3) | 10 s | 3,9 MB |
| 8 | media-generation-naruto-cena1-kisame-fix-0-7757c4d1….mp4 (v5 cena 1) | 10 s | 8,4 MB |
| 9 | media-generation-naruto-cena2-kakashi-solo-0-9a481a5c….mp4 (v5 cena 2) | 10 s | 4,4 MB |
| 10 | media-generation-naruto-cena3-corvos-v2-0-59128584….mp4 (v5 cena 3) | 10 s | 5,6 MB |
| 11 | media-generation-naruto-cena1-humanos-0-9e0cb31b….mp4 (v6 cena 1) | 10 s | 8,4 MB |
| 12 | media-generation-naruto-cena2-so-kakashi-0-b88870c3….mp4 (v6 cena 2) | 10 s | 4,1 MB |
| 13 | media-generation-naruto-cena3-plano-unico-0-e73a2b8f….mp4 (v6 cena 3) | 10 s | 4,4 MB |
| 14 | media-generation-naruto-cena2-v3-0-349b6ba9….mp4 (cena 2 v3) | 10 s | 3,7 MB |
| 15 | media-generation-naruto-cena2-v4-0-0ee76157….mp4 (cena 2 v4 — **usada**) | 10 s | 3,5 MB |
| 16 | media-generation-naruto-cena2-v5-0-6a036347….mp4 (cena 2 v5) | 10 s | 2,9 MB |

**Totais:** 16 clipes, **156 s** de vídeo gerado, **~71,2 MB** em disco. 6 Reels montados (v1 16 s / 7,1 MB; v2 18 s / 6,4 MB; v3 18 s / 7,1 MB; v4 38 s / 16,3 MB; v5 38 s / 22,1 MB; v6 38 s / 20,0 MB). 5 das 16 gerações foram só da cena 2 — o gargalo do Reel foi a boca do Kakashi (H5).

### 6.2 Tokens — o que é mensurável e o que não é

**A ferramenta de vídeo não devolve consumo de tokens por chamada.** Não existe número exato de tokens por clipe — qualquer número que alguém citar para este trabalho seria inventado. O que é fato, verificado:

- Limite semanal gratuito do Muse: **88% usado em 07/12 (15:32)** → **100% usado em 09/12 (~09:30)**. Reset: **11/12 às 08:53** (America/Sao_Paulo).
- Tokens adicionais: **1% usado, 9,9B restantes** (em 07/12: 8B restantes, 0% usado — leituras arredondadas, não reconciliar ao token).
- O trabalho de vídeo aconteceu junto com todo o resto do dia 09/12 (leads, posts, Space), então não dá para atribuir a virada 88%→100% só aos vídeos.

**Regra a partir daqui:** nenhuma geração futura fica sem registro. A API proposta (§8) cria o ledger: cada geração registra ferramenta, prompt, duração, tamanho, verificação e — quando a ferramenta passar a informar — custo em tokens. Sem ledger, o custo real continua invisível.

## 7. Arquivos

- Clipes e Reels: `~/workspace/imagine_media/` (16 clipes `media-generation-*` + 6 `reel-jiraiya-sharingan-*.mp4`; final usado: `reel-jiraiya-sharingan-v6-38s.mp4`).
- Vídeo publicado (edição do Denis, 37,5 s): `~/workspace/user/media_library/video/d3/d3bae74c3c96d4b48c94d604fcc91022afd0dcff3eb5776843b61d79676d3921.mp4`.
- Capa do Reels (Jiraiya × Itachi): `~/workspace/instagram/covers/naruto-cover-jiraiya.jpg` (a alternativa, close do Sharingan: `naruto-cover-sharingan.jpg`).
- Referência de estilo (quadro da cena 4): `/tmp/ref-cena4.jpg` — **temporário**; copiar para o repositório se for reutilizada.
- Referências originais: meme `~/workspace/user/files/1000364138_0_nw81.jpg`; imagens dos personagens `~/workspace/user/files/1000364675_0_481a.webp` (Itachi), `1000364674_1_j6wh.webp` (Kurenai), `1000364673_2_crdm.jpg` (Asuma), `1000364676_3_f557.jpg` (Kisame).
- Transcritor local: `~/workspace/.venv-whisper/` (faster-whisper 1.2.1, `av==12.3.0`, modelo `tiny`).
- Este relatório: `~/workspace/your_files/relatorio-geracao-video-naruto.md` — cópia no repositório: `docs/relatorio-geracao-video-naruto.md`.

## 8. API proposta — central de conhecimento dos agentes

**Problema:** hoje cada agente (Muse, ChatGPT, Claude) carrega sua própria cópia das regras — prompt-mestre, analisador, prompts de delegação. Quando uma heurística muda, as cópias divergem. O vídeo mostrou isso: o conhecimento estava só na conversa.

**Solução:** uma API pequena cuja fonte de verdade são os arquivos `.md` do repositório `denistein2/Agent-Content`. Os agentes consultam a API em vez de carregar cópias; cada geração nova é registrada nela.

### 8.1 Endpoints (v1)

| Método | Rota | Para quê |
|---|---|---|
| GET | `/v1/heuristics` | Lista heurísticas (filtros: `?tema=video|conteudo|leads`, `?status=ativa|depreciada`). |
| GET | `/v1/heuristics/{id}` | Uma heurística (ex.: `H5`), com regra, evidência e data. |
| GET | `/v1/processes/video-generation` | O processo completo de geração de vídeo (este relatório, em JSON). |
| POST | `/v1/generations` | Registrar uma geração: ferramenta, prompt, duração, tamanho, verificação, custo (quando houver). |
| GET | `/v1/generations` | Ledger de gerações (filtros por data, ferramenta, projeto). |
| GET | `/v1/costs/summary` | Resumo de custos do período (gerações, segundos, MB; tokens quando mensurável). |

### 8.2 Formato

JSON. Cada heurística tem: `id` (H1…), `titulo`, `regra`, `evidencia`, `data`, `status` (`ativa`/`depreciada`), `tema`. Cada geração registrada tem: `id`, `data`, `ferramenta`, `projeto`, `prompt`, `duracao_s`, `tamanho_mb`, `verificacao` (quadros/áudio/aprovado?), `custo_tokens` (nulo quando a ferramenta não informa — **nunca inventar**).

### 8.3 Arquivos

- Especificação OpenAPI: `docs/api-agent-content.yaml` (neste repositório).
- Prompt de delegação para implementar: `prompts-delegacao/prompt-api-agent-content.md`.
- Stack sugerida (decisão final é de quem implementar): ler os `.md` do repo como fonte; servir HTTP simples; sem banco pesado no início (arquivo/JSON); evoluir para o banco único da Stein quando o produto externo existir. Autenticação: só agentes da Stein (token simples no início).

### 8.4 Regras da API

1. A API nunca inventa dado: campo sem valor vem nulo, nunca estimado.
2. Heurística nunca é apagada — só depreciada, com motivo e data.
3. Toda geração registrada passa pela verificação (H12) antes de ser marcada como aprovada.
4. Quando o prompt-mestre e o zero-build passarem a consultar a API, as cópias embutidas viram cache, não fonte.

## 9. Próximos passos

1. Denis revisa este relatório (corrigir qualquer fato errado antes de virar fonte oficial).
2. Implementar a API v1 com o prompt delegado (`prompts-delegacao/prompt-api-agent-content.md`) — ChatGPT/Claude nas automações horárias; Muse não faz código.
3. Registrar cada geração futura via `POST /v1/generations` — a primeira registrada é esta (16 clipes, §6).
4. Quando a API estiver no ar, o prompt-mestre do ChatGPT e o zero-build passam a consultar a API em vez de carregar cópias das regras.
5. Próximo experimento de vídeo já nasce com o ledger ligado — para o custo em tokens deixar de ser invisível.
