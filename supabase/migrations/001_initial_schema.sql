-- ============================================================================
-- Agent Content — migração inicial do banco de dados (Supabase / Postgres)
-- Arquivo: supabase/migrations/001_initial_schema.sql
-- Fonte da verdade: docs/modelo-de-dados.md
-- Modelo: UM banco só (o da Stein), multi-tenant. Cada cliente vê só os
-- dados dele (user_id = auth.uid()); o dono (role = 'dono') vê tudo.
-- Não criar um banco por cliente: um banco por cliente vira uma manutenção
-- por cliente (migrations, backups, custo, operação). O isolamento é por
-- linha (RLS), não por banco.
-- Como aplicar: no projeto Supabase, SQL Editor -> colar este arquivo ->
-- Run. Ou: npx supabase db push (com o arquivo nesta pasta).
-- ============================================================================

-- ---------------------------------------------------------------------------
-- Enums
-- ---------------------------------------------------------------------------
DO $$ BEGIN
  CREATE TYPE post_status AS ENUM ('ideia','rascunho','pronto','publicado','adiado','cancelado');
EXCEPTION WHEN duplicate_object THEN NULL; END $$;

DO $$ BEGIN
  CREATE TYPE lead_stage AS ENUM ('Novo','Comentou','Chamado no PV','Respondeu','Em conversa','Demonstração','Proposta','Cliente','Descartado');
EXCEPTION WHEN duplicate_object THEN NULL; END $$;

DO $$ BEGIN
  CREATE TYPE client_status AS ENUM ('Em implantação','Ativo','Inativo','Piloto');
EXCEPTION WHEN duplicate_object THEN NULL; END $$;

DO $$ BEGIN
  CREATE TYPE product_type AS ENUM ('Produto','Serviço');
EXCEPTION WHEN duplicate_object THEN NULL; END $$;

DO $$ BEGIN
  CREATE TYPE charge_kind AS ENUM ('implementação','mensalidade');
EXCEPTION WHEN duplicate_object THEN NULL; END $$;

DO $$ BEGIN
  CREATE TYPE charge_status AS ENUM ('A receber','Recebido','Vencido');
EXCEPTION WHEN duplicate_object THEN NULL; END $$;

DO $$ BEGIN
  CREATE TYPE ticket_status AS ENUM ('Aberto','Em atendimento','Resolvido');
EXCEPTION WHEN duplicate_object THEN NULL; END $$;

DO $$ BEGIN
  CREATE TYPE ticket_priority AS ENUM ('Baixa','Média','Alta');
EXCEPTION WHEN duplicate_object THEN NULL; END $$;

DO $$ BEGIN
  CREATE TYPE user_role AS ENUM ('dono','equipe','cliente');
EXCEPTION WHEN duplicate_object THEN NULL; END $$;

DO $$ BEGIN
  CREATE TYPE diag_state AS ENUM ('sem_diagnostico','pending','pronto');
EXCEPTION WHEN duplicate_object THEN NULL; END $$;

-- ---------------------------------------------------------------------------
-- Função: carimba updated_at automaticamente
-- ---------------------------------------------------------------------------
CREATE OR REPLACE FUNCTION set_updated_at()
RETURNS trigger LANGUAGE plpgsql AS $$
BEGIN NEW.updated_at = now(); RETURN NEW; END $$;

-- ---------------------------------------------------------------------------
-- users — quem entra na plataforma (dono, equipe, cliente/piloto)
-- A conta é criada aqui, no cadastro (e-mail + senha via Supabase Auth).
-- O id do usuário é o tenant: tudo o mais aponta para user_id.
-- ---------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS users (
  id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  name text NOT NULL,
  email text UNIQUE NOT NULL,
  role user_role NOT NULL DEFAULT 'cliente',
  language text NOT NULL DEFAULT 'pt',
  brand_name text,
  logo_url text,
  primary_color text,
  created_at timestamptz NOT NULL DEFAULT now()
);

