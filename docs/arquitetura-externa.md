# Arquitetura externa — Agent Content fora do Muse

> Como o Agent Content funciona quando sai do Space do Muse e vira um
> sistema próprio, na plataforma da Stein. Fonte da verdade junto com
> `README.md`, `docs/funcionalidades.md`, `docs/modelo-de-dados.md`,
> `docs/design-tokens.md`, `analisador.md` e o script do banco em
> `supabase/migrations/001_initial_schema.sql`.

## 1. A resposta curta

- **O Space do Muse é provisório.** Ele é o protótipo que valida o produto:
  prova que o avaliador, o funil e o CRM funcionam com clientes reais. O
  sistema externo é o produto de verdade.
- **Um banco só, o da Stein.** Não se cria um banco por cliente. A cliente
  cria um **usuário na tua plataforma** (e-mail + senha) e os dados dela
  ficam no mesmo banco, isolados por cliente (cada registro aponta para o
  `user_id` dela; o banco só deixa ela ver os dados dela — RLS). Tu, como
  dono, vê tudo.
- **Por cliente, o trabalho é só o cadastro + o questionário.** O sistema
  (código, banco, integrações) é implantado uma vez. Cada piloto nova só
  cria a conta e responde o diagnóstico — o Space dela é configurado
  automaticamente. Nada de implantar um sistema por cliente.

## 2. Por que um banco por cliente é a escolha errada

| Um banco por cliente | Um banco, multi-tenant (o certo) |
|---|---|
| Uma migration por banco, N vezes | Uma migration, vale para todos |
| Um backup por banco | Um backup |
| Custo e operação multiplicados por cliente | Custo fixo, escala com uso |
| Para corrigir um bug, tocar N bancos | Corrige uma vez |
| O dono precisa conectar em N bancos para ver tudo | O dono vê tudo em um só lugar |

O isolamento por cliente existe do mesmo jeito — por linha, não por banco
(RLS no Supabase). É o padrão de SaaS e é o que o README já previa
("isolamento por cliente (tenant) desde o dia 1").

## 3. As peças (o que substitui o que o Muse fazia hoje)

| Peça | No Space (hoje) | No sistema externo |
|---|---|---|
| Hospedagem do app | Muse | Vercel (Next.js) + domínio próprio |
| Banco de dados | Dados do Space | Supabase (Postgres + Storage) — script em `supabase/migrations/001_initial_schema.sql` |
| Login e contas | Conta do Muse | Supabase Auth (e-mail + senha, recuperação de senha) |
| IA (avaliador, sugestões, corretor) | IA do Muse | API de IA contratada, chave própria, custo por uso |
| Publicar no Threads/Instagram | Conector do Muse | App próprio no Meta for Developers (OAuth, publicação + métricas via Graph API) |
| Métricas | Conector do Muse | Meta Graph API (números reais; indisponível mostra "—") |
| E-mail transacional | — | Serviço transacional com domínio autenticado (SPF/DKIM) |
| Carrossel e vídeo | Geração do Space | Provedor de imagem/vídeo por API + montagem no servidor (ver §5) |
| Suporte | Aba Suporte | Stein Service Desk (SSD) quando ativo; até lá, "Aguardando SSD" |
| Pagamento | — | Cobrança via cartão em arquivo (a definir: gateway) |

## 4. Fluxograma — do cadastro ao uso diário

```mermaid
flowchart TD
    A[Landing de pilotos] --> B[Aceita os termos]
    B --> C[Cria conta na plataforma\n(e-mail + senha)]
    C --> D[Questionário de diagnóstico\n(o que ela quer no Space)]
    D --> E[Space configurado\nsó com os módulos dela]
    E --> F[Usa: planeja posts, leads, vendas]
    F --> G[Post Pronto + ✋ confirmado]
    G --> H{Publicar no Threads?}
    H -->|Sim, com confirmação| I[Meta Graph API publica]
    H -->|Não| F
    I --> J[Métricas voltam pela API\n(Relatórios)]
    F --> K[Comentário com palavra-chave]
    K --> L[Lead no funil]
    L --> M[Demonstração → Proposta → Cliente]
```

E o fluxo de quem implanta (tu, uma vez só):

```mermaid
flowchart LR
    S1[Criar projeto Supabase] --> S2[Aplicar 001_initial_schema.sql]
    S2 --> S3[Criar usuário dono\nrole = dono]
    S3 --> S4[Deploy na Vercel\n+ variáveis de ambiente]
    S4 --> S5[Criar app no Meta\nfor Developers]
    S5 --> S6[Apontar domínio próprio]
    S6 --> S7[Primeira piloto se cadastra]
```

