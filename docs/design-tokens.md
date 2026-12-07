# Design tokens — Agent Content

> Identidade visual: azul / preto / branco, nos temas claro e escuro.
> O cliente vê a marca dele (white-label); estes são os padrões da Stein.

## Cores

| Token | Claro | Escuro |
|---|---|---|
| Fundo (`bg`) | `#F5F7FA` | `#0B0D12` |
| Cartões (`cards`) | `#FFFFFF` | `#151922` |
| Bordas | `#E3E8EF` | `#262B36` |
| Texto | `#0B0D12` | `#F5F7FA` |
| Texto secundário | `#5B6474` | `#9AA4B5` |
| Azul de ação | `#1F5EFF` | `#1F5EFF` (texto azul `#7FA3FF`) |
| Azul pressionado | `#1A4FD6` | `#1A4FD6` |
| Azul suave (fundo) | `#EEF3FF` | — |
| Sucesso | `#1A7F37` | `#3FB950` |

Regra: nunca usar fundo claro com texto escuro fixo no código — todo neutro
vem das variáveis de tema, para não quebrar no modo escuro.

## Tom de voz

- Fala com **"tu"**, direto, sem clichês de coach.
- Frases curtas. Números reais quando houver; sem número inventado.
- Rótulos curtos nas abas e botões (ex.: "Publicar no Threads",
  "Corrigir automaticamente", "Precisa cutucar").
- Métrica vazia mostra **"—"**, nunca zero.
- Textos que dependem de experiência real levam **✋** e só viram Pronto com
  "Confirmado por mim".

## Layout

- Mobile-first; painel real, não calendário em texto.
- Menu por grupos (☰ + breadcrumb "Grupo › Aba"), não faixa longa de abas.
- Botão "+ Novo post" sempre visível, com folga no fim da rolagem.
- Excluir pede confirmação e oferece Desfazer.
- Termômetro do avaliador: Ruim / Bom / Excelente (sem números 0–100).
- Estados de publicação e de diagnóstico sempre visíveis ("Analisando…",
  "Aguardando SSD", "E-mail de aviso pendente").
