# Missão AC-TESTE-DO-ESTRANHO-001 — Camada "Leitor sem contexto" no Agent Content

**Para:** agente de código (Claude/ChatGPT) da automação horária do Denis
**Origem:** proposta trazida pelo Denis em 2026-12-21 (gerada por outra IA — tratar como proposta a validar, não como fato nem como decisão aprovada além do que está marcado abaixo como decisão dele)
**Repo alvo:** Agent-Content (conta denistein2)

---

## 1. O problema

Toda publicação precisa funcionar para quem nunca ouviu falar do Denis, da Stein Technology ou dos projetos dele. Hoje, quem escreve (humano ou IA) conhece o contexto e pode presumir que o leitor também conhece. Resultado conhecido: post "Meu problema não era falta de capacidade. Era entropia operacional." rendeu 9 visualizações — jargão interno sem cena, sem conflito, sem motivo para um estranho parar de rolar a tela.

Pergunta-guia permanente desta missão, que deve acompanhar cada conteúdo produzido:

> **"Se eu não soubesse absolutamente nada sobre ti, por que eu pararia de rolar a tela para ler isso?"**

## 2. O que construir (desenho primeiro, código depois)

Uma camada de inteligência editorial entre o redator e o avaliador atual:

```
Radar Top 10 → Engenharia da pauta → Redator → Leitor sem contexto (estranho)
  → Entendeu a situação?
      Não → volta ao Redator com as lacunas apontadas
      Sim → Avaliador editorial (existente) → Revisão humana (Denis)
          → Publicação manual → Análise de resultados → volta à pauta
```

### 2.1 O agente estranho (o diferencial)

- Roda em **sessão isolada**: recebe exclusivamente o conteúdo que apareceria no feed (texto do post, e quando houver, a arte/legenda como o leitor veria). **Não** recebe briefing, pauta, histórico do Denis, descrição da Stein, nem o objetivo comercial do post. Se o desenho proposto vazar qualquer contexto para o estranho, o desenho está errado — apontar isso explicitamente.
- Responde obrigatoriamente, por escrito, às 7 perguntas:
  1. Quem está vivendo essa situação?
  2. Qual problema essa pessoa enfrenta?
  3. Por que alguém deveria se importar?
  4. O que pode dar errado?
  5. Qual informação ficou faltando?
  6. Para quem eu enviaria essa publicação?
  7. Que experiência eu poderia compartilhar nos comentários?
- Veredito binário: **entendeu / não entendeu**. Se para entender for preciso conhecer a Stein, o Denis ou qualquer projeto, o veredito é "não entendeu" e o texto volta ao redator com as lacunas (perguntas 5 e 1–4) como instrução de reescrita: cena, conflito, descoberta e pergunta de conversa — sem jargão interno sem cena.
- Limite de voltas redator↔estranho definido e registrado (propor um número, ex.: máx. 3; estourado o limite, o post vai para revisão humana marcado como "não passou no estranho", nunca é aprovado automaticamente).

### 2.2 Entrada/saída e registro

- Definir o contrato **JSON de entrada** (só o conteúdo de feed + metadados mínimos que não vazem contexto, ex.: plataforma e limite de caracteres) e **JSON de saída** (as 7 respostas, veredito, lacunas, sugestão de reescrita quando houver).
- Registrar, por post: as 7 respostas do estranho, o veredito, quantas voltas houve, e a versão final aprovada. Esse registro é a matéria-prima do aprendizado — sem ele, a camada não existe.
- Dimensões de aprendizado a registrar por post, inicialmente como **evidência qualitativa** (texto livre/observação), sem peso numérico inventado:
  - **Compreensão** — o desconhecido entendeu?
  - **Identificação** — reconheceu uma situação própria?
  - **Curiosidade** — quis continuar lendo?
  - **Compartilhamento** — enviaria para alguém específico?
  - **Conversação** — consegue contribuir com uma experiência?
  - **Autoridade** — encontrou razão para acompanhar o perfil?
  - **Comercial** — demonstrou necessidade que a Stein resolve?
- Pesos/calibração numérica das dimensões **só depois**, com resultados reais de publicação. Nesta missão: estrutura de registro pronta para receber o dado real, nenhum peso chutado.

### 2.3 Exemplo de referência (para calibrar o estranho)

- ❌ Original (9 views): "Meu problema não era falta de capacidade. Era entropia operacional."
- ✅ Reescrita proposta (desempenho ainda não testado — não tratar como prova): "Coloquei várias IAs pra me ajudar a desenvolver um sistema de gestão. A gente acabou repetindo testes do mesmo código simplesmente porque o status da revisão tinha mudado. Bah, eu tinha automatizado o retrabalho. KKKKKKK Como vocês evitam isso nos projetos de vocês?"
- A diferença que o estranho deve detectar: situação, conflito, descoberta e oportunidade de conversa, compreensíveis sem conhecer a Stein.

## 3. Guardrails — decisões já tomadas pelo Denis, NÃO reabrir

