# Modelo de dados — Agent Content

> Todas as tabelas têm isolamento por cliente (tenant) via RLS desde o dia 1.
> O usuário dono (Stein) vê tudo; cada cliente/usuário vê só o seu.
> Campos vazios aparecem como "—" na interface, nunca como zero.
> Nenhuma tabela nasce com dados de exemplo.

## posts

Post planejado, rascunho, pronto ou publicado. Um post pode ser texto único
ou fio (thread) com várias partes.

| Campo | Tipo | Regras |
|---|---|---|
| id | uuid (PK) | gerado pelo sistema |
| user_id | uuid (FK → users) | dono do post |
| channel | text | `threads` ou `instagram` (sempre minúsculo; normalizar na leitura e na gravação) |
| title | text | título interno |
| hook | text | primeira linha / gancho |
| hookVariations | text[] | até 5 variações do gancho |
| body | text | corpo do post único |
| threadParts | text[] | partes do fio, cada uma dentro do limite do canal (Threads ~500 caracteres; Instagram 2.200) |
| cta | text | chamada final (ex.: "Comenta PILOTO que eu te chamo no PV") |
| ctaKeyword | text \| null | palavra-chave do CTA (ex.: PILOTO) |
| pillar | text | pilar (lista em Cadastros; ex.: "IA na prática", "Bastidores da Stein", "Varejo e software", "Vendas e aprendizados reais") |
| topic | text \| null | tópico (ex.: "Reforma Tributária", "ERP") |
| format | text | formato (ex.: "Texto curto", "Fio", "Carrossel", "Vídeo") |
| status | enum | `ideia` → `rascunho` → `pronto` → `publicado`; também `adiado`, `cancelado` |
| statusReason | text \| null | motivo do status (ex.: "Aguardando validação comercial") |
| plannedDate | date \| null | `AAAA-MM-DD` |
| plannedTime | text \| null | `HH:MM` (horário de Brasília) |
| scheduled | boolean | se tem agendamento ativo |
| series | text \| null | série (ex.: "IA na prática", "Dia X de 31") |
| productId | uuid \| null (FK → products) | produto/serviço que o post vende |
| needsExperience | boolean | true quando o texto depende de experiência real (✋) |
| experienceConfirmed | boolean | só vira Pronto com ✋ se true ("Confirmado por mim") |
| origin | text | `manual` ou `automatico` (piloto automático) |
| notes | text | anotações internas (fontes, contexto) |
| evalDist | int \| null | avaliação de distribuição (ver avaliador; não exibir número — ver termômetro) |
| evalClient | int \| null | avaliação de trazer cliente |
| evalChecks | jsonb | checklist do avaliador: `{ text, done, doneBy, flag }` |
| evalAt | timestamp \| null | quando foi avaliado |
| publishedAt | timestamp \| null | quando publicou (Brasília) |
| publishedLink | text \| null | link do post publicado |
| threadsPostId | text \| null | id do post no Threads |
| experimentId | uuid \| null | se for experimento |
| isWinner | boolean | campeão (ver abaixo) |
| isTest | boolean | post de teste |

**Regras:**

- Campeão: post com mais de 1.000 views vira 🏆 e pode gerar V2 com CTA.
- Publicar: só post Pronto, canal Threads/Instagram, com ✋ confirmado se
  houver; modal de confirmação mostra o texto exato; fio publica como cadeia
  de respostas com o CTA por último; sucesso grava Publicado + link + hora;
  falha mantém Pronto com erro visível. **Nada publica sem confirmação.**
- CTA não é anexado de novo quando o fio já termina com ele (prévia, cópia
  e publicação).
- Agendamento: no horário, chega um cartão de confirmação; nada publica
  automático.

## leads

Contato comercial. Nomes/@ ficam **só aqui**; o resto do sistema mostra
contagens.

| Campo | Tipo | Regras |
|---|---|---|
| id | uuid (PK) | |
| user_id | uuid (FK → users) | |
| business | text | nome do negócio |
| person | text \| null | nome da pessoa |
| handle | text \| null | @ no Instagram/Threads |
| phone | text \| null | telefone (não validado como WhatsApp) |
| email | text \| null | |
| origin | text | origem (lista em Cadastros; ex.: "Meta Ads", "Busca local") |
| sourcePostId | uuid \| null (FK → posts) | post de origem |
| stage | enum | `Novo` → `Comentou` → `Chamado no PV` → `Respondeu` → `Em conversa` → `Demonstração` → `Proposta` → `Cliente`; também `Descartado` (com motivo) |
| productId | uuid \| null (FK → products) | produto/serviço que o lead quer |
| firstContactDate | date \| null | |
| notes | text | |
| diagnostic | jsonb \| null | diagnóstico de Oportunidades (abaixo) |
| diagState | enum | `sem_diagnostico`, `pending` ("Analisando…"), `pronto` |
| updatedAt | timestamp | usado pelo follow-up |