## 5. Como fica cada parte fora do Muse

### Conteúdo e avaliador

O avaliador é o `analisador.md` rodando como código (`lib/evaluator.ts`):
recebe o texto do post e devolve as duas notas (distribuição e cliente),
o termômetro (Ruim/Bom/Excelente), o checklist e os pontos de correção —
chamando a API de IA contratada. O corretor automático usa a mesma API,
em até 3 rodadas, guardando sempre a melhor versão. Nada do avaliador
depende do Muse: ele depende do prompt (o algoritmo) + da API de IA.

### Carrossel

1. O post (ou texto digitado) vira o roteiro: título + texto por slide.
2. Imagens: busca em banco de imagens por API, ou geração por API de
   imagem, ou upload da cliente. Nunca inventar foto de produto da
   cliente.
3. Montagem no servidor: foto + painel com o texto, no padrão Stein
   (fundo `#0B0D12`, azul `#1F5EFF`, 1080x1350 vertical 4:5).
4. O carrossel pronto fica anexado ao post para revisão. Nada publica
   sozinho.

### Vídeo

Mesmo princípio: roteiro do post → cenas (cards animados / slideshow /
narração) → renderização por provedor de vídeo → arquivo para revisão e
anexo ao post. Durações 15/30/60/até 90 segundos.

### Integrações

- **Threads/Instagram:** app próprio no Meta for Developers. A cliente
  conecta a conta dela por OAuth, dentro do sistema. Publicar exige a
  confirmação dela na tela, sempre. Métricas vêm da Graph API.
- **Threads não tem API de DM:** comentário → DM no Threads continua
  sendo resposta pública + DM manual. No Instagram existe a resposta
  privada oficial (1 por comentário, em até 7 dias).
- **WhatsApp:** sem conector oficial — o sistema mostra "Sem conector"
  honestamente, em vez de fingir que integra.
- **Gmail/SMS/Drive/Docs/Canva/Dropbox/GitHub:** conexões por OAuth, uma
  por vez, fora do fluxo principal.

### E-mail da plataforma

Aviso de aceite, aviso de ticket, relatórios e recuperação de senha saem
do serviço transacional com domínio autenticado. O aceite do piloto fica
registrado em `pilot_term_records` (quem, quando, versão do termo).

## 6. Implantação — passo a passo (uma vez só)

1. **Supabase:** criar o projeto (região próxima ao Brasil), copiar
   `SUPABASE_URL`, `SUPABASE_ANON_KEY` e `SUPABASE_SERVICE_ROLE_KEY`.
2. **Banco:** no SQL Editor do Supabase, colar e rodar
   `supabase/migrations/001_initial_schema.sql`. Confere se as tabelas e
   as políticas RLS foram criadas.
3. **Usuário dono:** criar o teu usuário em `users` com `role = 'dono'`
   (o cadastro pela interface cria como `cliente`; o primeiro dono é
   promovido direto no banco).
4. **Vercel:** conectar o repositório do código (Next.js), configurar as
   variáveis de ambiente (Supabase, Meta App, chave da IA, e-mail).
5. **Meta for Developers:** criar o app, configurar OAuth para Threads e
   Instagram, pedir as permissões de publicação e leitura de métricas
   (revisão da Meta).
6. **Domínio:** apontar o domínio próprio para a Vercel. O endereço não
   cita o Muse (white-label desde a base).
7. **Teste:** cadastrar a primeira piloto (a Camila), responder o
   questionário, conferir que o Space dela nasce só com os módulos dela
   e que ela não vê os teus dados — e tu vê os dela.

## 7. O que ainda falta construir

- O código do aplicativo em si (Next.js + TypeScript) — a especificação
  está pronta neste repositório; a construção segue as fases do README
  (Fase 0 decisão → Fase 1 fundação → Fase 2 núcleo → Fase 3 integrações
  → Fase 4 migração → Fase 5 piloto → Fase 6 produção).
- O gateway de pagamento (cartão em arquivo, cobrança automática).
- A aprovação do app Meta (revisão da Meta para publicar e ler métricas).
- A migração dos dados do Space atual (exportar CSV/JSON + anexos →
  importar no Supabase → conferir contagens registro a registro).

## 8. Limites honestos

- **Publicar exige app Meta aprovado.** Sem ele, não há publicação
  automatizada legítima — em nenhuma opção.
- **O Space continua sendo a origem** até o externo passar nos testes;
  só depois desliga-se a origem, mantendo um backup exportado.
- **LGPD vale fora do Muse:** contrato e consentimento na abertura,
  registro de aceite, revogação e trilha — guardados no teu banco.
