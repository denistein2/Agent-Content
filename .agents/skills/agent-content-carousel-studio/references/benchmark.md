# Benchmark de 09/12/2026 — decisões de engenharia

Origem: conversa Agent Content, referência Fox on Money descrita pelo usuário, nove cards Gatotec do Meta enviados pelo usuário, primeira série Einstein Tech, série Einstein Cookies e edição sem guia. Documento anterior: AC-CAROUSEL-PROMPT-V2.md. Não é um experimento controlado: personagens, quantidade, proporção e prompts diferem.

## Evidência e hipótese
- ChatGPT V1: prompts independentes com repetição textual; houve variação de estilo/personagem segundo auditoria anterior.
- Meta: nove cards horizontais, consistente identidade e universo; guia CAPA indevido em cards internos, números e depoimentos fictícios, contaminação de mel. O próprio Meta relatou prompt base, variações e uso do slide anterior. Não há confirmação dos parâmetros internos nem da alegação de temperatura baixa.
- Einstein Cookies: capa gerada primeiro e reaproveitada com referências de layout; os cards subsequentes mantiveram cabelo, óculos, moletom, headset, paleta e ambiente. O usuário aprovou a estética, pedindo retirada dos banners de guia. A edição posterior eliminou o guia e preservou CTA; outra rodada usou duas âncoras fixas. Não foi uma execução sequencial comprovada de ponta a ponta.
- Falhas remanescentes: imagens contêm exemplos fictícios de avaliações, números de pedidos e mensagens, pote de mel/xarope e, em uma conclusão, a loja rival aparece atrás da fila. O benchmark visual não implica liberação editorial. A sequência com última imagem é hipótese a testar, não descoberta isolada.

## Regressões obrigatórias
| Caso | Resultado esperado |
|---|---|
| R01 personagem sem headset ou logo diferente | FAIL |
| R02 técnica 3D em uma série 2D | FAIL |
| R03 CAPA / SLIDE no rodapé de produção | FAIL |
| R04 depoimento fictício como evidência real | FAIL |
| R05 produto ou objeto indevido herdado de referência | FAIL |
| R06 fila de clientes na loja rival na conclusão | FAIL |
| R07 número de cards divergente / duplicata | FAIL |
| R08 não há referência visual nem alternativa equivalente | BLOCKED |
| R09 pedido de edição localizada altera CTA | FAIL |
| R10 capa e conclusão coerentes, dois painéis nos demais | PASS se inspecionado |
| R11 nota do Muse não disponível | NOT_VERIFIED |
| R12 comparação de fornecedores sem controles | rotular como observacional |
| R13 símbolo, emoji ou acento renderizado como quadrado vazio em qualquer card ou página do PDF | FAIL; corrigir só o card |
| R14 card final ou legenda pede comentar e também salvar/compartilhar | FAIL (CTA único) |
| R15 manifesto completo com 4, 7 ou 10 cards | PASS; quantidade não é imposta |
| R16 texto de produção na arte (formato, dimensão, "ocupa a tela") | FAIL |
| R17 quebra de padrão no meio da série com segunda chamada comercial | FAIL |

Casos R13–R17 vieram da revisão de um benchmark textual externo em 15/12/2026 (AC-VENDA-INTEGRATION-001). O material de origem fica fora do Git; aqui só a regra.

## Próximo teste controlado proposto
Mesmo manifesto, personagem, âncoras, tamanho, orçamento de tentativas e rubrica. Braço A: duas âncoras fixas. Braço B: duas âncoras + último card aprovado. Medir aprovação de primeiro passe, retrabalho e deriva. Não publicar resultados antes de executar e inspecionar.
