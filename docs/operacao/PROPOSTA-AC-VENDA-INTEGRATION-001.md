# AC-VENDA-INTEGRATION-001 — peça de conversão: cobertura, proposta ao avaliador e experimento

> Proposta técnica de 15/12/2026. Nada aqui está aprovado, publicado ou em
> produção. Postagem segue pausada desde 10/12/2026. O avaliador vigente é o
> `analisador.md` v1 e não foi alterado.

## 1. Origem e limites

Um material externo sobre carrosséis orientados à conversão (SOP, prompt,
checklist, roteiro de DM e um carrossel de exemplo) foi revisado contra as
skills da main. A procedência e os direitos desse material não foram
confirmados: os originais ficam fora do Git, e nada da copy, do layout ou do
nome do método foi reproduzido aqui. O que entrou nas skills é redação própria,
adaptada às regras que já existiam.

## 2. Inventário de cobertura

| Requisito | Fonte canônica | O que mudou | Teste |
|---|---|---|---|
| Ficha da peça (objetivo, ICP, dor, objeção, evidência, oferta, CTA) | `conteudo-social` | Seção nova "Peça de conversão (opcional)" | T04, T16 |
| CTA único em fio, legenda, comentário e card final | `conteudo-social` + `analisador.md` §3.3 | Regra explícita; "comenta e salva" reprova | T01, T03 |
| Material prometido precisa existir | `analisador.md` §3.3 | Só referência; regra do avaliador não mudou | T02 |
| Sinal ≠ intenção; estágio só com evidência | `qualificacao-diagnostico`, `metricas-revops` | Triagem inbound + conversas vindas de conteúdo | T05, T07 |
| Sem sequência nova para quem pediu material e sumiu | `PRECEDENCIA-CADENCIA.md` | Só ponteiro; prazos não mudaram | T06 |
| ✋ e sem placeholder na entrega | `conteudo-social`, `analisador.md` §4 | Preservado; exemplo sem colchetes | T08 |
| AIDA, erro × acerto e leitura em Z como opção | Carousel Studio G0 | Manifesto por card; quantidade livre | T09 |
| Glifo ausente e texto de produção na arte | Carousel Studio G4/G7 + benchmark | Bloqueadores e regressões R13–R17 | T10 |
| Proporção e rodapé por modo | `carrossel-com-imagens` | Tabela por modo; 3:4 só por manifesto | T11 |
| Pausa, aprovação, experimentos fora do nicho | `conteudo-social` | Sem mudança (verificado) | T12 |
| Privacidade do repositório público | Quality Gate + índice | Teste de impressão digital da fonte | T13 |
| Termômetro e limites do avaliador | `analisador.md` | Sem mudança (verificado) | T14 |
| Grafo de dependências e índice | `PRECEDENCIA-CADENCIA.md` | Índice alinhado à fonte canônica | T15 |
| Experimento sem resultado vira NOT_VERIFIED | `engenharia-reversa-resultados` | Teste candidato com ponteiro para este plano | T16 |

Não foi criada skill nova nem segundo orquestrador: as 20 skills comerciais da
PR #21 continuam sendo o conjunto.

## 3. Proposta para o avaliador (não aplicada)

Checklist complementar, só para peças marcadas como conversão. Não altera
pesos, thresholds, eixos nem o termômetro; não destrava post Ruim nem post com ✋.

| Critério | Pergunta |
|---|---|
| Aderência à dor | A primeira linha é a dor da ficha, em cena de loja? |
| Objeção tratada | Alguma parte responde a objeção, em vez de só citá-la? |
| Prova disponível | A evidência citada existe, com fonte e data, ou a peça está marcada como teste? |
| Ação única | Há uma ação comercial só, igual em todos os lugares? |
| Material existente | O que o CTA promete existe e foi autorizado? |
| Adequação visual | O formato escolhido (foto, personagem, animado) cabe na história? |
| Estágio de intenção | O CTA qualifica dono de loja, não curioso? |

Tensão registrada: o `analisador.md` §4 descreve **[colchetes]** para a parte
que o Denis completa, enquanto `conteudo-social` e o contrato editorial proíbem
lacuna na entrega. Esta proposta não muda o mecanismo do ✋; resolver é decisão
do Denis.

## 4. Experimento candidato (não executado)

**Hipótese:** numa peça já alinhada ao ICP, tratar uma objeção explícita, com
evidência adequada e CTA que qualifica, aumenta conversas qualificadas por
alcance sem piorar a distribuição. Não comprovar a hipótese é resultado válido.

**Desenho:** 4 pares (8 rascunhos). A = método atual. B = uma intervenção só:
tratamento explícito da objeção. Pareados em tema, frente, oferta, canal,
formato e janela de coleta. Testar o pacote inteiro (estrutura + visual + CTA)
só como "teste de pacote", sem atribuir efeito a uma parte.

**Métricas:**

- Principal: conversas qualificadas por 1.000 visualizadores (ou alcance),
  mesmo denominador por canal e coorte.
- Secundárias: views (separadas de pessoas), salvamentos e compartilhamentos
  por alcance, comentários válidos com a palavra-chave, diagnósticos aceitos;
  proposta e venda só com atribuição comprovada.
- Operação: % de comentários respondidos no prazo, maior espera, tempo de
  produção e de revisão, número de revisões, sinais negativos.
- Sem denominador ou origem confiável: `NA`, nunca zero.

**Janelas:** checkpoints 1h, 24h, 48h e 7d, como em `conteudo-social`.

**Decisão (a fechar com o Denis antes de rodar):** baseline real, diferença
mínima relevante e critério de parada. Repetir se houver sinal favorável em
conversas qualificadas com distribuição e capacidade aceitáveis; revisar se só
o alcance melhorar; abandonar ou mudar se piorar qualidade, capacidade ou
confiança; inconclusivo quando amostra, atribuição ou dados não sustentarem.
Amostra pequena é exploratória: sem significância declarada.

**Gates:** pausa encerrada pelo Denis; cada peça aprovada uma a uma; limite de
posts planejados por dia respeitado; sem nova coleta de leads; sem DM automática.

**Status:** NOT_VERIFIED (nenhum dado coletado).

## 5. Decisões pendentes do Denis

1. Mesclar ou não a "Peça de conversão" (opcional) em `conteudo-social`.
2. Aplicar ou não o checklist complementar ao avaliador (exige gate próprio).
3. Colchetes do ✋ no `analisador.md` × proibição de lacuna na entrega.
4. Rodar ou não o experimento de 4 pares quando a pausa cair, com baseline e
   critério de parada definidos.
5. Campo próprio de origem do post no lead (hoje vai em texto na nota).
