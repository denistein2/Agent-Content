# Animated GIF Carousel

Workflow editorial reutilizável. Veja [SKILL.md](SKILL.md).

## Montagem local
Requisitos: Python 3, Pillow e FFmpeg (com libx264 disponível).
```sh
python -m pip install Pillow
python skills/animated-gif-carousel/scripts/assemble.py sheet.png output/01 --rows 3 --cols 3 --ms 400
python -m unittest discover -s skills/animated-gif-carousel/tests -v
```
A entrada deve conter células idênticas em dimensão, sem linhas divisórias nem margens externas. O script conserva a resolução de cada célula; não gera HD artificial. Para GIF sem MP4 use --gif-only. A montagem não substitui geração de imagens, design, ou revisão visual.

## Manifesto de produção
Para cada card registrar: id, copy, fonte, referência visual, objetos animados, elementos fixos, duração, dimensões, arquivos, QA visual e status humano.

## Critérios de aceitação
- Divisão de grid exata, ordem row-major e rejeição de sequência estática.
- Cada GIF abre com múltiplos frames e loop infinito.
- Cada MP4 é reproduzido, com proporção correta e texto estável.
- Todos os cards previstos existem; checagem visual e aprovação humana são independentes do teste unitário.
- ZIP inclui mídias e documentação, sem dados privados.
- Nenhuma publicação automática.