-- ---------------------------------------------------------------------------
-- posts — posts planejados / rascunhos / prontos / publicados
-- ---------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS posts (
  id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  user_id uuid NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  channel text NOT NULL CHECK (channel IN ('threads','instagram')),
  title text NOT NULL,
  hook text NOT NULL,
  hook_variations text[] NOT NULL DEFAULT '{}',
  body text NOT NULL DEFAULT '',
  thread_parts text[] NOT NULL DEFAULT '{}',
  cta text NOT NULL DEFAULT '',
  cta_keyword text,
  pillar text NOT NULL,
  topic text,
  format text NOT NULL DEFAULT 'Texto curto',
  status post_status NOT NULL DEFAULT 'ideia',
  status_reason text,
  planned_date date,
  planned_time text,
  scheduled boolean NOT NULL DEFAULT false,
  series text,
  product_id uuid REFERENCES products(id) ON DELETE SET NULL,
  needs_experience boolean NOT NULL DEFAULT false,
  experience_confirmed boolean NOT NULL DEFAULT false,
  origin text NOT NULL DEFAULT 'manual',
  notes text NOT NULL DEFAULT '',
  eval_dist int,
  eval_client int,
  eval_checks jsonb NOT NULL DEFAULT '[]',
  eval_at timestamptz,
  published_at timestamptz,
  published_link text,
  threads_post_id text,
  experiment_id uuid,
  is_winner boolean NOT NULL DEFAULT false,
  is_test boolean NOT NULL DEFAULT false,
  created_at timestamptz NOT NULL DEFAULT now(),
  updated_at timestamptz NOT NULL DEFAULT now()
);
CREATE INDEX IF NOT EXISTS posts_user_id_idx ON posts(user_id);
CREATE INDEX IF NOT EXISTS posts_status_idx ON posts(status);
CREATE INDEX IF NOT EXISTS posts_planned_date_idx ON posts(planned_date);

-- ---------------------------------------------------------------------------
-- leads — CRM. Nomes/@ ficam SÓ aqui; o resto do sistema mostra contagens.
-- ---------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS leads (
  id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  user_id uuid NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  business text NOT NULL,
  person text,
  handle text,
  phone text,
  email text,
  origin text NOT NULL DEFAULT 'Busca local',
  source_post_id uuid REFERENCES posts(id) ON DELETE SET NULL,
  stage lead_stage NOT NULL DEFAULT 'Novo',
  product_id uuid REFERENCES products(id) ON DELETE SET NULL,
  first_contact_date date,
  notes text NOT NULL DEFAULT '',
  diagnostic jsonb,
  diag_state diag_state NOT NULL DEFAULT 'sem_diagnostico',
  created_at timestamptz NOT NULL DEFAULT now(),
  updated_at timestamptz NOT NULL DEFAULT now()
);
CREATE INDEX IF NOT EXISTS leads_user_id_idx ON leads(user_id);
CREATE INDEX IF NOT EXISTS leads_stage_idx ON leads(stage);
CREATE INDEX IF NOT EXISTS leads_phone_idx ON leads(phone);

-- ---------------------------------------------------------------------------
-- clients — clientes e pilotos (lead que chega a Cliente cria um aqui)
-- ---------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS clients (
  id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  user_id uuid REFERENCES users(id) ON DELETE SET NULL,
  name text NOT NULL,
  business text,
  whatsapp text,
  email text,
  start_date date,
  status client_status NOT NULL DEFAULT 'Em implantação',
  agreed_value numeric,
  free_until date,
  notes text NOT NULL DEFAULT '',
  created_at timestamptz NOT NULL DEFAULT now(),
  updated_at timestamptz NOT NULL DEFAULT now()
);
CREATE INDEX IF NOT EXISTS clients_user_id_idx ON clients(user_id);
CREATE INDEX IF NOT EXISTS clients_status_idx ON clients(status);

