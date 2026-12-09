-- ============================================================================
-- Agent Content — migração 001 (versão para o projeto Supabase do LeadGen)
-- Tudo fica no schema próprio "agent_content". Nada em "public" é criado,
-- alterado ou substituído: as tabelas, funções e políticas do LeadGen
-- continuam intactas.
--
-- Mudanças em relação a supabase/migrations/001_initial_schema.sql do repo:
--  1. Schema próprio (o LeadGen já tem leads, support_tickets, feedbacks e
--     set_updated_at em public; o "IF NOT EXISTS" pularia as tabelas e o
--     RLS seria aplicado nas tabelas do LeadGen).
--  2. products é criada antes de posts e leads (o original falha: posts
--     referencia products antes de ela existir).
--  3. users.id = auth.users.id (no original o id era aleatório por padrão;
--     o RLS só funcionava se o app lembrasse de gravar o id do Auth).
--  4. is_owner() com SECURITY DEFINER e search_path fixo, como o Supabase
--     recomenda para funções usadas em políticas.
--  5. Ninguém se promove a 'dono': no original, a política de users deixava
--     o próprio usuário gravar role = 'dono'. Agora o cadastro só cria
--     'cliente' e só o dono troca papel.
--  6. Grants para o papel authenticated; anon não lê nada.
-- ============================================================================

CREATE SCHEMA IF NOT EXISTS agent_content;

-- ---------------------------------------------------------------------------
-- Enums
-- ---------------------------------------------------------------------------
CREATE TYPE agent_content.post_status AS ENUM ('ideia','rascunho','pronto','publicado','adiado','cancelado');
CREATE TYPE agent_content.lead_stage AS ENUM ('Novo','Comentou','Chamado no PV','Respondeu','Em conversa','Demonstração','Proposta','Cliente','Descartado');
CREATE TYPE agent_content.client_status AS ENUM ('Em implantação','Ativo','Inativo','Piloto');
CREATE TYPE agent_content.product_type AS ENUM ('Produto','Serviço');
CREATE TYPE agent_content.charge_kind AS ENUM ('implementação','mensalidade');
CREATE TYPE agent_content.charge_status AS ENUM ('A receber','Recebido','Vencido');
CREATE TYPE agent_content.ticket_status AS ENUM ('Aberto','Em atendimento','Resolvido');
CREATE TYPE agent_content.ticket_priority AS ENUM ('Baixa','Média','Alta');
CREATE TYPE agent_content.user_role AS ENUM ('dono','equipe','cliente');
CREATE TYPE agent_content.diag_state AS ENUM ('sem_diagnostico','pending','pronto');

-- ---------------------------------------------------------------------------
-- updated_at automático (função própria; não toca em public.set_updated_at)
-- ---------------------------------------------------------------------------
CREATE FUNCTION agent_content.set_updated_at()
RETURNS trigger LANGUAGE plpgsql SET search_path = '' AS $$
BEGIN NEW.updated_at = now(); RETURN NEW; END $$;

-- ---------------------------------------------------------------------------
-- users — quem entra no Agent Content. id = id do Supabase Auth.
-- ---------------------------------------------------------------------------
CREATE TABLE agent_content.users (
  id uuid PRIMARY KEY REFERENCES auth.users(id) ON DELETE CASCADE,
  name text NOT NULL,
  email text UNIQUE NOT NULL,
  role agent_content.user_role NOT NULL DEFAULT 'cliente',
  language text NOT NULL DEFAULT 'pt',
  brand_name text,
  logo_url text,
  primary_color text,
  created_at timestamptz NOT NULL DEFAULT now()
);

-- Dono? Roda com o dono da função, então não entra em recursão no RLS.
CREATE FUNCTION agent_content.is_owner()
RETURNS boolean LANGUAGE sql STABLE SECURITY DEFINER SET search_path = '' AS $$
  SELECT EXISTS (
    SELECT 1 FROM agent_content.users
    WHERE id = (SELECT auth.uid()) AND role = 'dono'
  );
$$;