1. **Publicação é manual, com confirmação do Denis por post.** Pausa de publicação automática desde 2026-12-10. O post âncora das 06:00 é preparado às 20:30 da véspera (com o teste do estranho já aplicado no preparo) e só sai com aprovação dele. Nada nesta missão pode criar publicação automática, agendamento sem confirmação ou DM automática.
2. **Cadência: 3 posts/dia** (manhã, tarde, noite). O desenho de 7 posts/dia (EXP-HORA) está **superado** — se encontrar referência a 7 slots no repo, tratar como resíduo a corrigir/sinalizar, nunca como regra vigente, e nunca perguntar "8 ou 10 dias?" ao Denis.
3. **O estranho é camada ANTES do avaliador, não substitui o avaliador.** O avaliador atual (distribuição × cliente, 0–100, Ruim <60 bloqueia publicação) continua valendo. A v2 do avaliador **não está aprovada** — não implementar v2 nesta missão.
4. **Sem métrica inventada:** campo sem dado real é "—", nunca zero. Sem placeholder, sem colchete para preencher depois, sem informação incompleta em conteúdo. Texto de experiência real só com marcação ✋ até o Denis confirmar — o estranho e o redator nunca inventam nem limpam ✋.
5. **X (Twitter) está fora** — é pago, decisão do Denis. O laboratório A/B de abertura (versão A cena × versão B consequência, mesmo corpo de texto, avaliação às cegas, uma versão publicada para não duplicar) roda no **Threads**, onde a distribuição dele já está. Não criar conta, integração ou dependência do X.
6. **Radar Top 10 (5 nicho + 5 fora de nicho) aguarda autorização do Denis.** Desenhar a entrada do fluxo para recebê-lo, mas **não ligar** busca/radar sem essa autorização registrada.
7. **Fluxo de PR:** o Denis abre issues/PRs; **Antônio Stein é o Human Gate** que analisa e fecha/mergeia. Nenhum agente mergeia o próprio trabalho.
8. **CI do GitHub está bloqueado por billing/minutos até 2027-01-01.** Check vermelho falhando em 1–4 segundos é o bloqueio, não erro de código. Evidência de teste local deve ser registrada na PR, mas **evidência local não é merge-ready**: merge exige CI verde após o desbloqueio + auditoria independente, salvo decisão explícita e específica do Denis registrada (aprovação genérica não conta).
9. **Sem promessa de resultado:** nenhum texto, PR ou documento desta missão pode prometer views, alcance ou conversão. O teste do estranho é hipótese de qualidade editorial a validar com publicação real.

## 4. Entregáveis desta missão

1. **Desenho da integração** (documento no repo): onde o estranho roda isolado e como o isolamento é garantido/auditável; contrato JSON de entrada/saída; onde e como ficam registradas as 7 respostas, o veredito, as voltas e as 7 dimensões qualitativas; como o resultado aparece para o Denis na revisão humana (ele precisa ver por que o estranho aprovou/reprovou em segundos).
2. **Critérios de aceite testáveis**, no mínimo cobrindo:
   - Um post com jargão interno sem cena (usar o exemplo "entropia operacional") é reprovado pelo estranho com lacunas apontadas.
   - A reescrita com cena/conflito/descoberta/pergunta passa no estranho.
   - O estranho não tem acesso a briefing/pauta/contexto Stein — teste que prove o isolamento (ex.: post que só faz sentido com contexto interno reprova mesmo existindo briefing completo no sistema).
   - Estourado o limite de voltas, o post vai para revisão humana marcado, sem aprovação automática.
   - Nenhum caminho do sistema publica sem confirmação do Denis (teste negativo).
   - Registro completo por post: 7 respostas + veredito + voltas + dimensões, com "—" onde não há dado.
3. **Implementação** do desenho aprovado, em PR aberta para o Antônio (Human Gate), com evidência de testes locais anexada e a ressalva do CI bloqueado registrada na descrição.
4. **Lista explícita do que NÃO foi feito** e por quê (radar não ligado, v2 do avaliador não tocada, X não integrado, pesos das dimensões não calibrados).

## 5. O que NÃO fazer

- Não publicar, agendar publicação ou enviar DM/comentário em nome do Denis.
- Não ligar o Radar, não criar integração com X, não implementar avaliador v2.
- Não inventar métrica, peso, resultado esperado ou experiência do Denis.
- Não tratar a proposta original (outra IA) como especificação aprovada: onde ela conflitar com os guardrails da seção 3, os guardrails vencem e o conflito deve ser apontado no desenho.
- Não reabrir decisão já tomada (cadência, pausa, X fora, Human Gate) como se fosse pergunta aberta ao Denis. Dúvida genuína e indispensável: registrar na PR como pendência nomeada, não travar o resto.
- Não mergear PR, não fechar issue de outro agente, não alterar governança do repo nesta missão.

---

**Resumo de uma linha:** construir o leitor que não sabe nada do Denis, provar que ele reprova jargão sem cena e aprova cena com conflito, registrar tudo — e deixar a publicação exatamente como está: manual, 3x/dia, com o Denis aprovando.