-- ---------------------------------------------------------------------------
-- products — catálogo de produtos e serviços
-- ---------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS products (
  id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  user_id uuid NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  name text NOT NULL,
  type product_type NOT NULL,
  price numeric,
  description text NOT NULL DEFAULT '',
  category text NOT NULL DEFAULT '',
  photo_url text,
  stock_qty int,
  active boolean NOT NULL DEFAULT true,
  created_at timestamptz NOT NULL DEFAULT now(),
  updated_at timestamptz NOT NULL DEFAULT now()
);
CREATE INDEX IF NOT EXISTS products_user_id_idx ON products(user_id);

-- ---------------------------------------------------------------------------
-- charges — financeiro (implementação única ou mensalidade)
-- Sem valor registrado, não há cobrança. Totais usam só valores registrados.
-- ---------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS charges (
  id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  client_id uuid NOT NULL REFERENCES clients(id) ON DELETE CASCADE,
  kind charge_kind NOT NULL,
  amount numeric NOT NULL,
  due_date date NOT NULL,
  status charge_status NOT NULL DEFAULT 'A receber',
  received_at date,
  created_at timestamptz NOT NULL DEFAULT now()
);
CREATE INDEX IF NOT EXISTS charges_client_id_idx ON charges(client_id);
CREATE INDEX IF NOT EXISTS charges_status_idx ON charges(status);

-- ---------------------------------------------------------------------------
-- support_tickets — suporte. Enquanto o SSD não está ativo: "Aguardando SSD".
-- ---------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS support_tickets (
  id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  user_id uuid NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  title text NOT NULL,
  description text NOT NULL DEFAULT '',
  screenshot_url text,
  category text NOT NULL DEFAULT '',
  priority ticket_priority NOT NULL DEFAULT 'Média',
  module text NOT NULL DEFAULT '',
  expected_vs_actual text NOT NULL DEFAULT '',
  contact text NOT NULL DEFAULT '',
  status ticket_status NOT NULL DEFAULT 'Aberto',
  history jsonb NOT NULL DEFAULT '[]',
  created_at timestamptz NOT NULL DEFAULT now(),
  updated_at timestamptz NOT NULL DEFAULT now()
);
CREATE INDEX IF NOT EXISTS support_tickets_user_id_idx ON support_tickets(user_id);
CREATE INDEX IF NOT EXISTS support_tickets_status_idx ON support_tickets(status);

-- ---------------------------------------------------------------------------
-- feedbacks — avaliação 1-5 + depoimento (só usa com autorização)
-- ---------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS feedbacks (
  id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  user_id uuid NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  stars int NOT NULL CHECK (stars BETWEEN 1 AND 5),
  text text NOT NULL DEFAULT '',
  name text,
  handle text,
  authorized boolean NOT NULL DEFAULT false,
  created_at timestamptz NOT NULL DEFAULT now()
);

-- ---------------------------------------------------------------------------
-- pilot_term_records — aceite do Termo de Piloto
-- ---------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS pilot_term_records (
  id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  user_id uuid NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  name text NOT NULL,
  accepted_at timestamptz NOT NULL DEFAULT now(),
  term_version text NOT NULL,
  language text NOT NULL DEFAULT 'pt'
);

-- ---------------------------------------------------------------------------
-- consent_records — aceite de contrato / LGPD
-- ---------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS consent_records (
  id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  user_id uuid NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  name text NOT NULL,
  accepted_at timestamptz NOT NULL DEFAULT now(),
  terms_version text NOT NULL,
  language text NOT NULL DEFAULT 'pt',
  accepted jsonb NOT NULL DEFAULT '{}'
);

