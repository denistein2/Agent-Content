---
name: economia-de-tokens-em-video
description: "Economiza e recupera contexto em produções locais de vídeo 2D com HTML/CSS/JS, render quadro a quadro, áudio e QA visual. Use antes de começar, ao abrir previews ou quadros, durante lotes de render e revisão, e ao retomar o trabalho em outra conversa. Reduz o que entra na conversa sem pular verificação; não estorna tokens já gastos."
argument-hint: "[pasta-do-projeto] [etapa: iniciar|render|qa|retomar]"
license: MIT
metadata:
  author: Stein Technology
  version: "1.0.0"
  created: "2026-12-29"
---

# Economia e recuperação de tokens em vídeo 2D

O gasto em vídeo local não vem de gerar o MP4, vem de reler o que já foi
visto. Cada log de ffmpeg, folha de quadros e arquivo grande que entra na
conversa é reenviado em todas as chamadas seguintes. Economizar é manter a
prova em arquivo e trazer à conversa só o resumo e o que falhou. Recuperar é
retomar pelo estado e pelos artefatos, sem reabrir histórico nem refazer
etapas aprovadas. Tokens já gastos não são estornados por esta skill.

## Regras que não se negociam

- **Mesma prova, menos texto na conversa.** Nunca corte QA visual, contagem
  de quadros, SHA-256, ffprobe, medição de áudio ou conferência de texto para
  economizar.
- **Número e caminho vêm de medição ou arquivo.** Não preencha lacuna de
  memória. Se não houver medidor de tokens, registre NÃO VERIFICADO.
- **O que é grande fica em disco:** logs de build, áudio detalhado, listas de
  quadros, transcrições e histórico antigo. A conversa recebe caminho,
  tamanho, resumo e falha.
- **Imagem só entra quando o visual é a pergunta.** Uma folha de contato
  resolve a maior parte; resolução cheia só nos quadros que decidem.
- **Nada de arte de terceiros no repo público.** O projeto local guarda os
  assets; o método guarda só instruções e scripts.

## 1. Começar barato

1. Leia primeiro o pedido, a skill de produção e o estado existente. Não
   releia o histórico inteiro: consulte só o fato que falta.
2. Rode o inventário compacto antes de abrir pastas ou arquivos grandes:

```bash
python -I -X utf8 scripts/inventario.py <pasta-do-projeto> --fps 30 --duracao 20
```

   Ele mostra só: fontes e hash curto, contagem e lacunas dos quadros, MP4 e
   capas com tamanho e SHA-256, e contagem de assets. `brief.json`, se
   existir, fornece fps e duração.

3. Feche `brief.json` uma vez, como descrito na skill de vídeo vertical 2D.
   Toda etapa seguinte lê o mesmo arquivo em vez de repetir tempos e textos
   no prompt.
4. Crie `estado-video.md` com o modelo de `references/modelo-estado.md`.
   Atualize ao fim de cada marco: prévia aprovada, render completo, áudio
   medido, MP4 montado, QA, entrega. Estado é prova, não diário.

## 2. Orçamento por etapa

| Etapa | Faça assim | Evite |
|---|---|---|
| Roteiro e cena | Grave tempos, textos e decisões em `brief.json` | Repetir a estrutura inteira em cada mensagem |
| Arte | Baixe uma vez para `assets/`, anote origem e hash | Abrir todos os PNGs no chat ou baixar de novo |
| Prévia | Folha de contato com miniaturas e rótulo de tempo | Renderizar 600 quadros antes de olhar a prévia |
| Render | Log em `build.log`; terminal só com progresso a cada 60 quadros | Despejar uma linha por quadro ou erro completo |
| Correção | `rerender.mjs --de A --ate B` e remontar com todos os quadros | Apagar `frames/` e refazer cenas que passaram |
| QA | 30-40 quadros do MP4 final em 2 folhas; alta resolução só no texto crítico | Anexar 35 PNGs 1080x1920 ou reler a mesma folha |
| Áudio | Log `ebur128` em `qa/audio.log`; ler o resumo final | Mostrar o trace inteiro do ffmpeg |
| Entrega | Nomes, tamanhos, ficha curta e hash | Colar relatório inteiro na conversa ou duplicar arquivo |

## 3. Cache por intervalo e por prova

- **Mudou só a cena?** Recapture apenas os quadros daquela cena. Em 20 s a
  30 fps, CTA de 15-20 s são os quadros 450-599. Os outros 450 PNGs são
  reaproveitados sem nova captura.
- **Mudou só o áudio?** Não recapture nenhum PNG. Refaça a trilha, meça de
  novo e remonte o MP4 com os mesmos quadros.
