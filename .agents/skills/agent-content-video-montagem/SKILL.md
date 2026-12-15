---
name: agent-content-video-montagem
description: "Remonta vídeos e keynotes a partir de brutos, recupera voz autorizada em um MP4 mudo, resolve falas truncadas e sincroniza efeitos, imagens de apoio e legendas. Use após o diagnóstico e antes da revisão."
metadata:
  version: "1.0.0"
  language: pt-BR
---
# Montagem a partir de várias tomadas

## Construa a história pelo som

- Leia o diagnóstico, o roteiro e as escolhas de marca. Para uma apresentação, identifique a abertura, o problema, a pergunta, a revelação, a demonstração, o efeito para a comunidade e o fechamento. Ajuste a duração ao que sobrou de fala íntegra.
- Ouça todas as variações até o último fonema. Faça a transcrição com tempos. Aproveite o começo comum uma vez e escolha os finais que de fato acrescentam algo. Reserve as imagens inéditas de um arquivo mudo para a frase que elas ilustram.
- Priorize uma frase completa de outra tomada. Depois tente uma pausa que permita unir duas orações completas sem alterar o sentido. Para um fonema ausente, use apenas o mesmo locutor na mesma sessão, com autorização e intenção inequívoca. Compare em velocidade normal e descarte a emenda se soar artificial. Registre o reparo. Nunca fabrique depoimentos ou palavras em nome de alguém.
- Se a conclusão não estiver disponível, corte antes da palavra incompleta. Se o roteiro permitir, resolva em texto editorial claramente separado da fala. Não acrescente a frase como transcrição. Sem voz aproveitável, declare a lacuna e não gere voz sem autorização.

## Crie uma receita por peça

Use duas listas de cortes independentes. Cada intervalo inclui o início e exclui o fim. Registre fonte, quadro de entrada, duração em quadros e destino. Mantenha a cadência escolhida e a proporção original. Use arquivos com início A/V alinhado. Para fontes variáveis ou rotacionadas, conforme a mídia antes de usar a grade. Um exemplo de três segundos a 24 fps usa uma tomada, um plano de apoio mudo e uma fala contínua.

```json
{
  "fps": 24, "width": 1280, "height": 720,
  "video": [
    {"file":"palco.mp4", "in":0, "frames":48},
    {"file":"apoio.mp4", "in":24, "frames":24}
  ],
  "audio": [
    {"file":"palco.mp4", "in":0, "frames":72, "at":0, "fade_ms":15}
  ]
}
```

Grave como `corte.json` perto dos brutos. Na raiz, rode `python3 .agents/skills/agent-content-video-montagem/scripts/montar.py corte.json revisao-v1.mp4`. Requer Python 3.10+, NumPy e FFmpeg com libx264. O script usa o primeiro vídeo e áudio de cada fonte. Permite sobrepor áudio com `at`, `gain_db` e `fade_ms`. A soma passa por normalização em duas etapas. A ferramenta prepara um corte base em SDR. Não infere lábios, consentimento ou intenção. Trabalhe em segmentos para vídeos longos.

## Finalize por ouvido e por quadro

- Para emendas finas, extraia PCM estéreo a 48 kHz. Converta tempo em amostras por arredondamento. Use rampas de meio cosseno de 5–20 ms em consoantes e de 80–250 ms em ambiência. Ajuste após ouvir. Evite duas vozes simultâneas. Preserve respiração e cauda musical. Use somente trilha autorizada. Registre toda adição instrumental.
- Mantenha o rosto em sincronia. Faça a fala entrar antes ou terminar depois da troca de imagem quando um detalhe da interface cobrir a transição. Verifique as bordas do enquadramento durante todo o gesto. Identifique protótipos como conceitos.
- Faça SRT em UTF-8 com a fala final. Incorpore com `ffmpeg -n -i revisao-v1.mp4 -i legendas.srt -map 0:v -map 0:a -map 1:s -c copy -c:s mov_text -metadata:s:s:0 language=por -disposition:s:0 0 -movflags +faststart final-v2.mp4`. Se houver letreiros, confira colisões com legendas ligadas. Extraia capa com rosto e texto legível.
- Guarde a receita, intervenções em amostras, fontes tipográficas com licença, script e hashes no pacote privado da peça. Reexecute a partir dos brutos. Passe o MP4 final para **agent-content-video-revisao**.

## Caso de referência

Na keynote Loophoto, o arquivo de 84 s não tinha faixa de áudio. As entradas de palco se repetiam. O início foi usado uma vez. Uma sílaba da própria pergunta recuperou o conectivo. A emenda do botão Loop levou à explicação de como continuar uma criação sem alterar a original. A conclusão incompleta foi resolvida com “É criar junto.” em texto. O resultado de 58 s recebeu 18 legendas opcionais. Esses tempos e decisões são específicos da peça.
