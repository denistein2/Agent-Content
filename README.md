# Agent Content

Ferramenta da Stein Technology para prestadores de serviço que vendem pelas
redes sociais: organiza os posts, os leads que surgem deles e o caminho até virar cliente.

| | |
|---|---|
| **Estado** | Protótipo funcional: app v1 em `site/app/`, mais a especificação da versão completa em `docs/` |
| **Site** | <https://agentcontent-five.vercel.app> (app em `/app/`, programa piloto em `/pilotos/`) |
| **Responsável** | Denis Stein, Stein Technology |

> Este repositório é público. Não inclua dados de clientes ou leads, preços,
> condições comerciais, credenciais nem estratégia interna.

## O que faz

Fluxo do produto: post → comentário com palavra-chave → conversa no direct →
lead → demonstração → proposta → cliente.

O produto nasceu como protótipo em uma plataforma de terceiros, cujo código não
pode ser exportado. Aqui ele está sendo refeito como código próprio. A
especificação em `docs/` descreve mais do que o app v1 já faz:

| Área | Estado no app v1 |
|---|---|
| Cadastro, login, recuperação de senha e fila de liberação de acesso | Funciona |
| Painel com a semana e o funil | Funciona |
| Agenda e editor de posts (Threads e Instagram) | Parcial: planeja, conta caracteres e copia o texto; não publica nas redes |
| Leads: funil, aviso de lead parado e exportação em CSV | Funciona; não importa listas |
| Clientes, Produtos e Serviços | Funciona |
| Relatórios | Parcial: números digitados à mão |
| Usuários (só o dono) e Configurações | Funciona |
| Avaliador de posts por IA | Planejado. O banco já guarda as notas, mas nada as calcula |
| Publicação e métricas pela Meta, financeiro, campanhas, suporte, carrossel e vídeo no app | Planejado |

"Funciona" quer dizer que a tela e a gravação no banco existem no código. O
fluxo completo de um piloto com conta real ainda não tem teste registrado.

Fora do app, o repositório reúne **skills**: roteiros para agentes de IA sobre
conteúdo, carrossel, vídeo e vendas, alguns com scripts Python.

## Como funciona

```
navegador → site/ (Vercel) → Supabase: Auth + Postgres (schema agent_content, RLS)
```

- **Front:** HTML, CSS e JavaScript puro (módulo ES), sem framework, `package.json` ou build.
- **Banco:** 31 tabelas no schema `agent_content`, todas com RLS. Cada usuário
  acessa os próprios registros; o papel `dono` acessa todos.
- **Cliente do banco:** `@supabase/supabase-js` 2, carregado por CDN.
- **Scripts:** Python; o CI usa a versão 3.13.
- **API:** `docs/api-agent-content.yaml` é uma proposta. Não há servidor implementado.

Next.js, app próprio na Meta, provedor de IA e e-mail transacional fazem parte
da arquitetura-alvo, em [`docs/arquitetura-externa.md`](docs/arquitetura-externa.md).

## Como rodar

Requisito: Python 3. Na raiz do repositório:

```bash
python3 -m http.server 8000 --directory site
```

Abra <http://localhost:8000/>, <http://localhost:8000/pilotos/> ou <http://localhost:8000/app/>.

**Atenção:** mesmo rodando localmente, o app usa o Supabase hospedado definido
em `site/app/app.js`. Para desenvolver, use um projeto Supabase separado:

1. Execute `001_initial_schema.sql` e depois `002_spec_gaps.sql`, de `supabase/migrations/`, no SQL Editor.
2. Exponha o schema `agent_content` nas configurações da API.
3. Troque os valores abaixo em `site/app/app.js` só na sua cópia, sem commitar.
4. Crie o usuário dono como indicado no fim da migração 001.

Não há `.env`. A configuração são duas constantes no código:

| Constante | Para que serve |
|---|---|
| `SUPABASE_URL` | Endereço do projeto Supabase |
| `SUPABASE_KEY` | Chave publicável do projeto. Nunca use aqui a chave `service_role` |

## Testes e deploy

```bash
python3 -I scripts/quality_gate.py --root .
python3 -I -m unittest discover -s skills/carrossel-com-imagens/tests -v   # Pillow e ffmpeg
python3 -I -m unittest discover -s tests/organic -v
python3 -I -m unittest discover -s tests/video -v                          # NumPy, SciPy e ffmpeg
```

- O CI ([`quality-gate.yml`](.github/workflows/quality-gate.yml)) roda só os dois
  primeiros, em pull requests e na `main`.
- O quality gate verifica apenas os arquivos `SKILL.md`. O app e as migrações
  não têm teste automatizado.
- O deploy é na Vercel, com raiz em `site/` e a partir da `main`, conforme
  registro de 09/12/2026.
  As migrações são aplicadas à parte, no Supabase.

## Estrutura de pastas

```
site/                 o que é publicado: landing, pilotos/ e app/
supabase/migrations/  schema, regras e RLS do banco
docs/                 especificação, roadmap, auditorias e handoffs
.agents/skills/       skills de conteúdo, vídeo e vendas
skills/               outras skills, com scripts e testes
scripts/              quality gate e análise de distribuição orgânica
tests/                testes de distribuição orgânica e de vídeo
landing/              versões anteriores das landings, em HTML único
prompts/, cases/, handoffs/   material de apoio e registros
```

## Regras do produto

1. **Nunca inventar métricas.** Campo vazio mostra "—", nunca zero.
2. **Nunca inventar experiência do usuário.** Texto que depende de uma história
   real leva ✋ e só vira Pronto depois de "Confirmado por mim".
3. **Nada publica ou envia sozinho.** Toda ação exige confirmação na tela.
4. **White-label desde a base.** Nome, logo, cores e domínio são configuração
   por cliente. Hoje o app aplica só o nome da marca.
5. **Nomes e @ só na aba Leads.** Resultados e métricas mostram contagens.
6. **Excluir pede confirmação e oferece Desfazer.** O Desfazer ainda não existe no app.
7. **Sem dados de exemplo.** O sistema nasce vazio.

## Limites conhecidos e próximos passos

- Sem o avaliador, o app não consegue marcar um post como Publicado: o banco exige avaliação.
- Em Relatórios, views, curtidas e respostas em branco ainda são gravadas como
  zero, o que contraria a regra 1.
- Publicar nas redes depende de um app aprovado pela Meta. No Threads, a
  conversa no direct continua manual.
- Chamados de suporte dependem do Stein Service Desk; a tela ainda não existe.
- Fases do rebuild: decisão, fundação, núcleo, integrações, migração, piloto e
  produção. O calendário proposto está no [roadmap](docs/roadmap/AC-ROADMAP-2027.md).

## Como contribuir

Leia o [`AGENTS.md`](AGENTS.md) antes de alterar o projeto e registre as mudanças no
[`CHANGELOG.md`](CHANGELOG.md). Abra um pull request; o merge é uma decisão humana.

- [Funcionalidades](docs/funcionalidades.md): todas as abas e regras de negócio
- [Modelo de dados](docs/modelo-de-dados.md): entidades, campos e regras
- [Design tokens](docs/design-tokens.md): cores, tipografia e tom
- [Avaliador de posts](analisador.md): critérios de avaliação
- [Índice de skills](.agents/skills/README.md)
- [Bateria local](.agents/skills/bateria-ci-local/SKILL.md): validação antes do CI