-- ---------------------------------------------------------------------------
-- products (antes de posts e leads, que apontam para ela)
-- ---------------------------------------------------------------------------
CREATE TABLE agent_content.products (
  id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  user_id uuid NOT NULL REFERENCES agent_content.users(id) ON DELETE CASCADE,
  name text NOT NULL,
  type agent_content.product_type NOT NULL,
  price numeric,
  description text NOT NULL DEFAULT '',
  category text NOT NULL DEFAULT '',
  photo_url text,
  stock_qty int,
  active boolean NOT NULL DEFAULT true,
  created_at timestamptz NOT NULL DEFAULT now(),
  updated_at timestamptz NOT NULL DEFAULT now()
);
CREATE INDEX products_user_id_idx ON agent_content.products(user_id);

-- ---------------------------------------------------------------------------
-- posts
-- ---------------------------------------------------------------------------
CREATE TABLE agent_content.posts (
  id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  user_id uuid NOT NULL REFERENCES agent_content.users(id) ON DELETE CASCADE,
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
  status agent_content.post_status NOT NULL DEFAULT 'ideia',
  status_reason text,
  planned_date date,
  planned_time text,
  scheduled boolean NOT NULL DEFAULT false,
  series text,
  product_id uuid REFERENCES agent_content.products(id) ON DELETE SET NULL,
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
CREATE INDEX posts_user_id_idx ON agent_content.posts(user_id);
CREATE INDEX posts_status_idx ON agent_content.posts(status);
CREATE INDEX posts_planned_date_idx ON agent_content.posts(planned_date);
CREATE INDEX posts_product_id_idx ON agent_content.posts(product_id);

-- ---------------------------------------------------------------------------
-- leads — CRM do Agent Content (separado de public.leads do LeadGen)
-- ---------------------------------------------------------------------------
CREATE TABLE agent_content.leads (
  id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  user_id uuid NOT NULL REFERENCES agent_content.users(id) ON DELETE CASCADE,
  business text NOT NULL,
  person text,
  handle text,
  phone text,
  email text,
  origin text NOT NULL DEFAULT 'Busca local',
  source_post_id uuid REFERENCES agent_content.posts(id) ON DELETE SET NULL,
  stage agent_content.lead_stage NOT NULL DEFAULT 'Novo',
  product_id uuid REFERENCES agent_content.products(id) ON DELETE SET NULL,
  first_contact_date date,
  notes text NOT NULL DEFAULT '',
  diagnostic jsonb,
  diag_state agent_content.diag_state NOT NULL DEFAULT 'sem_diagnostico',
  created_at timestamptz NOT NULL DEFAULT now(),
  updated_at timestamptz NOT NULL DEFAULT now()
);
CREATE INDEX leads_user_id_idx ON agent_content.leads(user_id);
CREATE INDEX leads_stage_idx ON agent_content.leads(stage);
CREATE INDEX leads_phone_idx ON agent_content.leads(phone);
CREATE INDEX leads_source_post_id_idx ON agent_content.leads(source_post_id);
CREATE INDEX leads_product_id_idx ON agent_content.leads(product_id);

-- ---------------------------------------------------------------------------
-- clients
-- ---------------------------------------------------------------------------
CREATE TABLE agent_content.clients (
  id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  user_id uuid REFERENCES agent_content.users(id) ON DELETE SET NULL,
  name text NOT NULL,
  business text,
  whatsapp text,
  email text,
  start_date date,
  status agent_content.client_status NOT NULL DEFAULT 'Em implantação',
  agreed_value numeric,
  free_until date,
  notes text NOT NULL DEFAULT '',
  created_at timestamptz NOT NULL DEFAULT now(),
  updated_at timestamptz NOT NULL DEFAULT now()
);
CREATE INDEX clients_user_id_idx ON agent_content.clients(user_id);
CREATE INDEX clients_status_idx ON agent_content.clients(status);

-- ---------------------------------------------------------------------------
-- charges
-- ---------------------------------------------------------------------------
CREATE TABLE agent_content.charges (
  id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  client_id uuid NOT NULL REFERENCES agent_content.clients(id) ON DELETE CASCADE,
  kind agent_content.charge_kind NOT NULL,
  amount numeric NOT NULL,
  due_date date NOT NULL,
  status agent_content.charge_status NOT NULL DEFAULT 'A receber',
  received_at date,
  created_at timestamptz NOT NULL DEFAULT now()
);
CREATE INDEX charges_client_id_idx ON agent_content.charges(client_id);
CREATE INDEX charges_status_idx ON agent_content.charges(status);

-- ---------------------------------------------------------------------------
-- support_tickets
-- ---------------------------------------------------------------------------
CREATE TABLE agent_content.support_tickets (
  id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  user_id uuid NOT NULL REFERENCES agent_content.users(id) ON DELETE CASCADE,
  title text NOT NULL,
  description text NOT NULL DEFAULT '',
  screenshot_url text,
  category text NOT NULL DEFAULT '',
  priority agent_content.ticket_priority NOT NULL DEFAULT 'Média',
  module text NOT NULL DEFAULT '',
  expected_vs_actual text NOT NULL DEFAULT '',
  contact text NOT NULL DEFAULT '',
  status agent_content.ticket_status NOT NULL DEFAULT 'Aberto',
  history jsonb NOT NULL DEFAULT '[]',
  created_at timestamptz NOT NULL DEFAULT now(),
  updated_at timestamptz NOT NULL DEFAULT now()
);
CREATE INDEX support_tickets_user_id_idx ON agent_content.support_tickets(user_id);
CREATE INDEX support_tickets_status_idx ON agent_content.support_tickets(status);

-- ---------------------------------------------------------------------------
-- feedbacks, aceites, sugestões
-- ---------------------------------------------------------------------------
CREATE TABLE agent_content.feedbacks (
  id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  user_id uuid NOT NULL REFERENCES agent_content.users(id) ON DELETE CASCADE,
  stars int NOT NULL CHECK (stars BETWEEN 1 AND 5),
  text text NOT NULL DEFAULT '',
  name text,
  handle text,
  authorized boolean NOT NULL DEFAULT false,
  created_at timestamptz NOT NULL DEFAULT now()
);
CREATE INDEX feedbacks_user_id_idx ON agent_content.feedbacks(user_id);

CREATE TABLE agent_content.pilot_term_records (
  id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  user_id uuid NOT NULL REFERENCES agent_content.users(id) ON DELETE CASCADE,
  name text NOT NULL,
  accepted_at timestamptz NOT NULL DEFAULT now(),
  term_version text NOT NULL,
  language text NOT NULL DEFAULT 'pt'
);
CREATE INDEX pilot_term_records_user_id_idx ON agent_content.pilot_term_records(user_id);

CREATE TABLE agent_content.consent_records (
  id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  user_id uuid NOT NULL REFERENCES agent_content.users(id) ON DELETE CASCADE,
  name text NOT NULL,
  accepted_at timestamptz NOT NULL DEFAULT now(),
  terms_version text NOT NULL,
  language text NOT NULL DEFAULT 'pt',
  accepted jsonb NOT NULL DEFAULT '{}'
);
CREATE INDEX consent_records_user_id_idx ON agent_content.consent_records(user_id);

CREATE TABLE agent_content.suggestions (
  id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  user_id uuid NOT NULL REFERENCES agent_content.users(id) ON DELETE CASCADE,
  pillar text NOT NULL DEFAULT '',
  hook text NOT NULL,
  cta text NOT NULL DEFAULT '',
  cta_keyword text,
  needs_experience boolean NOT NULL DEFAULT false,
  source text NOT NULL DEFAULT 'manual',
  created_at timestamptz NOT NULL DEFAULT now()
);
CREATE INDEX suggestions_user_id_idx ON agent_content.suggestions(user_id);

-- ---------------------------------------------------------------------------
-- insights (números reais; nunca inventados)
-- ---------------------------------------------------------------------------
CREATE TABLE agent_content.insight_days (
  id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  user_id uuid NOT NULL REFERENCES agent_content.users(id) ON DELETE CASCADE,
  day date NOT NULL,
  channel text NOT NULL DEFAULT 'threads',
  views int NOT NULL DEFAULT 0,
  likes int NOT NULL DEFAULT 0,
  replies int NOT NULL DEFAULT 0,
  followers int,
  bio_link_taps int,
  UNIQUE (user_id, day, channel)
);

CREATE TABLE agent_content.insight_posts (
  id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  user_id uuid NOT NULL REFERENCES agent_content.users(id) ON DELETE CASCADE,
  post_id uuid NOT NULL REFERENCES agent_content.posts(id) ON DELETE CASCADE,
  views int NOT NULL DEFAULT 0,
  likes int NOT NULL DEFAULT 0,
  comments int NOT NULL DEFAULT 0,
  reposts int NOT NULL DEFAULT 0,
  recorded_at timestamptz NOT NULL DEFAULT now()
);
CREATE INDEX insight_posts_user_id_idx ON agent_content.insight_posts(user_id);
CREATE INDEX insight_posts_post_id_idx ON agent_content.insight_posts(post_id);

-- ---------------------------------------------------------------------------
-- comentários e campanhas
-- ---------------------------------------------------------------------------
CREATE TABLE agent_content.comment_items (
  id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  user_id uuid NOT NULL REFERENCES agent_content.users(id) ON DELETE CASCADE,
  post_id uuid REFERENCES agent_content.posts(id) ON DELETE SET NULL,
  author text NOT NULL DEFAULT '',
  text text NOT NULL DEFAULT '',
  suggested_reply text NOT NULL DEFAULT '',
  resolved boolean NOT NULL DEFAULT false,
  created_at timestamptz NOT NULL DEFAULT now()
);
CREATE INDEX comment_items_user_id_idx ON agent_content.comment_items(user_id);
CREATE INDEX comment_items_post_id_idx ON agent_content.comment_items(post_id);

CREATE TABLE agent_content.campaigns (
  id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  user_id uuid NOT NULL REFERENCES agent_content.users(id) ON DELETE CASCADE,
  meta_campaign_id text,
  name text NOT NULL,
  status text NOT NULL DEFAULT '',
  created_at timestamptz NOT NULL DEFAULT now()
);
CREATE INDEX campaigns_user_id_idx ON agent_content.campaigns(user_id);

CREATE TABLE agent_content.campaign_fetches (
  id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  campaign_id uuid NOT NULL REFERENCES agent_content.campaigns(id) ON DELETE CASCADE,
  fetched_at timestamptz NOT NULL DEFAULT now(),
  leads_imported int NOT NULL DEFAULT 0
);
CREATE INDEX campaign_fetches_campaign_id_idx ON agent_content.campaign_fetches(campaign_id);

-- ---------------------------------------------------------------------------
-- Criar: textos, carrosséis/vídeos, jobs de mídia, sugestões de perfil
-- ---------------------------------------------------------------------------
CREATE TABLE agent_content.copy_texts (
  id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  user_id uuid NOT NULL REFERENCES agent_content.users(id) ON DELETE CASCADE,
  kind text NOT NULL DEFAULT '',
  text text NOT NULL DEFAULT '',
  pillar text NOT NULL DEFAULT '',
  created_at timestamptz NOT NULL DEFAULT now()
);
CREATE INDEX copy_texts_user_id_idx ON agent_content.copy_texts(user_id);

CREATE TABLE agent_content.creations (
  id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  user_id uuid NOT NULL REFERENCES agent_content.users(id) ON DELETE CASCADE,
  kind text NOT NULL CHECK (kind IN ('carrossel','video')),
  source_post_id uuid REFERENCES agent_content.posts(id) ON DELETE SET NULL,
  title text NOT NULL DEFAULT '',
  status text NOT NULL DEFAULT 'rascunho',
  created_at timestamptz NOT NULL DEFAULT now()
);
CREATE INDEX creations_user_id_idx ON agent_content.creations(user_id);
CREATE INDEX creations_source_post_id_idx ON agent_content.creations(source_post_id);

CREATE TABLE agent_content.media_jobs (
  id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  user_id uuid NOT NULL REFERENCES agent_content.users(id) ON DELETE CASCADE,
  kind text NOT NULL DEFAULT '',
  status text NOT NULL DEFAULT 'pendente',
  created_at timestamptz NOT NULL DEFAULT now()
);
CREATE INDEX media_jobs_user_id_idx ON agent_content.media_jobs(user_id);

CREATE TABLE agent_content.profile_suggestions (
  id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  user_id uuid NOT NULL REFERENCES agent_content.users(id) ON DELETE CASCADE,
  bio_text text NOT NULL DEFAULT '',
  created_at timestamptz NOT NULL DEFAULT now()
);
CREATE INDEX profile_suggestions_user_id_idx ON agent_content.profile_suggestions(user_id);

-- ---------------------------------------------------------------------------
-- configurações e estado
-- ---------------------------------------------------------------------------
CREATE TABLE agent_content.app_settings (
  id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  user_id uuid NOT NULL UNIQUE REFERENCES agent_content.users(id) ON DELETE CASCADE,
  settings jsonb NOT NULL DEFAULT '{}'
);
CREATE TABLE agent_content.app_state (
  id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  user_id uuid NOT NULL UNIQUE REFERENCES agent_content.users(id) ON DELETE CASCADE,
  state jsonb NOT NULL DEFAULT '{}'
);

-- ---------------------------------------------------------------------------
-- auxiliares
-- ---------------------------------------------------------------------------
CREATE TABLE agent_content.notes (
  id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  user_id uuid NOT NULL REFERENCES agent_content.users(id) ON DELETE CASCADE,
  text text NOT NULL DEFAULT '',
  created_at timestamptz NOT NULL DEFAULT now()
);
CREATE INDEX notes_user_id_idx ON agent_content.notes(user_id);

CREATE TABLE agent_content.hooks (
  id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  user_id uuid NOT NULL REFERENCES agent_content.users(id) ON DELETE CASCADE,
  text text NOT NULL DEFAULT '',
  created_at timestamptz NOT NULL DEFAULT now()
);
CREATE INDEX hooks_user_id_idx ON agent_content.hooks(user_id);

CREATE TABLE agent_content.results (
  id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  user_id uuid NOT NULL REFERENCES agent_content.users(id) ON DELETE CASCADE,
  data jsonb NOT NULL DEFAULT '{}',
  created_at timestamptz NOT NULL DEFAULT now()
);
CREATE INDEX results_user_id_idx ON agent_content.results(user_id);

-- ---------------------------------------------------------------------------
-- updated_at
-- ---------------------------------------------------------------------------
CREATE TRIGGER posts_set_updated_at BEFORE UPDATE ON agent_content.posts
  FOR EACH ROW EXECUTE FUNCTION agent_content.set_updated_at();
CREATE TRIGGER leads_set_updated_at BEFORE UPDATE ON agent_content.leads
  FOR EACH ROW EXECUTE FUNCTION agent_content.set_updated_at();
CREATE TRIGGER clients_set_updated_at BEFORE UPDATE ON agent_content.clients
  FOR EACH ROW EXECUTE FUNCTION agent_content.set_updated_at();
CREATE TRIGGER products_set_updated_at BEFORE UPDATE ON agent_content.products
  FOR EACH ROW EXECUTE FUNCTION agent_content.set_updated_at();
CREATE TRIGGER support_tickets_set_updated_at BEFORE UPDATE ON agent_content.support_tickets
  FOR EACH ROW EXECUTE FUNCTION agent_content.set_updated_at();

-- ---------------------------------------------------------------------------
-- Papel: ninguém vira 'dono' sozinho
-- ---------------------------------------------------------------------------
CREATE FUNCTION agent_content.guard_role()
RETURNS trigger LANGUAGE plpgsql SET search_path = '' AS $$
BEGIN
  -- service_role (servidor) e o dono podem definir qualquer papel.
  IF (SELECT auth.role()) = 'service_role' OR agent_content.is_owner() THEN
    RETURN NEW;
  END IF;
  IF TG_OP = 'INSERT' AND NEW.role <> 'cliente' THEN
    RAISE EXCEPTION 'cadastro só pode criar papel cliente';
  END IF;
  IF TG_OP = 'UPDATE' AND NEW.role IS DISTINCT FROM OLD.role THEN
    RAISE EXCEPTION 'só o dono troca o papel de um usuário';
  END IF;
  RETURN NEW;
END $$;
CREATE TRIGGER users_guard_role BEFORE INSERT OR UPDATE ON agent_content.users
  FOR EACH ROW EXECUTE FUNCTION agent_content.guard_role();

-- ---------------------------------------------------------------------------
-- RLS: cada cliente vê só o que é dele; o dono vê tudo
-- ---------------------------------------------------------------------------
ALTER TABLE agent_content.users ENABLE ROW LEVEL SECURITY;
CREATE POLICY users_self ON agent_content.users FOR ALL TO authenticated
  USING (id = (SELECT auth.uid()) OR (SELECT agent_content.is_owner()))
  WITH CHECK (id = (SELECT auth.uid()) OR (SELECT agent_content.is_owner()));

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
    EXECUTE format('ALTER TABLE agent_content.%I ENABLE ROW LEVEL SECURITY', t);
    EXECUTE format(
      'CREATE POLICY %I ON agent_content.%I FOR ALL TO authenticated '
      'USING (user_id = (SELECT auth.uid()) OR (SELECT agent_content.is_owner())) '
      'WITH CHECK (user_id = (SELECT auth.uid()) OR (SELECT agent_content.is_owner()))',
      t || '_tenant', t);
  END LOOP;
END $$;

ALTER TABLE agent_content.charges ENABLE ROW LEVEL SECURITY;
CREATE POLICY charges_via_client ON agent_content.charges FOR ALL TO authenticated
  USING (EXISTS (SELECT 1 FROM agent_content.clients c WHERE c.id = charges.client_id
                 AND (c.user_id = (SELECT auth.uid()) OR (SELECT agent_content.is_owner()))))
  WITH CHECK (EXISTS (SELECT 1 FROM agent_content.clients c WHERE c.id = charges.client_id
                 AND (c.user_id = (SELECT auth.uid()) OR (SELECT agent_content.is_owner()))));

ALTER TABLE agent_content.campaign_fetches ENABLE ROW LEVEL SECURITY;
CREATE POLICY campaign_fetches_via_campaign ON agent_content.campaign_fetches FOR ALL TO authenticated
  USING (EXISTS (SELECT 1 FROM agent_content.campaigns c WHERE c.id = campaign_fetches.campaign_id
                 AND (c.user_id = (SELECT auth.uid()) OR (SELECT agent_content.is_owner()))))
  WITH CHECK (EXISTS (SELECT 1 FROM agent_content.campaigns c WHERE c.id = campaign_fetches.campaign_id
                 AND (c.user_id = (SELECT auth.uid()) OR (SELECT agent_content.is_owner()))));

-- ---------------------------------------------------------------------------
-- Acesso pela API: só usuário logado (authenticated) e o servidor (service_role)
-- ---------------------------------------------------------------------------
GRANT USAGE ON SCHEMA agent_content TO authenticated, service_role;
GRANT SELECT, INSERT, UPDATE, DELETE ON ALL TABLES IN SCHEMA agent_content TO authenticated;
GRANT ALL ON ALL TABLES IN SCHEMA agent_content TO service_role;
GRANT EXECUTE ON FUNCTION agent_content.is_owner() TO authenticated, service_role;
REVOKE EXECUTE ON FUNCTION agent_content.is_owner() FROM anon, public;
ALTER DEFAULT PRIVILEGES IN SCHEMA agent_content
  GRANT SELECT, INSERT, UPDATE, DELETE ON TABLES TO authenticated;
ALTER DEFAULT PRIVILEGES IN SCHEMA agent_content
  GRANT ALL ON TABLES TO service_role;

-- FIM. Depois de aplicar: em Project Settings → API → Exposed schemas,
-- adicionar "agent_content". Criar o dono com o service_role:
--   insert into agent_content.users (id, name, email, role)
--   values ('<id do auth.users>', 'Denis Stein', '<email>', 'dono');
