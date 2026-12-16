---
name: agent-content-video-revisao
description: "Verifica o MP4 exportado antes da entrega. Mede duração, som, picos e cadência, localiza preto e silêncio, prepara quadros de corte e orienta escuta e inspeção de legendas."
metadata:
  version: "1.0.0"
  language: pt-BR
---
# Revisão audiovisual

## Executar a verificação

Rode sobre a exportação final. Informe cortes reais em segundos, duração prevista e o perfil acordado. Requer Python 3.10+, FFmpeg e ffprobe. O diretório de evidências deve ser novo.

```bash
python3 .agents/skills/agent-content-video-revisao/scripts/verificar.py final.mp4 qa-v2 --duration 58 --size 1280x720 --fps 24 --cuts 3.625 22.0833 25.4167 31.1667 --subs
```

## Revisar as evidências

- **Medição**. O comando verifica decodificação integral, formato, áudio AAC, duração A/V, nível integrado, pico verdadeiro e opcionalmente legenda interna. O perfil padrão espera um MP4 falado. Use `--silent` apenas se o pedido admitir vídeo sem som. Preto, silêncio, loudness fora do alvo e picos suspeitos exigem inspeção. Saída 2 indica falha de perfil. Saída 0 ainda exige revisão editorial.
- **Imagem**. Examine os PNGs anterior, atual e posterior de cada corte. Verifique o plano em movimento, o primeiro quadro, o meio e o último. Confira que não há retornos involuntários, cortes no rosto, máscaras, mãos, botões ou textos. Amplie interfaces e confira nomes e marca. Teste em tela pequena e ative e desative as legendas. Se houver cadência variável, confirme a transição pelo timestamp real.
- **Escuta**. Ouça o arquivo completo. Volte a cada emenda com dois segundos antes e depois. Procure sílabas amputadas, mudanças bruscas de timbre, pausas artificiais, respiração duplicada, distorção e deriva labial. Durações iguais não comprovam sincronismo. Leia o SRT contra a voz e verifique o encerramento sem a legenda.
- **Decisão**. Registre por etapa PASS, FAIL ou NOT_VERIFIED, com tempos e evidências. Corrija o que falhou e repita a revisão sobre o novo arquivo. Uma aprovação automática de conteúdo não faz parte deste processo. Se uma etapa não puder ser executada, declare a limitação. Não dê como final um arquivo com falhas conhecidas que impeçam ouvir ou compreender a mensagem.
- **Entrega privada**. Salve MP4, capa, SRT e pacote de reconstrução com receita, versões e hashes. Mantenha os brutos no espaço privado autorizado. Compare o SHA-256 da cópia com a saída validada. Informe duração, formato, decisões e limites ao responsável. Publicar ou enviar a terceiros é uma operação separada.

Na raiz, rode `python3 tests/video/test_fluxo.py` para verificar as três skills com fontes sintéticas locais.
