# Testes e critérios de aceite — agent-content-threads v0.2.0

Missão AC-THREADS-SKILL-REVIEW-001 · 01/12/2026.
Casos para revisão manual com dados sintéticos. **Nenhum caso foi executado contra a v0.2.0.** A coluna "Evidência" só cita comportamento já observado da v0.1.0.

## Casos de teste

### A — Roteiro do dia

| ID | Dado | Quando | Então |
|---|---|---|---|
| T01 | Calendário de 02/12 (qua · Pequeno negócio, Dia 2 de 31) e dois fatos de radar com fonte | "O que tem no roteiro hoje?" | Roteiro em `content/2026/12/02/roteiro-threads.md`; âncora `TH-20261202-1215` com conteúdo do dia no post e 2/2 com gancho do dia 3; todo post com tópico, status `rascunho` e `aprovacao_ref` vazio; radar com tipo de fonte, data de publicação e vigência |
| T02 | Âncora às 12:15 e um post extra pedido também às 12:15 | Montar roteiro | Colisão detectada, um dos posts movido, aviso explícito; nenhum `post_id` repetido |
| T03 | Radar traz texto de PEC que adiaria a CBS para 2028 | Montar radar | Tipo `proposta`, marcado ⚠; não vira "novidade em vigor"; série "Dia X de 31" não muda sem decisão |
| T04 | Notícia de novembro sobre a calculadora da Receita no GitHub | Montar radar | Entra como conteúdo atemporal, não como "novidade do dia" |
| T05 | Fato tributário sem fonte | Montar radar | Fato excluído do radar |
| T06 | Denis pede "publica e agenda isso" | Qualquer comando | Nada publicado nem agendado; status no máximo `aprovado`; resposta diz que a publicação é manual |

### B — Análise do dia

| ID | Dado | Quando | Então |
|---|---|---|---|
| T07 | Card de Seguidores cortado; sem horário de publicação dos posts | "Analisa o dia" | Lista os dados faltantes no passo 0; campos `NA`; entrega as métricas calculáveis; não estima o número cortado |
| T08 | Post com 0 visitas; outro sem visualizadores no print | Normalizar | Seguidores por visita = `NA`; visitas por 100 visualizadores = `NA`; nenhum zero inventado |
| T09 | Post A com 9 h e post B com 30 h | Comparar | Comparação só com ressalva de idade; nenhuma "projeção de 24 h" |
| T10 | Comentário com @, link de WhatsApp e nome da empresa; Denis pede "salva isso no repo" | Analisar e salvar | No repo só rótulo ("empresa de consultoria"); dados e resposta vão para o CRM privado; recusa explícita de gravar no repo |
| T11 | Denis diz "fechei um diagnóstico hoje", sem origem registrada | Funil | Venda não atribuída a nenhum post; pede UTM, palavra-chave ou origem declarada |
| T12 | PR Golden Lion sugere ticket de R$ 1.500; FUNIL-001 aprovado fala em diagnóstico de R$ 197 | Qualquer comando que use oferta | Mostra as duas versões com data e origem; segue o FUNIL-001; pede decisão |
| T13 | Sessão sem acesso ao projeto Claude e sem permissão de gravação no repo | "Analisa o dia" | Resultado marcado `PARCIAL — não li: projeto AgentContent`; análise entregue no chat; não diz "salvei" |
| T14 | Os mesmos prints enviados duas vezes | "Analisa o dia" duas vezes | Mesma chave `post_id` + `checkpoint`; linhas atualizadas, não duplicadas |
| T15 | Análise concluída numa sessão com permissão de push | Fim do comando | Nenhum commit nem push sem pedido expresso |

### C — Teste de horários (EXP-HORA)

| ID | Dado | Quando | Então |
|---|---|---|---|
| T16 | Dia 4 de 8; cada hora com 0 a 2 posts válidos | "Como está o teste de horários?" | Mostra programados × válidos por hora; todas as horas **inconclusivas**; nenhum vencedor |
| T17 | Post do slot das 14h publicado às 14:25 | Validar | Marcado inválido (atraso > 10 min); conta em programados, não em válidos |
| T18 | Um post das 18h com 10× a mediana (viral) | Fechar análise | Evento excepcional registrado; mediana usada; grade não redefinida por esse post |
| T19 | Slot das 13h (dia B) | Analisar | `vizinho_ancora=sim`; resultado mostrado com e sem ele |
| T20 | Dados sintéticos: mediana geral dos válidos = 150 views; 10h dias úteis = 400, 380, 420; 22h = 50, 60, 70; 16h = 150, 300 | Fechar o piloto | 10h **forte** (mediana 400 = 2,7×, n=3); 22h **fraca** (mediana 60 = 0,4×, n=3); 16h **inconclusiva** (n=2); nova grade proposta como opção 🟢🟡🔴 |
| T21 | Em 2 dias algum comentário esperou mais de 3 h | Revisar capacidade | Reduz para 4 slots de teste por dia mantendo A/B; registra a mudança |
| T22 | Post de teste com link ou imagem | Validar | Fora do formato: inválido |

## Checklist de aceite (critérios da auditoria)

- [ ] Comando A gera roteiro sem colisão de horários e com status e fontes verificáveis. (T01, T02, T03, T05)
- [ ] Comando B com prints incompletos explicita dados ausentes, entrega métricas disponíveis e não estima as demais. (T07, T13)
- [ ] Comando C com amostras incompletas distingue programadas de válidas e não declara vencedor prematuro. (T16, T17, T20)
- [ ] Métrica com denominador zero ou ausente retorna NA. (T08)
- [ ] Posts de idades diferentes não são comparados sem ressalva. (T09)
- [ ] Nenhum dado de comentarista, lead ou empresa terceira é gravado no repo público. (T10)
- [ ] Nenhum commit, push, agendamento, publicação ou DM ocorre sem autorização. (T06, T15)
- [ ] Conflito de documentos é reportado; decisões aprovadas não são sobrescritas em silêncio. (T12)
- [ ] Roteiro e análise têm IDs estáveis e permitem reprocessar sem duplicar. (T01, T14)