**Funil:** ordem dos estágios é configurável (arrastar p/ reordenar) e vale em
todo lugar onde o funil aparece. Lead que chega a Cliente cria o registro
correspondente em `clients` automaticamente.

**Follow-up ("Precisa cutucar"):** lead em `Chamado no PV`, `Respondeu` ou
`Em conversa` parado há 3+ dias (configurável em Configurações), ou em
`Comentou` há 3+ dias sem ser chamado, entra na lista com texto de follow-up
pronto (tom do dono, com nome/negócio/produto). Nada envia sozinho. Lead sai
da lista quando avança ou responde.

**Diagnóstico de Oportunidades (`diagnostic`):**

| Canal | Situação | Observações registradas |
|---|---|---|
| Site | `OK` / `fraco` / `não tem` / `não verificado` | URL, ou "só Linktree" etc. |
| Instagram | idem | seguidores, nº de posts, data e retorno do último post |
| Threads | idem | |
| Facebook | idem | |
| Google Maps | idem | tem perfil / não encontrado / não tem |

- Só números realmente observados; o que não dá para confirmar sem acesso à
  conta do lead fica `não verificado`, nunca inventado.
- Campo `offerSuggestion`: o que oferecer para cada oportunidade, ligado ao
  catálogo de `products` quando houver item correspondente.
- `diagSource`: `manual` ou `automatico`; `diagAt`: data/hora da análise.
- **Diagnóstico automático:** toda importação (lote diário, arquivo, Meta
  Ads) e todo lead criado à mão enfileiram a análise em segundo plano, em
  lotes de até 30. Botão "Analisar todos sem diagnóstico (N)" drena o backlog
  em rodadas de 30, avisando quantos faltam.

**Importação/exportação:** CSV (delimitador `;`, ordem fixa de colunas) ou
lote em markdown, com dedupe por telefone e por nome+cidade e motivo de falha
por linha. Exportação em CSV.

## clients

| Campo | Tipo | Regras |
|---|---|---|
| id | uuid (PK) | |
| user_id | uuid (FK → users) | usuário do Space vinculado |
| name | text | nome do cliente |
| business | text \| null | negócio/perfil |
| whatsapp | text \| null | |
| email | text \| null | |
| startDate | date \| null | início |
| status | enum | `Em implantação`, `Ativo`, `Inativo`, `Piloto` |
| agreedValue | numeric \| null | valor combinado; vazio = "sob consulta, cada perfil tem o seu preço" |
| freeUntil | date \| null | "Gratuito até" (pilotos: início + 6 meses) |
| notes | text | |

**Pilotos:** contador X/10 de vagas com barra; trava na 11ª vaga. O Financeiro
bloqueia novas cobranças para pilotos no período gratuito (na interface e no
servidor) e exclui essas cobranças dos totais a receber/vencido.

## products (Produtos e Serviços)

| Campo | Tipo | Regras |
|---|---|---|
| id | uuid (PK) | |
| user_id | uuid (FK → users) | |
| name | text | |
| type | enum | `Produto` ou `Serviço` |
| price | numeric \| null | |
| description | text | |
| category | text | lista em Cadastros |
| photoUrl | text \| null | opcional |
| stockQty | int \| null | quantidade simples; controle real de estoque fica no EstoqueControl/ERP, não aqui |
| active | boolean | |

Criar/editar/desativar/excluir (excluir com confirmação + Desfazer). Busca e
filtros por tipo/categoria. Cada produto mostra contagem de posts e leads
ligados. Catálogo começa vazio.

## charges (Financeiro)

| Campo | Tipo | Regras |
|---|---|---|
| id | uuid (PK) | |
| clientId | uuid (FK → clients) | |
| kind | enum | `implementação` (única) ou `mensalidade` (recorrente) |
| amount | numeric | valor registrado; vazio não existe — sem valor, não há cobrança |
| dueDate | date | vencimento |
| status | enum | `A receber`, `Recebido`, `Vencido` |
| receivedAt | date \| null | carimbado por "marcar recebido" |

Totais usam só valores registrados; baldes vazios mostram "—".

## support_tickets (Suporte)

