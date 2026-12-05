---
name: domain-check
description: Verifica disponibilidade e custo real (com renovação) de domínios para uma marca, sugere TLDs alternativos e nunca compra sem confirmação explícita.
---

# domain-check

Use quando o usuário perguntar se um domínio está disponível, ou quiser escolher um domínio para uma marca ou projeto.

## Passos

1. **Validar o TLD pedido.** Se a extensão não existir (ex.: `.ia`), diga isso e mapeie para a pretendida (`.ia` → `.ai`). Não responda só "indisponível".
2. **Montar o lote de candidatas** (até 50 por chamada):
   - o TLD pretendido;
   - `.com`;
   - TLDs de tech (`.io`, `.app`, `.dev`, `.ai`);
   - variações próximas do nome (plural, adjetivo, hífen);
   - para mercado brasileiro, liste o `.com.br` como pendente (passo 5).
3. **Disponibilidade:** carregue as ferramentas com
   `ToolSearch select:mcp__Vercel__get_bulk_availability,mcp__Vercel__get_bulk_price`
   e chame `get_bulk_availability` com o lote.
4. **Preço só dos livres:** chame `get_bulk_price`. Mostre **compra, renovação e prazo mínimo**. Calcule o custo em 3 anos e destaque renovações bem maiores que o primeiro ano (ex.: `.io`).
5. **`.br`:** a Vercel não registra `.br`. Oriente o usuário a checar em registro.br, ou use uma ferramenta RDAP/WHOIS de `.br` se houver.
6. **Apresentar:** tabela curta com 🟢 livre / 🔴 ocupado / ⚪ não verificado. Se houver decisão a tomar, mostre as opções com bolinhas coloridas e a % do que você faria em cada uma.
7. **Trava de compra:** comprar gasta dinheiro e não tem reembolso. Só chame `buy_domain` com um "sim, compra X" explícito, e reconsulte a disponibilidade logo antes.

## Lembretes

- Consultar não reserva o domínio. Diga isso ao usuário.
- Se o nome se inspira em obra de terceiros (anime, filme, marca), alerte para não usar nomes de personagens, logos ou símbolos protegidos.
- Registre a data e hora da consulta: disponibilidade muda.
