---
name: geracao-de-leads
description: "Geração de leads da Stein Technology pelo método provado em 2026-12-12 (lotes de 300, 1.000 e 10.000 Brasil): varre slots nicho×cidade com a ferramenta local-search, limpa, dedupa contra todos os lotes anteriores, prioriza telefone móvel, salva o lote em markdown e importa na aba Leads do Space Agent Content com análise de Oportunidades enfileirada. Usa quando o Denis pedir para gerar leads, aumentar o lote, varrer uma cidade/nicho ou revisar o job diário. Nunca repete lead nem baixa o critério de limpeza para encher número."
argument-hint: "[quantidade] [nicho] [cidade/UF ou região]"
license: MIT
metadata:
  author: Stein Technology
  version: "1.0.0"
  created: "2026-12-12"
---

# Geração de Leads — Stein Technology

Método que gerou, em 2026-12-12, um lote de 300 (região metropolitana de
Porto Alegre), um de 1.000 (48 slots) e um de 10.000 Brasil todo (72 cidades,
~15 min de varredura, 9.999 importados com 1 duplicado). Geração não é
gargalo em nenhuma escala que a Stein precise; os gargalos reais são a fila
de análises de Oportunidades e a capacidade de abordagem do Denis.

## Fontes de verdade

- Busca de lugares: `/opt/hatch/bin/local-search` com `--query "<termo>"`,
  `--location "<Cidade, UF>"` e `--limit 50`. Retorna nome, telefone, site,
  endereço (com localidade), categoria primária e avaliação quando existe.
- Rotação de slots e histórico: `~/workspace/leads/rotation-state.md`.
- Lotes anteriores (base do dedupe): todos os `leads-*.md` em
  `~/workspace/leads/`.
- Destino: aba Leads do Space **Agent Content | @deniss.tech**
  (slug `agent-content-deniss-tech`), ação `importLeadsFile` via
  `artifact.invoke_action`. A importação enfileira automaticamente a análise
  pública de Oportunidades de cada lead novo — nunca chamar `analyzeLead`
  lead a lead depois de importar.
- Job diário: cron `leads-diarios-0700`, **300 leads novos/dia às 07:00**
  (decisão do Denis em 2026-12-12), com filtro de móveis.

## Passo 1 — Definir os slots (nicho × cidade)

1. Ler `rotation-state.md` e pegar os próximos slots da rotação. Um slot
   rende tipicamente **15–40 leads limpos**; para fechar a quantidade pedida,
   varrer slots em sequência (300 ≈ 10–12 slots; 1.000 ≈ 48 slots).
2. Estratégia de expansão: secar food service em Porto Alegre e região
   metropolitana primeiro; depois interior do RS; depois outros estados.
   Agent Content e FunilMaker são de qualquer nicho — se food service secar
   numa cidade, nichos vizinhos (beleza, varejo) entram como slots novos
   registrados, nunca como improviso silencioso.
3. Manter a lista de próximos slots sempre com pelo menos 10 à frente no
   `rotation-state.md`.

Buscas complementares por nicho (rodar todas, o pool junta e dedupa):

- Docerias: `doceria`, `confeitaria`, `doces`, `bolo`, `brigadeiro`
- Restaurantes: `restaurante`, `buffet`, `churrascaria`, `comida caseira`,
  `sushi`
- Lancherias: `lancheria`, `lanchonete`, `lanches`, `xis`, `hamburgueria`
- Cafeterias: `cafeteria`, `café`, `coffee`
- Padarias: `padaria`, `panificadora`
- Pizzarias: `pizzaria`, `pizza`
- Sorveterias e açaí: `sorveteria`, `açaí`, `sorvetes`
- Mercados e minimercados: `mercado`, `minimercado`, `supermercado`,
  `mercearia`

## Passo 2 — Limpeza (regras consolidadas em 2026-12-12)

Manter só o que passar em tudo:

1. **Só a cidade-alvo do slot**: a localidade do endereço tem que ser a
   cidade buscada. Resultado de cidade vizinha fora, mesmo que seja bom.
2. **Telefone obrigatório, com o DDD da região-alvo** (51 enquanto for região
   metropolitana de Porto Alegre; DDD da cidade em varredura nacional).
   Sem telefone público, fora — lead sem telefone não é abordável.
3. **Fora do nicho fora**, conferindo nome **e** categoria primária: clínicas
   e saúde, beleza, vestuário, investimentos, software, escolas, lojas,
   oficinas etc. são os falsos positivos clássicos de buscas como "doces",
   "bolo" e "açaí".
