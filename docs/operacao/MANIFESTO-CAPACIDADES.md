# Manifesto de capacidades — Muse, Codex, Claude Code, Antigravity

Regra central: se uma dependência não está disponível no ambiente de execução,
o passo sai como **MANUAL** (o Denis faz) ou **BLOCKED** (aguarda um insumo).
Nunca se simula execução. Um passo marcado como executado precisa de evidência
(saída de comando, arquivo gerado, resposta de API).

| Capacidade | Muse | Codex | Claude Code | Antigravity |
|---|---|---|---|---|
| Ler e escrever no repo Agent-Content | sim (via conector) | sim (checkout local) | sim | não verificado |
| Abrir PR / comentar via API | não verificado | sim, com token | sim, via `gh api` REST | não verificado |
| Rodar o Quality Gate (`scripts/quality_gate.py`) | não | sim | sim | não verificado |
| Rodar testes e gerar GIF/MP4 (ffmpeg) | não | sim | sim | não verificado |
| Acessar Google Drive | sim (conector) | não | sim (conector) | não verificado |
| Enviar mensagem a cliente / WhatsApp | **nunca** (sem automação não oficial) | nunca | nunca | nunca |
| Publicar em rede social | MANUAL (Denis publica) | nunca | nunca | nunca |

Notas:
- "não verificado" significa que nenhuma execução real foi feita nesta sessão;
  não vale como capacidade confirmada.
- Qualquer passo que dependa de uma linha "não" ou "não verificado" deve ser
  marcado MANUAL ou BLOCKED no plano.
