# Prompt de auditoria — Agent Content (implementação externa)

> **Como usar:** cola este prompt no ChatGPT e no Claude (o mesmo prompt
> nos dois). Cada um devolve um relatório de auditoria em markdown. Depois
> compara os dois relatórios — onde eles divergem, há um ponto a investigar.
>
> **O que está sendo auditado:** a especificação e o script de banco do
> Agent Content fora do Muse (sistema externo, na plataforma da Stein).
> O auditor NÃO reescreve nenhum arquivo — só entrega o relatório.

---

## O PROMPT (copiar daqui para baixo)

Você vai auditar a especificação e o script de banco do **Agent Content**,
um aplicativo de gestão de conteúdo e vendas (posts, avaliador pré-post,
CRM de leads, clientes, financeiro, suporte) que vai sair do Space do Muse
e virar um sistema externo próprio (Next.js + Supabase + app Meta).

### Material — ler tudo antes de auditar

Repositório: https://github.com/denistein2/Agent-Content (branch `main`).
Se tiveres o repositório local, usa a cópia local. Ler na íntegra:

- `README.md`
- `docs/funcionalidades.md`
- `docs/modelo-de-dados.md`
- `docs/design-tokens.md`
- `docs/arquitetura-externa.md`
- `analisador.md`
- `supabase/migrations/001_initial_schema.sql`
- `prompt-gerar-agent-content-do-zero.md`
- `skills/carrossel-com-imagens/SKILL.md`

### Contexto do produto (para julgar, não para assumir)

- Um banco só (o da Stein), multi-tenant: cada cliente vê só os dados
  dela (isolamento por linha, RLS); o dono vê tudo. NÃO é um banco por
  cliente.
- A cliente cria um usuário na plataforma (e-mail + senha, Supabase Auth).
- O Space do Muse é o protótipo provisório; o sistema externo é o produto.
- Regras invioláveis: nunca inventar métricas ("—", nunca zero); nunca
  inventar experiência do usuário (✋); nada publica ou envia sozinho;
  o cliente nunca vê "Muse"; nomes/@ só na aba Leads; o sistema nasce
  vazio.

### As 5 frentes da auditoria

**1. O script SQL (`supabase/migrations/001_initial_schema.sql`)**
- Sintaxe e compatibilidade com Postgres/Supabase (`gen_random_uuid`,
  `auth.uid()`, tipos, enums, `CHECK`s).
- Chaves estrangeiras: todas apontam para a tabela e coluna certas?
  Alguma referência circular ou `ON DELETE` errado?
- Índices: faltam índices em colunas de filtro frequente (`user_id`,
  `stage`, `status`, `planned_date`)?
- Triggers de `updated_at`: cobrem todas as tabelas que têm a coluna?
- Idempotência: dá para rodar o script duas vezes sem erro
  (`IF NOT EXISTS`, blocos `DO`)?
- O `is_owner()` e as políticas RLS: **existe algum furo de isolamento?**
  Um cliente consegue ler, inserir, atualizar ou excluir dados de outro
  cliente? Verifica com atenção: tabelas com `user_id` direto, `charges`
  (acesso via `clients`), `campaign_fetches` (via `campaigns`), a tabela
  `users` e a função `is_owner()` (o que acontece se o usuário não existe
  em `users`?).
- A chave `service_role` é mencionada em algum lugar inseguro?

**2. Consistência entre os documentos**
- O SQL cobre todas as entidades de `docs/modelo-de-dados.md`? Falta
  alguma tabela, coluna ou regra? Sobrou alguma tabela no SQL que o
  modelo não prevê?
- `docs/arquitetura-externa.md` contradiz `README.md` ou
  `docs/funcionalidades.md` em algum ponto?
- `analisador.md` e `docs/funcionalidades.md` concordam nos números?
  (Exemplo a conferir: o limite para virar campeão é 100 ou 1.000 views?
  O termômetro é Ruim <60 / Bom 60–79 / Excelente 80+ nos dois lugares?)
- O `prompt-gerar-agent-content-do-zero.md` pede algo que a
  especificação não define?

**3. Arquitetura externa**
- O modelo multi-tenant segura para 10 pilotos e depois para clientes
  pagantes? Onde ele pode quebrar?
- O fluxo de cadastro/onboarding (landing → aceite → conta →
  questionário → Space configurado) tem algum buraco? E se a piloto
  parar no meio?
- App Meta próprio: as permissões necessárias existem? O que depende da
  revisão da Meta? O que acontece se a revisão demorar ou negar?
- IA por API: o avaliador e o corretor dependem de quê? O que acontece
  se a API ficar fora do ar ou a chave vazar?
- Carrossel e vídeo: o fluxo (roteiro → imagem → montagem → revisão)
  está completo? Falta algum passo?
- Os passos de implantação (`arquitetura-externa.md` §6) estão na ordem
  certa e completos? Falta algum passo?

**4. Segurança e LGPD**
- Aceite de contrato/LGPD e Termo de Piloto: o registro guarda quem,
  quando e qual versão? A revogação bloqueia o uso de novo?
- Marca d'água, cópia/clique direito desativados e blur: o documento
  promete mais do que entrega?
- Segredos (chaves de API, `service_role`, segredo do app Meta): onde
  ficam? Algum lugar sugere colocar segredo no código ou no repositório?
- Dados sensíveis (telefone e e-mail de leads): quem vê? O RLS protege?

**5. Completude — o que falta para construir e rodar**
- O que a especificação ainda não define e que um desenvolvedor
  precisaria para construir (código Next.js, gateway de pagamento,
  aprovação do app Meta, migração dos dados do Space atual)?
- Existe alguma promessa no material que não tem como cumprir?

### Regras da auditoria

- Não reescreve nenhum arquivo do repositório. Só o relatório.
- Não inventa achados: cada achado cita arquivo e linha (ou trecho).
- Se não conseguires verificar algo (ex.: sem acesso ao Supabase real),
  diz "não verificado" em vez de aprovar ou reprovar.
- Escreve em pt-BR.

### Saída — o relatório (markdown)

1. **Veredito (uma linha):** APROVADO / APROVADO COM RESSALVAS /
   REPROVADO — e uma frase dizendo por quê.
2. **Os 3 achados mais importantes** (os que mais arriscam o projeto).
3. **Tabela de achados por severidade** — Crítico / Alto / Médio / Baixo —
   com: arquivo e linha, problema, impacto, correção sugerida.
4. **Lista do que falta** para construir e rodar (completude).
5. **O que está certo** (3 a 5 pontos que a especificação acertou — para
   não perder na revisão).

Devolve o relatório em markdown.

---

## FIM DO PROMPT
