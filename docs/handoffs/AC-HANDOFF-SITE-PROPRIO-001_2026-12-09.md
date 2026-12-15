# AC-HANDOFF-SITE-PROPRIO-001 — Agent Content fora do Muse

- **Data:** 2026-12-09 (15h30, horário de Brasília)
- **Sessão:** https://claude.ai/code/session_01Tg34XrGLD3smvBVjRK9iFc
- **Dono:** Denis Stein (Stein Technology)
- **Destino deste arquivo:** `denistein2/Agent-Content` → `docs/handoffs/` (cópia no Project "AgentContent")

## 1. Missão

Reconstruir o Agent Content como sistema próprio da Stein Technology, fora do Muse: landing, cadastro de clientes e retaguarda. Os pilotos voltariam em 16/12/2026.

**Decisão de Denis em 09/12:** **nenhum piloto entra antes de existir uma versão mínima boa.** A data de 16/12 deixa de ser compromisso; o critério agora é qualidade.

## 2. Estado atual (o que está no ar)

| Peça | Onde | Estado |
|---|---|---|
| Landing de vendas | https://agentcontent-five.vercel.app/ | no ar |
| Página de pilotos v1.2 (termo) | https://agentcontent-five.vercel.app/pilotos/ | no ar |
| App (SPA) | https://agentcontent-five.vercel.app/app/ | no ar; Denis logado como dono |
| Banco | Supabase LeadGen `oczbekngpvutbjwdcwvf` (sa-east-1), schema `agent_content` | 31 tabelas, todas com RLS |
| LeadGen | https://leadgen.steintechnology.com.br | voltou ao ar após renovar o domínio |
| E-mail de autenticação | Resend, domínio `steintechnology.com.br` **Verified** | remetente `…@steintechnology.com.br`, nome "Stein Technology" |

**Repos e HEAD de `main`:**
- `denistein2/Agent-Content` → `8276372` (merge do PR #15)
- `denistein2/LeadGen` → `41b3ce3` (merge do PR #24)

**Vercel:** projeto `agent_content` (root `site`, deploy a partir de `main`); projeto `lead-gen` (deploy a partir de `main`). Time `team_j0Wa1KsBUy2wfAOZG5PpAKX9`.

## 3. Decisões tomadas

1. **Marca:** o nome volta a ser **Stein Technology** (o rebrand "Steintech" foi revertido porque o site é steintechnology.com.br). Site já corrigido no PR #15.
2. **Banco:** schema próprio `agent_content` dentro do Supabase do LeadGen; login compartilhado com o LeadGen (mesma conta, mesma senha).
3. **Isolamento:** RLS por `user_id` + `is_owner()`; papel e plano só mudam no servidor (`guard_role`); máximo 10 pilotos (`guard_pilot_limit`), gratuidade de 6 meses.
4. **Regras de post no servidor (`guard_post_rules`):** post ✋ precisa de confirmação; post Ruim **ou sem avaliação** não pode ir a pronto/publicado/agendado.
5. **Domínio:** `steintechnology.com.br` renovado na Hostinger por 1 ano (vence 23/10/2027). Só o domínio; a hospedagem da Hostinger não foi renovada (o site raiz `steintechnology.com.br` está fora do ar, e tudo roda na Vercel).
6. **E-mail:** Resend com domínio verificado (DKIM, SPF/MX em `send`, DMARC `p=none` na raiz).

## 4. Feito nesta sessão (com prova)

| Item | Prova |
|---|---|
| Migrações `agent_content_001_schema` e `agent_content_002_spec_gaps` | aplicadas no Supabase; 16 + 19 testes de isolamento passaram (pglite) |
| LeadGen: fechadas `solicitacoes_b2b` e `lgpd_logs` | migração `leadgen_close_b2b_and_lgpd_logs` |
| Site (landing, pilotos, app) | PR Agent-Content #13 (merged) |
| Aviso de e-mail já cadastrado + tela "Criar senha nova" | PR Agent-Content #14 (merged) |
| Marca de volta para Stein Technology | PR Agent-Content #15 (merged) |
| LeadGen: recuperação de senha ("Auth session missing!") — rota `/auth/callback`, middleware | PR LeadGen #24 (merged; deploy de produção READY) |
| Denis consegue entrar | login no app às 14:40; painel aberto como dono |
| E-mail sai pelo domínio | Resend "Verified" às 15:11; recuperação às 15:16 sem erro no log do Supabase |
| Primeiro post cadastrado | `agent_content.posts` id `0256788d-…`, status `rascunho`, canal threads |

**`does_not_prove`:**
- Não foi testado o fluxo completo de um **piloto** (cadastro → termo → "liberar piloto" → isolamento de dados) com uma segunda conta real.
- Não foi confirmado visualmente que o e-mail das 15:16 chegou como "Stein Technology" **sem** o aviso vermelho do Gmail.
- O e-mail exato do remetente no SMTP ficou cortado no print (`…la@steintechnology.com.br`).
- Telas de Leads, Clientes, Produtos, Relatórios e Usuários não foram exercitadas por Denis.
- A correção da senha do LeadGen não foi testada ponta a ponta depois do deploy.

## 5. Bloqueios e pontos abertos

1. **Post não chega a "Publicado".** Sem avaliador de IA, todo post fica sem avaliação e o `guard_post_rules` barra publicar. Opções levantadas: liberar publicação sem avaliação (mantendo Ruim e ✋ barrados), autoavaliação manual, ou manter. **Sem decisão.**
2. **Avaliador de IA:** falta escolher o provedor e a chave; deve rodar no servidor (chave em env da Vercel / Edge Function), nunca no navegador.
3. **Supabase Auth → Redirect URLs:** confirmar que estão salvas `https://agentcontent-five.vercel.app/**` e `https://leadgen.steintechnology.com.br/**`.
4. **Não-concorrência:** 24 meses na página de pilotos vs 12 meses no prompt antigo do Muse. Sem decisão.
5. `docs/arquitetura-externa.md` ainda manda rodar o 001 antigo; precisa atualizar.
6. Site raiz `steintechnology.com.br` fora do ar (hospedagem Hostinger vencida). Opção: publicar a landing da Stein Technology na Vercel.
7. **PRs abertos e antigos** (todos de documentação/skills, anteriores a esta sessão):
   - Agent-Content: #1, #2, #3, #4, #5, #6, #7, #8, #9, #10, #11, #12
   - LeadGen: #17 (política HMD-001)

## 6. Próxima ação (ordem combinada com Denis: "por partes")

1. **Fechar os PRs abertos:** auditar um por um (#1–#12 no Agent-Content, #17 no LeadGen) — decidir merge, ajuste ou fechar.
2. **Auditoria do app** (versão mínima boa): rodar cada tela como dono e como piloto de teste; listar bugs; corrigir.
3. Decidir a regra de publicação (item 5.1) e o provedor do avaliador (5.2).
4. Ajustar o visual pelos prints do Muse.
5. Só então: liberar os pilotos.

## 7. Human Gates (só Denis faz)

- Merge de PR.
- Mudanças nas configurações do Supabase Auth (SMTP, Redirect URLs) e na Vercel (proteção de deploy).
- Escrita direta em `auth.users` (o sistema bloqueou alteração de senha por SQL nesta sessão).
- Liberar pilotos e enviar comunicação a eles.

## 8. Sigilo

Nenhuma chave secreta foi gravada no repositório. A chave publicável do Supabase (`sb_publishable_…`) está em `site/app/app.js` por design (protegida por RLS). A tabela `integration_secrets` não tem política nem grant para `authenticated`.