- **Mudou só a capa?** Extraia outro quadro do MP4 ou dos PNGs finais. Não
  rode o render inteiro.
- **Mudou CSS/JS compartilhado?** A prévia diz quais cenas anteriores podem
  ter mudado. Se uma cena anterior depende da regra alterada, recapture
  também o intervalo dela. Cache não vale para quadro cujas entradas mudaram.
- **Mudou o `brief.json`?** Trate textos e tempos como fonte de verdade. Se
  um texto mudou, os quadros daquela cena e o QA são inválidos, mesmo que o
  resto continue igual.
- **Prova fica em arquivo:** `qa/` contém folhas finais, `relatorio-entrega.md`
  contém ficha e hashes, `build.log` guarda o render. Não releia um log que
  já passou; aponte o caminho e o hash do arquivo validado.
- **Capas e QA compartilham cache?** Não. Folha de contato é para revisão
  humana/agente; capa é entregável e precisa da própria conferência.

## 4. Recuperar o trabalho em outra conversa

Use esta ordem, parando quando já houver resposta suficiente:

1. Leia `estado-video.md`: situação, decisões, limites, provas e próximo
   passo. Ele é o resumo que substitui o histórico.
2. Leia `brief.json`: tempos, cenas e textos exatos.
3. Rode `inventario.py`: confirma o que existe, lacunas de quadros e hashes.
4. Abra `relatorio-entrega.md` ou o QA só se o próximo passo tocar naquilo.
5. Abra imagem em resolução cheia só se o visual for a pergunta ou se houver
   suspeita de defeito. Não reabra os quadros já aprovados.

Mensagem curta de retomada, para usar em outra conversa ou sessão:

```text
Retome o vídeo <slug> em <pasta-do-projeto>.
Leia estado-video.md e brief.json, rode o inventário e comece pelo próximo
passo. Não refaça etapas marcadas como provadas e não releia logs, folhas de
contato ou imagens já aprovados. Preserve decisões, limites e créditos do
estado.
```

Se o estado estiver ausente ou incompleto, monte-o primeiro pelo inventário:
hashes das fontes, contagem/lacunas dos quadros, MP4/capas existentes e
próxima etapa dedutível. Não refaça render só para redescobrir o que já está
em disco. Só recupere do histórico o que não puder ser reconstruído pelos
artefatos.

Ao encerrar uma tarefa concluída, atualize `estado-video.md` com resultado,
provas, limites e próximo passo. Abra conversa nova quando a tarefa acabou e
as regras do ambiente permitirem; nunca troque no meio de render, correção
ou aprovação pendente.

## 5. Recortar saída de ferramenta sem perder prova

- Redirecione stdout/stderr de build e render para arquivo e mostre só exit
  code, resumo e primeiras linhas que expliquem falha. Se não ficar claro,
  procure no log (`erro`, `error`, `failed`) em vez de despejar tudo.
- Detecte o primeiro erro no log e leia 20-30 linhas ao redor. Repetição da
  mesma falha pede causa, não mais uma execução igual.
- Em ferramenta de imagem, peça miniatura ou folha de contato; se a
  ferramenta devolver caminho, abra o arquivo pelo caminho, sem colar base64
  na conversa.
- Em Git, comece por `--stat` e hash dos arquivos alterados; abra diff completo
  só das fontes tocadas.
- Não registre saída de comando inteira em `estado-video.md`; registre o
  caminho do log e a conclusão.

## 6. Conferir se a economia valeu

- Compare a mesma etapa antes e depois com o medidor de tokens/uso que o
  ambiente oferecer. Olhe entrada nova, contexto relido e saída; se não
  houver número, registre NÃO VERIFICADO e não estime.
- Sinais de desperdício: log grande repetido no histórico, imagem 1080x1920
  anexada para conferir texto inteiro sem necessidade, render inteiro após
  mudança de uma cena, arquivo de 600 linhas aberto quando só 20 interessam.
- A economia só vale se a prova continuar: mesmo texto conferido, mesmos
  quadros críticos abertos, mesmo ffprobe e mesmo áudio medido. Se perdeu
  prova, a economia falhou.

## Critérios de pronto

- `estado-video.md` e `brief.json` conseguem explicar o projeto sem o chat.
- Inventário mostra lacunas e hashes; a próxima etapa é inequívoca.
- Correção de cena ou áudio não força render completo.
- Logs e imagens grandes estão em arquivo, com só o essencial na conversa.
- Nenhuma verificação obrigatória foi pulada para reduzir texto.
