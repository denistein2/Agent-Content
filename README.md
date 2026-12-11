# Agent Content — código próprio (rebuild)

> **O que é este repositório:** a especificação completa para reconstruir o
> **Agent Content** como código próprio, fora da plataforma onde ele nasceu.
> O produto hoje roda como um aplicativo dentro do Muse; o código dele não
> pode ser exportado de lá. Este repo é a fonte da verdade para a reconstrução:
> quem pegar este README e os documentos em `docs/` consegue reconstruir o
> produto **sem prints de tela**.
>
> **Status:** especificação e landings do rebuild, com ferramentas locais de
> verificação editorial. O código do aplicativo continua como etapa futura
> (ver `docs/funcionalidades.md`).

## O que é o Agent Content

Ferramenta de gestão de conteúdo e vendas para **agências de marketing e
prestadores de serviço que já postam nas redes e vendem no direct (PV)**.

Promessa central (rascunho, validar antes de publicar):

> "Tu posta, o sistema transforma comentário em cliente."

Funil do produto:

```
post → comentário com palavra-chave → chamada no PV (direct)
     → lead → demonstração → proposta → cliente
```

- **Rede principal:** Threads. **Reaproveitamento:** Instagram. Facebook também conectado.
- **Público:** prestadores de serviço que já postam e vendem no PV (foco);
  agências como público secundário.
- **Dono:** Stein Technology (Denis Stein, Porto Alegre/RS).
- **Tom:** "tu", direto, sem clichês de coach. Textos em pt-BR por padrão.

## Preço (decisão comercial — confirmar antes de anunciar)

- Oferta pública decidida em 07/12/2026: **R$ 497/mês após 1 mês grátis**,
  cartão em arquivo, cobrança automática.
- **Pendente de confirmação:** se a cobrança cai no dia 30 (1 mês grátis
  efetivo) ou no dia 60 (2 meses grátis efetivos); e validação comercial com
  Gabriel (PO) e Bruno (VR) antes de liberar.
- **10 pilotos:** 6 meses grátis, com Termo de Piloto assinado.
- **Perfis personalizados / agências:** sob consulta, cada perfil tem o seu preço.

## Arquitetura-alvo

| Peça | Função | Opção de referência |
|---|---|---|
| Domínio próprio | Endereço do sistema. Nem o endereço cita o Muse. | Registro de domínio + DNS gerenciado por ti |
| Hospedagem | Roda site e API, HTTPS, deploy e logs | Vercel ou equivalente |
| Banco de dados | Posts, leads, clientes, tickets, financeiro, usuários, aceites. Isolamento por cliente (tenant) desde o dia 1 | Supabase (Postgres + Storage p/ prints e arquivos) |
| Autenticação e multiusuário | Login, papéis (dono/agência, equipe, cliente), recuperação de senha, permissões por módulo | Supabase Auth + RLS por linha |
| App Meta próprio | Conectar Threads e Instagram, ler métricas e publicar com confirmação | App próprio no Meta for Developers, com revisão da Meta |
| Provedor de IA | Sugestões de post, avaliador pré-post, rascunhos de resposta, resumos | API de IA contratada, chave própria, custo por uso |
| E-mail transacional | Aceites (contrato/LGPD), avisos de ticket, relatórios, recuperação de senha | Serviço transacional com domínio autenticado (SPF/DKIM) |

Como as peças conversam: o usuário entra pelo domínio, faz login e vê só os
módulos liberados. O site fala com a API; a API fala com Supabase, Meta e
provedor de IA. **Publicar continua exigindo confirmação na tela** — o
sistema prepara, a pessoa aprova, só então a API publica. Relatórios e
métricas vêm das APIs oficiais; número que a API não entrega aparece como
indisponível, nunca inventado.

**White-label desde a base:** nome, logo, cores e domínio são configuração por
cliente, não código fixo. O mesmo sistema é "da Stein" para um cliente e "do
cliente" para outro.

## Stack de referência

- **Next.js (App Router) + TypeScript** — front + API routes.
- **Supabase** — Postgres, Auth, Storage, RLS (isolamento por tenant).
- **Vercel** — hospedagem e deploy.
- **Meta Graph API** — Threads e Instagram (publicação + métricas).
- **Provedor de IA** — chave própria (sugestões, avaliador, corretor).
- **E-mail transacional** — domínio autenticado.

## Estrutura de pastas (sugerida)

