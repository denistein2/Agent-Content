# HANDOFF — Verificação de domínio "revolucionar" (2026-12-05)

**ID:** AC-HANDOFF-DOMINIO-001
**Origem:** sessão Claude (app mobile, projeto AgentContent)
**Destino:** qualquer agente que precise repetir ou continuar a escolha de domínio/marca
**Status:** pesquisa concluída — **compra NÃO realizada** (aguarda confirmação explícita do Denis)

---

## 1. Pedido original

> "revolucionar.ia — verifica se esse domínio está disponível"

Depois a conversa evoluiu para: escolha entre extensões, diferença de sentido entre *revolucionar* e *revolucionário*, e a inspiração da marca (Exército Revolucionário de One Piece).

## 2. Resultado

| Domínio | Status | 1º registro | Renovação/ano | Obs. |
|---|---|---|---|---|
| revolucionar.ai | 🟢 livre | US$ 160 | US$ 160 | mínimo de 2 anos |
| revolucionar.io | 🟢 livre | US$ 14,99 | **US$ 66,70** | **favorito do Denis** |
| revolucionar.app | 🟢 livre | US$ 9,99 | US$ 15 | — |
| revolucionar.com | 🔴 ocupado | — | — | — |
| revolucionaria.com | 🔴 ocupado | — | — | — |
| revolucionar.com.br | ⚪ não verificado | — | — | só via Registro.br |

Consulta feita em 2026-12-05 por volta das 11:25 (BRT). **Disponibilidade muda: reconsulte antes de comprar.**

Decisão do Denis: "revolucionar.io é perfeito". A compra não foi feita.

## 3. Skills e ferramentas

### Skills instaladas
**Nenhuma.** Nenhuma skill foi instalada nem carregada para essa tarefa.

### Ferramentas usadas (conector Vercel, já conectado à conta)
1. `ToolSearch` → carregou o esquema de duas ferramentas adiadas:
   - `mcp__Vercel__get_bulk_availability`, que consulta até 50 domínios no registro. É só leitura e não reserva nada.
   - `mcp__Vercel__get_bulk_price`, que dá o preço de compra, renovação e transferência.
2. Chamadas reais:

```json
// get_bulk_availability
{"domains": ["revolucionar.ai","revolucionar.com","revolucionar.io","revolucionaria.com","revolucionar.app"]}

// get_bulk_price (só os livres)
{"domains": ["revolucionar.ai","revolucionar.io","revolucionar.app"]}
```

### Não usado
- WebSearch ou WebFetch: nenhuma pesquisa na web.
- Código ou scripts: nenhum código foi executado na análise.
- Registro.br: não há conector nem ferramenta disponível.

## 4. Algoritmo e heurísticas

1. **Validar o TLD.** `.ia` não existe como extensão de domínio. O equivalente para "IA" é `.ai` (o ccTLD de Anguilla, usado pelo mercado de IA). A heurística foi mapear `.ia` para `.ai` e avisar o usuário em vez de devolver só "indisponível".
2. **Ampliar as candidatas** numa única chamada em lote (o lote aceita até 50):
   - o TLD que o usuário quis dizer (`.ai`);
   - o padrão de mercado (`.com`);
   - TLDs de tech/startup (`.io`, `.app`);
   - uma variação do nome (`revolucionaria.com`).
3. **Consultar preço só dos livres**, para não gastar chamadas com os ocupados.
4. **Olhar a renovação, não só o primeiro ano.** O `.io` parece barato (US$ 14,99), mas renova a US$ 66,70. A heurística é comparar o custo em 3 anos:
   - `.io` = 14,99 + 2 × 66,70 ≈ **US$ 148**
   - `.app` = 9,99 + 2 × 15 ≈ **US$ 40**
   - `.ai` = 160 (2 anos) + 80 (metade do bloco seguinte) ≈ **US$ 240**
5. **Apresentar a decisão** como opções com bolinhas coloridas e a % do que o agente faria em cada uma (preferência registrada do Denis):
   - 🟢 comprar o .io agora (65%)
   - 🟡 .io + .app para proteger a marca (25%)
   - 🔴 esperar (10%)
6. **Trava de segurança:** compra de domínio gasta dinheiro e não tem reembolso, então **nunca comprar sem confirmação explícita**.

## 5. Contexto de marca (para agentes de conteúdo)

- **Revolucionar** (verbo) é o ato de virar o jogo, uma mudança de base. Funciona como missão e chamada para ação. **Revolucionário** (adjetivo ou substantivo) tem um peso histórico e político mais forte.
- A palavra vem do latim *revolvere*, "girar, dar a volta", o mesmo sentido do movimento de revolução da Terra.
- **Inspiração:** o Exército Revolucionário de One Piece, que luta para libertar povos oprimidos, não por poder. Narrativa sugerida: tecnologia que liberta o pequeno empreendedor (da burocracia fiscal, do ERP caro, do caixa confuso).
- ⚠️ **Propriedade intelectual:** usar a inspiração no tom e na narrativa é ok. **Não** usar nomes de personagens, símbolos, logos ou termos da obra (Shueisha/Toei) na identidade visual nem no nome.

## 6. Dificuldades e gargalos

| Problema | Impacto | Contorno |
|---|---|---|
| `.ia` não existe | o pedido literal não tinha resposta | mapeado para `.ai`, com explicação ao usuário |
| `.com.br` fora do alcance | domínio importante para o mercado BR ficou sem verificar | usuário orientado a checar em registro.br |
| As ferramentas Vercel são adiadas | um passo extra de `ToolSearch` antes de usar | carregar as duas num único `select:` |
| `.ai` com mínimo de 2 anos | o preço parece o dobro | explicado na tabela |
| Renovação do `.io` 4,5× maior | risco de surpresa no 2º ano | comparação de custo em 3 anos |

## 7. Skill que faltou

Não existe skill de **verificação de domínio**. A proposta está em [`skills/domain-check/SKILL.md`](../skills/domain-check/SKILL.md) e cobre: validação de TLD, lote de candidatas, preço com renovação, custo em 3 anos, lembrete do `.com.br` e a trava de compra.

Uma melhoria futura seria um conector ou script para o Registro.br (consulta WHOIS/RDAP de `.br`), que hoje é o principal ponto cego.

## 8. Próximos passos

- [ ] Denis confirma a compra (`.io` sozinho ou `.io` + `.app`).
- [ ] Reconsultar a disponibilidade logo antes da compra.
- [ ] Checar `revolucionar.com.br` no Registro.br.
- [ ] Se aprovada, comprar pela Vercel (`mcp__Vercel__buy_domain`), só com o "sim" explícito do Denis.