-- ---------------------------------------------------------------------------
-- suggestions — ideias de post (da IA ou digitadas)
-- ---------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS suggestions (
  id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  user_id uuid NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  pillar text NOT NULL DEFAULT '',
  hook text NOT NULL,
  cta text NOT NULL DEFAULT '',
  cta_keyword text,
  needs_experience boolean NOT NULL DEFAULT false,
  source text NOT NULL DEFAULT 'manual',
  created_at timestamptz NOT NULL DEFAULT now()
);

-- ---------------------------------------------------------------------------
-- insights — métricas reais (nunca inventar; indisponível mostra "—")
-- ---------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS insight_days (
  id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  user_id uuid NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  day date NOT NULL,
  channel text NOT NULL DEFAULT 'threads',
  views int NOT NULL DEFAULT 0,
  likes int NOT NULL DEFAULT 0,
  replies int NOT NULL DEFAULT 0,
  followers int,
  bio_link_taps int,
  UNIQUE (user_id, day, channel)
);
CREATE TABLE IF NOT EXISTS insight_posts (
  id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  user_id uuid NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  post_id uuid NOT NULL REFERENCES posts(id) ON DELETE CASCADE,
  views int NOT NULL DEFAULT 0,
  likes int NOT NULL DEFAULT 0,
  comments int NOT NULL DEFAULT 0,
  reposts int NOT NULL DEFAULT 0,
  recorded_at timestamptz NOT NULL DEFAULT now()
);

-- ---------------------------------------------------------------------------
-- comment_items — comentários precisando de resposta
-- ---------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS comment_items (
  id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  user_id uuid NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  post_id uuid REFERENCES posts(id) ON DELETE SET NULL,
  author text NOT NULL DEFAULT '',
  text text NOT NULL DEFAULT '',
  suggested_reply text NOT NULL DEFAULT '',
  resolved boolean NOT NULL DEFAULT false,
  created_at timestamptz NOT NULL DEFAULT now()
);

-- ---------------------------------------------------------------------------
-- campaigns — campanhas do Meta Business Manager + importação de leads
-- ---------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS campaigns (
  id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  user_id uuid NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  meta_campaign_id text,
  name text NOT NULL,
  status text NOT NULL DEFAULT '',
  created_at timestamptz NOT NULL DEFAULT now()
);
CREATE TABLE IF NOT EXISTS campaign_fetches (
  id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  campaign_id uuid NOT NULL REFERENCES campaigns(id) ON DELETE CASCADE,
  fetched_at timestamptz NOT NULL DEFAULT now(),
  leads_imported int NOT NULL DEFAULT 0
);

-- ---------------------------------------------------------------------------
-- copy_texts, creations, media_jobs, profile_suggestions — Criar
-- ---------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS copy_texts (
  id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  user_id uuid NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  kind text NOT NULL DEFAULT '',
  text text NOT NULL DEFAULT '',
  pillar text NOT NULL DEFAULT '',
  created_at timestamptz NOT NULL DEFAULT now()
);
CREATE TABLE IF NOT EXISTS creations (
  id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  user_id uuid NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  kind text NOT NULL CHECK (kind IN ('carrossel','video')),
  source_post_id uuid REFERENCES posts(id) ON DELETE SET NULL,
  title text NOT NULL DEFAULT '',
  status text NOT NULL DEFAULT 'rascunho',
  created_at timestamptz NOT NULL DEFAULT now()
);
CREATE TABLE IF NOT EXISTS media_jobs (
  id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  user_id uuid NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  kind text NOT NULL DEFAULT '',
  status text NOT NULL DEFAULT 'pendente',
  created_at timestamptz NOT NULL DEFAULT now()
);
CREATE TABLE IF NOT EXISTS profile_suggestions (
  id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  user_id uuid NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  bio_text text NOT NULL DEFAULT '',
  created_at timestamptz NOT NULL DEFAULT now()
);