```
agent-content/
├── README.md
├── CHANGELOG.md
├── docs/
│   ├── modelo-de-dados.md      # entidades, campos e regras
│   ├── funcionalidades.md      # todas as abas e regras de negócio
│   └── design-tokens.md        # cores, tipografia e tom
├── landing/                     # landings exportadas em HTML único
│   ├── landing-vendas.html
│   └── pilotos.html
├── app/                         # rotas Next.js (uma por aba/grupo)
│   ├── agenda/
│   ├── leads/
│   ├── clientes/
│   ├── financeiro/
│   ├── relatorios/
│   ├── suporte/
│   └── ajustes/
├── components/                  # editor de posts, termômetro, funil, etc.
├── lib/
│   ├── supabase.ts              # cliente + RLS
│   ├── meta.ts                  # Threads/Instagram (publicar, métricas)
│   ├── ai.ts                    # provedor de IA (sugestões, avaliador)
│   └── evaluator.ts             # avaliador + termômetro + trava
└── supabase/
    └── migrations/              # uma migration por entidade
```

## Como rodar (quando o código existir)

```bash
npm install
cp .env.example .env.local   # preencher: SUPABASE_URL, SUPABASE_ANON_KEY,
                             # SUPABASE_SERVICE_ROLE_KEY, META_APP_ID,
                             # META_APP_SECRET, AI_API_KEY, EMAIL_API_KEY
npx supabase db push
npm run dev                  # http://localhost:3000
```

## Regras invioláveis do produto

1. **Nunca inventar métricas.** Campo vazio mostra "—", nunca zero. Cálculos
   usam só números digitados ou vindos da API real.
2. **Nunca inventar experiência do usuário.** Texto que depende de uma
   história real leva ✋ e só vira Pronto depois de "Confirmado por mim".
3. **Nada publica ou envia sozinho.** Todo post, agendamento, resposta e
   mensagem exige confirmação do usuário na tela.
4. **O cliente nunca vê "Muse".** Nada de Muse no texto, nos botões e nem no
   endereço. White-label desde a base.
5. **Nomes/@ só na aba Leads.** Resultados e métricas mostram só contagens.
6. **Excluir pede confirmação e oferece Desfazer.** Tudo persiste entre visitas.
7. **Dados de exemplo não existem.** O sistema nasce vazio; nada de números
   ou posts fictícios.

## Fases do rebuild (ordem)

1. **Fase 0 — Decisão:** aprovar escopo mínimo, marca e domínio.
2. **Fase 1 — Fundação:** domínio, hospedagem, Supabase, login multiusuário,
   white-label básico.
3. **Fase 2 — Núcleo:** posts, leads, clientes e financeiro, com permissões.
4. **Fase 3 — Integrações:** app Meta, IA, e-mail, suporte, relatórios/PDF.
5. **Fase 4 — Migração:** importar e conferir os dados; rodar em paralelo.
6. **Fase 5 — Piloto:** um cliente real (ou o próprio dono) só no externo.
7. **Fase 6 — Produção:** abrir para os demais e desligar a origem.

## Cliente que já tem site (só depois do sistema externo pronto)

- **A — Iframe/widget:** uma área do sistema dentro do site dele. Menor esforço.
- **B — White-label no domínio/subdomínio dele (recomendado):** o sistema
  inteiro com a marca dele; hospedagem continua tua.
- **C — Integração por API:** o sistema dele chama tua API (leads, tickets,
  relatórios). Exige alguém técnico do lado dele.
- **D — Entrega completa:** ele hospeda tudo. Maior esforço; vira venda de
  projeto + licença, não mensalidade.

## Limites honestos

- **Publicar exige app Meta aprovado.** Sem ele, não há publicação
  automatizada legítima — em nenhuma opção.
- **Threads não tem API de DM.** Automação de comentário → DM só existe no
  Instagram (resposta privada oficial: 1 por comentário, em até 7 dias; não
  abre a janela de 24h). No Threads é resposta pública + DM manual.
- **LGPD vale fora do Muse:** contrato e consentimento na abertura, registro
  de aceite, revogação e trilha — guardados no teu banco.
- **Suporte precisa de destino real:** tickets caem no Stein Service Desk
  (SSD) quando ativo; até lá, ficam como "Aguardando SSD" — nunca numa promessa.

## Documentação

- `docs/modelo-de-dados.md` — entidades, campos e regras.
- `docs/funcionalidades.md` — todas as abas e regras de negócio.
- `docs/design-tokens.md` — cores, tipografia e tom.
- [Entrega editorial diária](skills/editorial-recovery/SKILL.md) — radar, revisão e custódia verificável.
- `CHANGELOG.md` — histórico datado de mudanças.
- `docs/roadmap/AC-ROADMAP-2027.md` — roadmap dos 7 pilares até dez/2027.
- `landing/` — landings de vendas e de pilotos em HTML único.

## Backlog conhecido (07/12/2026)

- Integrar LinkedIn, TikTok, X e YouTube/Shorts (hoje só Threads/Instagram/
  Facebook publicam direto; X é pago; YouTube é o mais viável via Data API).
- Vídeo: importar carrossel/vídeo (Drive, Gmail, upload) + botão
  compartilhar/baixar — hoje só aceita link de referência.
- Central de Tickets: espelho de tickets de todos os produtos Stein;
  depende do SSD ativo.