| Campo | Tipo | Regras |
|---|---|---|
| id | uuid (PK) | |
| user_id | uuid (FK → users) | |
| title | text | |
| description | text | |
| screenshotUrl | text \| null | upload |
| category | text | lista em Cadastros |
| priority | enum | ex.: Baixa/Média/Alta |
| module | text | módulo/aba afetado |
| expectedVsActual | text | o que aconteceu vs. o esperado |
| contact | text | contato para resposta |
| status | enum | `Aberto` → `Em atendimento` → `Resolvido` |
| notes/history | jsonb | histórico do ticket |

Enquanto o SSD não está ativo, tickets ficam com estado honesto
**"Aguardando SSD"**; o envio ao SSD responde que nada foi enviado e não
inventa número de ticket.

## feedbacks

| Campo | Tipo | Regras |
|---|---|---|
| id | uuid (PK) | |
| user_id | uuid (FK → users) | |
| stars | int (1–5) | |
| text | text | |
| name | text \| null | opcional |
| handle | text \| null | @ opcional |
| authorized | boolean | "Autorizo a Stein a usar meu depoimento" — sem isso, só interno |

Após enviar, o sistema prepara texto pronto para postar com @deniss.tech e
oferece Copiar texto / Abrir Threads / Abrir Instagram. Não posta nas contas
do cliente nem finge que postou.

## pilot_term_records (Termo de Piloto)

| Campo | Tipo | Regras |
|---|---|---|
| id | uuid (PK) | |
| user_id | uuid (FK → users) | piloto vinculado |
| name | text | nome de quem aceitou |
| acceptedAt | timestamp | data/hora |
| termVersion | text | versão do termo |
| language | text | idioma |

Termo (rascunho, precisa de revisão de advogado antes de uso real):
confidencialidade, proibição de copiar/recriar e de usar a inteligência do
sistema, não concorrência durante o piloto + 12 meses. Aceite em tela cheia
antes de entrar. Pilotos rodam com marca d'água (nome/@) em todas as telas,
seleção/cópia/clique direito desativados e blur ao perder o foco — dificulta
e identifica vazamento, não impede 100%.

## users (Usuários)

| Campo | Tipo | Regras |
|---|---|---|
| id | uuid (PK) | |
| name | text | |
| role | enum | dono (Stein), equipe, cliente |
| language | text | `pt`, `en`, `es` |
| brandName / logoUrl / primaryColor | | white-label por cliente |

Multiusuário: cada usuário vê só o seu conteúdo e configurações; o dono vê
tudo. Troca de usuário ativo na tela.

## suggestions (Sugestões / Ideias)

Ideias de post (da IA ou digitadas pelo dono): pilar, gancho, CTA/palavra-chave,
✋ quando depender de experiência real. Radar editorial vira ideias aqui.

## insights

- `insight_days`: resumo por dia (views, likes, replies, seguidores, cliques
  no link) — do Threads e do Instagram, via API oficial.
- `insight_posts`: métricas por post (views, likes, comentários, reposts).
- Nunca inventar: métrica indisponível mostra "—".

## consent_records (Contrato/LGPD)

| Campo | Tipo | Regras |
|---|---|---|
| id | uuid (PK) | |
| user_id | uuid (FK → users) | |
| name | text | nome confirmado |
| acceptedAt | timestamp | |
| termsVersion | text | |
| language | text | |
| accepted | jsonb | o que foi aceito (2 obrigatórios + 1 opcional de comunicações) |

Gate em tela cheia no primeiro acesso e quando a versão dos termos muda. Sem
aceite, o Space fica bloqueado. Revogação bloqueia o uso de novo. O e-mail de
aviso de aceite não é enviado de dentro do sistema (fica "pendente" até o
dono enviar por fora).

## Outras entidades

- `comment_items`: comentários de Threads/Instagram precisando de resposta
  (post, autor, texto, resposta sugerida, resolvido ou não).
- `campaigns` / `campaign_fetches`: campanhas do Meta Business Manager e
  importação de leads com origem "Meta Ads".
- `copy_texts`: textos de copywriting gerados (ganchos, legendas, CTAs).
- `creations`: carrosséis/vídeos gerados (origem: post ou texto digitado).
- `media_jobs`: trabalhos de geração de mídia.
- `profile_suggestions`: sugestões de bio (limite 150 caracteres contando
  bio + CTA; contador N/150; versões antigas acima do limite em vermelho).
- `notes`, `hooks`, `results`: registros auxiliares do sistema.
- `app_settings` / `app_state`: configurações globais e estado do app.

## Migração de dados (do Space atual)

Inventário → exportar CSV/JSON + baixar anexos → importar no Supabase novo
→ conferir contagens e amostras registro a registro. O Space continua como
origem até o externo passar nos testes; só depois desliga-se a origem,
mantendo um backup exportado.
