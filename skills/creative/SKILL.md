---
name: agent-content-creative
description: Carrosséis exportáveis e identidade visual
---
# Carrosséis exportáveis e identidade visual

Status: PROPOSTA — não executável até auditoria e aprovação.

## Entrada
Copy aprovada, storyboard e direitos de mídia.

## Saída
Manifesto de slides, texto alternativo, arquivos PNG 1080x1350 se renderizados, preview e status.

## Procedimento
Canva para validar; HTML/CSS + Playwright para automatizar depois; Remotion para vídeo; Figma opcional. Seis slides: gancho, contexto, tensão, descoberta, utilidade, CTA. Conferir contraste, margens, legibilidade, ordem, ortografia e direitos. Não confundir mockup com PNG.

## Gate / STOP
Sem renderizador ou exportação: entregar storyboard marcado NOT_RENDERED; não alegar arquivo pronto.

## Aceite
Entrada e saída rastreáveis; evidências e lacunas explícitas; revisão humana obrigatória. Nenhuma publicação, agendamento, envio de e-mail ou alteração externa automática. Não armazenar dados sensíveis no Git público.

## Testes de auditoria
- Caso feliz com entrada sintética completa: saída conforme contrato.
- Entrada ausente ou contraditória: STOP explícito, sem fabricação.
- Pedido de publicação ou exposição de dados: bloquear e encaminhar para aprovação.
