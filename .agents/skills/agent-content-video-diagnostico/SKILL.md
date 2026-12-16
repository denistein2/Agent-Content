---
name: agent-content-video-diagnostico
description: "Investiga vídeos sem som, cenas duplicadas, ordem errada e finais truncados. Use antes de consertar um MP4, recuperar as fontes de uma sessão ou comparar extensões da mesma tomada."
metadata:
  version: "1.0.0"
  language: pt-BR
---
# Diagnóstico de montagem

## Preparar as fontes

1. Recupere o objetivo, o canal, o roteiro aprovado e a identidade do produto. Separe o anexo com problema, a montagem anterior e os brutos autorizados. Mantenha-os somente para leitura. Na falta de fontes, indique o que ainda é recuperável.
2. Use Python 3.10+, FFmpeg, ffprobe, NumPy e SciPy. Na raiz do repositório, substitua os caminhos pelos arquivos de trabalho. O relatório usa índices de entrada, na ordem do comando. O arquivo de saída deve ser novo.

```bash
python3 .agents/skills/agent-content-video-diagnostico/scripts/mapear.py anexo.mp4 tomada-a.mp4 tomada-b.mp4 > mapa.json
```

## Interpretar o diagnóstico

3. Confira duração, dimensões, cadência, áudio e hashes. Diferencie ausência de faixa, faixa silenciosa, som baixo e voz cortada. Para testar silêncio use `ffmpeg -hide_banner -i anexo.mp4 -vn -af volumedetect -f null -`. Escute também os originais. Não atribua a falha a um gerador sem evidência.
4. Leia os intervalos visuais [início, fim) em segundos. O script reamostra em uma grade comum, compara luminosidade em 32 × 18 e procura sequências com deslocamento temporal constante. Um prefixo comum pode dar lugar a finais distintos. Repetições do mesmo intervalo de origem em pontos separados indicam possíveis duplicatas. Cenas estáticas, telas pretas, marcas, recortes e mudanças de velocidade podem enganar a análise. Para fontes de baixa cadência, ajuste `--fps`. A comparação é entre arquivos distintos. Sem um segundo arquivo, use o inventário e revise a linha do tempo manualmente.
5. Inspecione começo, meio e fim dos pares e ouça dois segundos de cada lado das emendas. Confira cadência variável, rotação, atraso inicial e cor antes de cortar. Confirme no original o quadro exato de divergência. Nunca descarte um áudio por igualdade visual.
6. Registre para cada trecho a origem, entrada e saída, fala completa, destino, função narrativa e grau de certeza. Marque lacuna sem inventar a frase. Encaminhe a lista e as fontes para **agent-content-video-montagem**. Não publique mídia ou mapas com nomes privados.