-- ---------------------------------------------------------------------------
-- app_settings / app_state — configurações globais e estado do app
-- ---------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS app_settings (
  id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  user_id uuid NOT NULL UNIQUE REFERENCES users(id) ON DELETE CASCADE,
  settings jsonb NOT NULL DEFAULT '{}'
);
CREATE TABLE IF NOT EXISTS app_state (
  id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  user_id uuid NOT NULL UNIQUE REFERENCES users(id) ON DELETE CASCADE,
  state jsonb NOT NULL DEFAULT '{}'
);

-- ---------------------------------------------------------------------------
-- Auxiliares (notes, hooks, results)
-- ---------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS notes (
  id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  user_id uuid NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  text text NOT NULL DEFAULT '',
  created_at timestamptz NOT NULL DEFAULT now()
);
CREATE TABLE IF NOT EXISTS hooks (
  id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  user_id uuid NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  text text NOT NULL DEFAULT '',
  created_at timestamptz NOT NULL DEFAULT now()
);
CREATE TABLE IF NOT EXISTS results (
  id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  user_id uuid NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  data jsonb NOT NULL DEFAULT '{}',
  created_at timestamptz NOT NULL DEFAULT now()
);

-- ---------------------------------------------------------------------------
-- Triggers de updated_at
-- ---------------------------------------------------------------------------
DROP TRIGGER IF EXISTS posts_set_updated_at ON posts;
CREATE TRIGGER posts_set_updated_at BEFORE UPDATE ON posts
  FOR EACH ROW EXECUTE FUNCTION set_updated_at();
DROP TRIGGER IF EXISTS leads_set_updated_at ON leads;
CREATE TRIGGER leads_set_updated_at BEFORE UPDATE ON leads
  FOR EACH ROW EXECUTE FUNCTION set_updated_at();
DROP TRIGGER IF EXISTS clients_set_updated_at ON clients;
CREATE TRIGGER clients_set_updated_at BEFORE UPDATE ON clients
  FOR EACH ROW EXECUTE FUNCTION set_updated_at();
DROP TRIGGER IF EXISTS products_set_updated_at ON products;
CREATE TRIGGER products_set_updated_at BEFORE UPDATE ON products
  FOR EACH ROW EXECUTE FUNCTION set_updated_at();
DROP TRIGGER IF EXISTS support_tickets_set_updated_at ON support_tickets;
CREATE TRIGGER support_tickets_set_updated_at BEFORE UPDATE ON support_tickets
  FOR EACH ROW EXECUTE FUNCTION set_updated_at();

-- ---------------------------------------------------------------------------
-- RLS — isolamento por cliente (tenant) desde o dia 1
-- Regra: o dono (role = 'dono') vê tudo; os demais só veem user_id = auth.uid().
-- As tabelas sem user_id direto (charges) herdam o acesso via clients.
-- Ativar RLS em todas as tabelas e criar as políticas abaixo.
-- ---------------------------------------------------------------------------
ALTER TABLE users ENABLE ROW LEVEL SECURITY;
ALTER TABLE posts ENABLE ROW LEVEL SECURITY;
ALTER TABLE leads ENABLE ROW LEVEL SECURITY;
ALTER TABLE clients ENABLE ROW LEVEL SECURITY;
ALTER TABLE products ENABLE ROW LEVEL SECURITY;
ALTER TABLE charges ENABLE ROW LEVEL SECURITY;
ALTER TABLE support_tickets ENABLE ROW LEVEL SECURITY;
ALTER TABLE feedbacks ENABLE ROW LEVEL SECURITY;
ALTER TABLE pilot_term_records ENABLE ROW LEVEL SECURITY;
ALTER TABLE consent_records ENABLE ROW LEVEL SECURITY;
ALTER TABLE suggestions ENABLE ROW LEVEL SECURITY;
ALTER TABLE insight_days ENABLE ROW LEVEL SECURITY;
ALTER TABLE insight_posts ENABLE ROW LEVEL SECURITY;
ALTER TABLE comment_items ENABLE ROW LEVEL SECURITY;
ALTER TABLE campaigns ENABLE ROW LEVEL SECURITY;
ALTER TABLE campaign_fetches ENABLE ROW LEVEL SECURITY;
ALTER TABLE copy_texts ENABLE ROW LEVEL SECURITY;
ALTER TABLE creations ENABLE ROW LEVEL SECURITY;
ALTER TABLE media_jobs ENABLE ROW LEVEL SECURITY;
ALTER TABLE profile_suggestions ENABLE ROW LEVEL SECURITY;
ALTER TABLE app_settings ENABLE ROW LEVEL SECURITY;
ALTER TABLE app_state ENABLE ROW LEVEL SECURITY;
ALTER TABLE notes ENABLE ROW LEVEL SECURITY;
ALTER TABLE hooks ENABLE ROW LEVEL SECURITY;
ALTER TABLE results ENABLE ROW LEVEL SECURITY;