4. **Grandes redes e franquias fora** (McDonald's, Subway, Cacau Show,
   Brasil Cacau, Graal, Zaffari, Carrefour, Atacadão, Assaí, Cheirin Bão,
   Go Coffee, Spoleto, Habib's, Outback, Starbucks, Kopenhagen etc.).
   A Stein vende para negócio local com decisor acessível.
5. **Nicho de outro slot fora**: pizzaria não entra no slot de restaurantes,
   cafeteria não entra no slot de docerias, mercado não entra no slot de
   padarias. Cada lead pertence a um slot só, para a composição do lote
   continuar legível.

## Passo 3 — Dedupe (nunca repetir lead)

- Dedupe por **telefone** (só dígitos) e por **nome normalizado + cidade**
  contra **todos** os arquivos `leads-*.md` em `~/workspace/leads/` e dentro
  do próprio lote.
- Nome normalizado: minúsculas, sem acento, sem pontuação. "Padaria Central"
  em duas cidades diferentes são dois leads; na mesma cidade, um só.
- O importador do Space também dedupa (telefone ou nome+cidade) e devolve
  `alreadyExisted` — se vier maior que zero, o dedupe local falhou em algum
  ponto; registrar e corrigir, não ignorar.

## Passo 4 — Filtro de móveis (aprovado pelo Denis em 2026-12-12)

- **Móvel** = DDD + 9 dígitos começando com 9: candidato a WhatsApp, **não
  validado**. **Fixo** = DDD + 8 dígitos: improvável ter WhatsApp no número
  publicado (pode ter WhatsApp Business em outro número não publicado).
- Na seleção, **móveis primeiro**: coletar o pool limpo dos slots e selecionar
  móveis até fechar a quantidade; fixos só completam se os móveis não
  bastarem.
- Fixo que entra vai marcado com o sufixo ` (fixo)` no nome e agrupado no
  **fim da tabela** do lote. Cabeçalho registra quantos móveis e fixos.
- Referência real: no lote de 10.000, 8.370 móveis + 1.630 fixos (84%
  candidato a WhatsApp). Sem o filtro, ~41% do lote era fixo.

## Passo 5 — Salvar os arquivos do lote

- Um arquivo por slot: `~/workspace/leads/leads-<nicho>-<cidade>-AAAA-MM-DD.md`
- Um arquivo combinado do lote:
  `~/workspace/leads/leads-lote-<quantidade>-AAAA-MM-DD.md`
- Formato: cabeçalho com data, pedido do Denis, composição por slot
  (quantidade e quantos com site), limpeza aplicada e a ressalva de não
  validação; depois a tabela:

  `| # | Nome | Telefone | Site | Avaliação | Endereço |`

- Nome com `|` quebra a tabela: trocar por ` - ` antes de salvar
  (ex.: "Doceria Exemplo | Novo Hamburgo" → "Doceria Exemplo - Novo
  Hamburgo").
- Site ou avaliação que a busca não retornou: `—`. Nunca inventar telefone,
  site ou avaliação; só o que a busca retornou.

## Passo 6 — Importar no Space

1. Importar o arquivo combinado via `artifact.invoke_action`, slug
   `agent-content-deniss-tech`, ação `importLeadsFile`, com o markdown
   completo e `sourceLabel` identificando o lote e a data.
2. O markdown tem limite de tamanho: importar em **partes de 250–500 linhas**
   (cada parte com cabeçalho + cabeçalho da tabela), em sequência, registrando
   `parsed`/`imported`/`alreadyExisted` de cada parte.
3. Verificar os totais antes de reportar sucesso. Se a importação falhar,
   entregar arquivos e resumo mesmo assim e avisar que a importação ficou
   pendente — nunca importar lead por lead.
4. Atualizar `rotation-state.md`: slots varridos como feitos, histórico com
   data/slots/quantidades/arquivos, próximos slots.

## Passo 7 — Resumo para o Denis

Curto, em pt-BR: total de leads novos, quantos móveis e fixos, composição
por nicho/cidade, quantos com site, resultado da importação
(importados/duplicados), total acumulado na aba Leads se conhecido, link do
arquivo combinado e próximos slots. Se uma cidade rendeu zero ou muito pouco
(ex.: Vitória/ES rendeu zero em 2026-12-12 por filtro de localidade), dizer
honestamente em vez de esconder no total.

## Regras duras

- **Nunca repetir lead nem baixar o critério de limpeza para encher número.**
  Se não der para fechar a quantidade pedida, entregar o que houver, dizer
  quantos faltaram e o que foi varrido, e propor a expansão (novas cidades,
  nichos ou estados).
- Lead frio é só um nome com telefone público: móvel é candidato a WhatsApp,
  não validado; decisor, sistema atual e orçamento só se confirmam na
  conversa. Nunca apresentar lead gerado como oportunidade qualificada.
- Nada é enviado a lead a partir desta skill. Abordagem é outra skill
  (`abordagem-whatsapp`), com aprovação do Denis.
- Observações de execução vão para `~/memory/AAAA-MM-DD.md`, não para
  `MEMORY.md`.

## O que esta skill nunca faz

- Inventar telefone, site, avaliação ou qualquer dado de negócio.
- Repetir lead já entregue ou relaxar limpeza para bater meta de quantidade.
- Afirmar que um telefone tem WhatsApp, que o decisor foi identificado ou
  que o negócio usa/não usa um sistema.
- Enviar mensagem, e-mail ou qualquer contato ao lead gerado.
- Importar sem verificar `parsed`/`imported`/`alreadyExisted`, ou reportar
  sucesso de importação que não foi confirmada.