-- Helper: verdadeiro quando quem chama é o dono.
CREATE OR REPLACE FUNCTION is_owner()
RETURNS boolean LANGUAGE sql STABLE AS $$
  SELECT EXISTS (SELECT 1 FROM users WHERE id = auth.uid() AND role = 'dono');
$$;

-- Política padrão para tabelas com user_id (ler, inserir, atualizar, excluir).
-- Uma política por operação por tabela, com o mesmo padrão:
--   (auth.uid() = user_id) OR is_owner()
-- Exemplo aplicado a posts; repetir o bloco para cada tabela com user_id.
DO $$
DECLARE t text;
BEGIN
  FOREACH t IN ARRAY ARRAY[
    'posts','leads','clients','products','support_tickets','feedbacks',
    'pilot_term_records','consent_records','suggestions','insight_days',
    'insight_posts','comment_items','campaigns','copy_texts','creations',
    'media_jobs','profile_suggestions','app_settings','app_state',
    'notes','hooks','results'
  ] LOOP
    EXECUTE format('DROP POLICY IF EXISTS %I_tenant ON %I', t, t);
    EXECUTE format(
      'CREATE POLICY %I_tenant ON %I FOR ALL USING (auth.uid() = user_id OR is_owner()) WITH CHECK (auth.uid() = user_id OR is_owner())',
      t, t);
  END LOOP;
END $$;

-- users: cada um lê o próprio registro; o dono lê todos.
DROP POLICY IF EXISTS users_self ON users;
CREATE POLICY users_self ON users FOR ALL
  USING (auth.uid() = id OR is_owner())
  WITH CHECK (auth.uid() = id OR is_owner());

-- charges: acesso via clients (o cliente da cobrança).
DROP POLICY IF EXISTS charges_via_client ON charges;
CREATE POLICY charges_via_client ON charges FOR ALL
  USING (EXISTS (SELECT 1 FROM clients c WHERE c.id = charges.client_id AND (c.user_id = auth.uid() OR is_owner())))
  WITH CHECK (EXISTS (SELECT 1 FROM clients c WHERE c.id = charges.client_id AND (c.user_id = auth.uid() OR is_owner())));

-- campaign_fetches: acesso via campaigns.
DROP POLICY IF EXISTS campaign_fetches_via_campaign ON campaign_fetches;
CREATE POLICY campaign_fetches_via_campaign ON campaign_fetches FOR ALL
  USING (EXISTS (SELECT 1 FROM campaigns c WHERE c.id = campaign_fetches.campaign_id AND (c.user_id = auth.uid() OR is_owner())))
  WITH CHECK (EXISTS (SELECT 1 FROM campaigns c WHERE c.id = campaign_fetches.campaign_id AND (c.user_id = auth.uid() OR is_owner())));

-- FIM DA MIGRAÇÃO 001
-- Próximos passos: criar o projeto Supabase, aplicar este arquivo, criar o
-- usuário dono (role = 'dono') e configurar as variáveis no deploy (ver
-- docs/arquitetura-externa.md).
