-- ============================================================================
-- Agent Content — migração 002: o que o prompt do Muse e o Contrato Editorial
-- pedem e a 001 não tinha. Só mexe no schema agent_content.
-- ============================================================================

-- ---------------------------------------------------------------------------
-- 1. Avaliador: guardar motivos, bandeiras, fora-do-nicho e resumo
--    (o contrato §9: evaluatepost devolve notas, motivos, bandeiras,
--    veredito fora-do-nicho e checklist). O termômetro é calculado pelo banco.
-- ---------------------------------------------------------------------------
ALTER TABLE agent_content.posts
  ADD COLUMN eval_reasons jsonb NOT NULL DEFAULT '[]',
  ADD COLUMN eval_flags jsonb NOT NULL DEFAULT '[]',
  ADD COLUMN eval_off_niche boolean,
  ADD COLUMN eval_summary text,
  ADD COLUMN eval_model text,
  ADD COLUMN eval_level text GENERATED ALWAYS AS (
    CASE
      WHEN eval_dist IS NULL OR eval_client IS NULL THEN NULL
      WHEN least(eval_dist, eval_client) < 60 THEN 'ruim'
      WHEN least(eval_dist, eval_client) >= 80 THEN 'excelente'
      ELSE 'bom'
    END) STORED;

-- Versões do post (o corretor automático guarda sempre a melhor versão)
CREATE TABLE agent_content.post_versions (
  id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  user_id uuid NOT NULL REFERENCES agent_content.users(id) ON DELETE CASCADE,
  post_id uuid NOT NULL REFERENCES agent_content.posts(id) ON DELETE CASCADE,
  version_no int NOT NULL,
  source text NOT NULL DEFAULT 'usuario' CHECK (source IN ('usuario','corretor','ia')),
  hook text NOT NULL,
  body text NOT NULL DEFAULT '',
  thread_parts text[] NOT NULL DEFAULT '{}',
  cta text NOT NULL DEFAULT '',
  cta_keyword text,
  eval_dist int,
  eval_client int,
  eval_flags jsonb NOT NULL DEFAULT '[]',
  is_best boolean NOT NULL DEFAULT false,
  created_at timestamptz NOT NULL DEFAULT now(),
  UNIQUE (post_id, version_no)
);
CREATE INDEX post_versions_user_id_idx ON agent_content.post_versions(user_id);
CREATE INDEX post_versions_post_id_idx ON agent_content.post_versions(post_id);

-- ---------------------------------------------------------------------------
-- 2. Regras invioláveis no servidor (não só na tela)
--    - ✋ sem "Confirmado por mim" não vira Pronto nem Publicado
--    - Ruim (ou sem avaliação) não publica nem agenda
--    O servidor (service_role) pode importar histórico do Muse.
-- ---------------------------------------------------------------------------
CREATE FUNCTION agent_content.guard_post_rules()
RETURNS trigger LANGUAGE plpgsql SET search_path = '' AS $$
BEGIN
  IF (SELECT auth.role()) = 'service_role' THEN
    RETURN NEW;
  END IF;
  IF NEW.status IN ('pronto','publicado')
     AND NEW.needs_experience AND NOT NEW.experience_confirmed THEN
    RAISE EXCEPTION 'post com ✋ precisa de "Confirmado por mim" antes de virar %', NEW.status;
  END IF;
  -- (colunas geradas não podem ser lidas em trigger BEFORE: recalcula aqui)
  IF (NEW.status = 'publicado' OR NEW.scheduled)
     AND (NEW.eval_dist IS NULL OR NEW.eval_client IS NULL
          OR least(NEW.eval_dist, NEW.eval_client) < 60) THEN
    RAISE EXCEPTION 'post Ruim ou sem avaliação não publica nem agenda';
  END IF;
  RETURN NEW;
END $$;
CREATE TRIGGER posts_guard_rules BEFORE INSERT OR UPDATE ON agent_content.posts
  FOR EACH ROW EXECUTE FUNCTION agent_content.guard_post_rules();

-- ---------------------------------------------------------------------------
-- 3. Experimentos (post fora do nicho vai para cá, com hipótese e veredito)
-- ---------------------------------------------------------------------------
CREATE TABLE agent_content.experiments (
  id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  user_id uuid NOT NULL REFERENCES agent_content.users(id) ON DELETE CASCADE,
  title text NOT NULL,
  hypothesis text NOT NULL DEFAULT '',
  verdict text,
  status text NOT NULL DEFAULT 'aberto' CHECK (status IN ('aberto','vencedor','descartado')),
  suggestions jsonb NOT NULL DEFAULT '[]',
  created_at timestamptz NOT NULL DEFAULT now(),
  updated_at timestamptz NOT NULL DEFAULT now()
);
CREATE INDEX experiments_user_id_idx ON agent_content.experiments(user_id);
CREATE TRIGGER experiments_set_updated_at BEFORE UPDATE ON agent_content.experiments
  FOR EACH ROW EXECUTE FUNCTION agent_content.set_updated_at();
ALTER TABLE agent_content.posts
  ADD CONSTRAINT posts_experiment_id_fkey FOREIGN KEY (experiment_id)
  REFERENCES agent_content.experiments(id) ON DELETE SET NULL;
CREATE INDEX posts_experiment_id_idx ON agent_content.posts(experiment_id);

-- ---------------------------------------------------------------------------
-- 4. Cadastros (as 7 listas: canais, formatos, pilares, tópicos, categorias
--    de produto, categorias de ticket, origens de lead)
-- ---------------------------------------------------------------------------
CREATE TABLE agent_content.catalog_items (
  id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  user_id uuid NOT NULL REFERENCES agent_content.users(id) ON DELETE CASCADE,
  list_kind text NOT NULL CHECK (list_kind IN (
    'canal','formato','pilar','topico','categoria_produto','categoria_ticket','origem_lead')),
  name text NOT NULL,
  active boolean NOT NULL DEFAULT true,
  position int NOT NULL DEFAULT 0,
  created_at timestamptz NOT NULL DEFAULT now(),
  UNIQUE (user_id, list_kind, name)
);
CREATE INDEX catalog_items_user_kind_idx ON agent_content.catalog_items(user_id, list_kind);

-- ---------------------------------------------------------------------------
-- 5. Sites (gerador de sites a partir de um lead ou cliente)
-- ---------------------------------------------------------------------------
CREATE TABLE agent_content.sites (
  id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  user_id uuid NOT NULL REFERENCES agent_content.users(id) ON DELETE CASCADE,
  lead_id uuid REFERENCES agent_content.leads(id) ON DELETE SET NULL,
  client_id uuid REFERENCES agent_content.clients(id) ON DELETE SET NULL,
  title text NOT NULL DEFAULT '',
  status text NOT NULL DEFAULT 'rascunho' CHECK (status IN ('rascunho','publicado')),
  url text,
  content jsonb NOT NULL DEFAULT '{}',
  created_at timestamptz NOT NULL DEFAULT now(),
  updated_at timestamptz NOT NULL DEFAULT now()
);
CREATE INDEX sites_user_id_idx ON agent_content.sites(user_id);
CREATE INDEX sites_lead_id_idx ON agent_content.sites(lead_id);
CREATE INDEX sites_client_id_idx ON agent_content.sites(client_id);
CREATE TRIGGER sites_set_updated_at BEFORE UPDATE ON agent_content.sites
  FOR EACH ROW EXECUTE FUNCTION agent_content.set_updated_at();

-- ---------------------------------------------------------------------------
-- 6. Integrações. O status fica visível ao usuário; os tokens ficam numa
--    tabela que só o servidor lê (sem política e sem grant para authenticated).
-- ---------------------------------------------------------------------------
CREATE TABLE agent_content.integrations (
  id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  user_id uuid NOT NULL REFERENCES agent_content.users(id) ON DELETE CASCADE,
  provider text NOT NULL CHECK (provider IN ('threads','instagram','facebook','gmail')),
  status text NOT NULL DEFAULT 'desconectado' CHECK (status IN ('desconectado','conectado','expirado','erro')),
  account_handle text,
  connected_at timestamptz,
  expires_at timestamptz,
  last_error text,
  UNIQUE (user_id, provider)
);
CREATE TABLE agent_content.integration_secrets (
  integration_id uuid PRIMARY KEY REFERENCES agent_content.integrations(id) ON DELETE CASCADE,
  access_token text NOT NULL,
  refresh_token text,
  updated_at timestamptz NOT NULL DEFAULT now()
);

-- ---------------------------------------------------------------------------
-- 7. Leads: motivo do descarte e data da última troca de estágio
--    (a fila "Precisa cutucar" conta dias parados no estágio)
-- ---------------------------------------------------------------------------
ALTER TABLE agent_content.leads
  ADD COLUMN discard_reason text,
  ADD COLUMN stage_changed_at timestamptz NOT NULL DEFAULT now();
CREATE FUNCTION agent_content.touch_lead_stage()
RETURNS trigger LANGUAGE plpgsql SET search_path = '' AS $$
BEGIN
  IF NEW.stage IS DISTINCT FROM OLD.stage THEN NEW.stage_changed_at = now(); END IF;
  RETURN NEW;
END $$;
CREATE TRIGGER leads_touch_stage BEFORE UPDATE ON agent_content.leads
  FOR EACH ROW EXECUTE FUNCTION agent_content.touch_lead_stage();
CREATE INDEX leads_stage_changed_at_idx ON agent_content.leads(stage_changed_at);

-- ---------------------------------------------------------------------------
-- 8. Métricas: "Accounts reached" (nunca "reach"), cliques, compartilhamentos
-- ---------------------------------------------------------------------------
ALTER TABLE agent_content.insight_days
  ADD COLUMN accounts_reached int,
  ADD COLUMN link_clicks int;
ALTER TABLE agent_content.insight_posts
  ADD COLUMN accounts_reached int,
  ADD COLUMN shares int,
  ADD COLUMN quotes int;

-- ---------------------------------------------------------------------------
-- 9. LGPD: revogação do aceite
-- ---------------------------------------------------------------------------
ALTER TABLE agent_content.consent_records ADD COLUMN revoked_at timestamptz;

-- ---------------------------------------------------------------------------
-- 10. Plano da conta e trava das 10 vagas de piloto.
--     Cadastro novo entra como 'aguardando'; só o dono libera 'piloto'.
-- ---------------------------------------------------------------------------
ALTER TABLE agent_content.users
  ADD COLUMN plan text NOT NULL DEFAULT 'aguardando'
    CHECK (plan IN ('aguardando','piloto','pago','encerrado')),
  ADD COLUMN pilot_started_at date,
  ADD COLUMN free_until date;

CREATE OR REPLACE FUNCTION agent_content.guard_role()
RETURNS trigger LANGUAGE plpgsql SET search_path = '' AS $$
BEGIN
  IF (SELECT auth.role()) = 'service_role' OR agent_content.is_owner() THEN
    RETURN NEW;
  END IF;
  IF TG_OP = 'INSERT' THEN
    IF NEW.role <> 'cliente' THEN
      RAISE EXCEPTION 'cadastro só pode criar papel cliente';
    END IF;
    IF NEW.plan <> 'aguardando' OR NEW.free_until IS NOT NULL OR NEW.pilot_started_at IS NOT NULL THEN
      RAISE EXCEPTION 'só o dono libera plano e período gratuito';
    END IF;
  END IF;
  IF TG_OP = 'UPDATE' THEN
    IF NEW.role IS DISTINCT FROM OLD.role THEN
      RAISE EXCEPTION 'só o dono troca o papel de um usuário';
    END IF;
    IF NEW.plan IS DISTINCT FROM OLD.plan
       OR NEW.free_until IS DISTINCT FROM OLD.free_until
       OR NEW.pilot_started_at IS DISTINCT FROM OLD.pilot_started_at THEN
      RAISE EXCEPTION 'só o dono libera plano e período gratuito';
    END IF;
  END IF;
  RETURN NEW;
END $$;

CREATE FUNCTION agent_content.guard_pilot_limit()
RETURNS trigger LANGUAGE plpgsql SET search_path = '' AS $$
DECLARE n int;
BEGIN
  IF NEW.plan = 'piloto' AND (TG_OP = 'INSERT' OR OLD.plan IS DISTINCT FROM 'piloto') THEN
    PERFORM pg_advisory_xact_lock(hashtext('agent_content.pilot_limit'));
    SELECT count(*) INTO n FROM agent_content.users WHERE plan = 'piloto' AND id <> NEW.id;
    IF n >= 10 THEN
      RAISE EXCEPTION 'as 10 vagas de piloto já estão ocupadas';
    END IF;
    IF NEW.pilot_started_at IS NULL THEN NEW.pilot_started_at = current_date; END IF;
    IF NEW.free_until IS NULL THEN NEW.free_until = NEW.pilot_started_at + interval '6 months'; END IF;
  END IF;
  RETURN NEW;
END $$;
CREATE TRIGGER users_guard_pilot_limit BEFORE INSERT OR UPDATE ON agent_content.users
  FOR EACH ROW EXECUTE FUNCTION agent_content.guard_pilot_limit();

-- ---------------------------------------------------------------------------
-- RLS e grants das tabelas novas
-- ---------------------------------------------------------------------------
DO $$
DECLARE t text;
BEGIN
  FOREACH t IN ARRAY ARRAY['post_versions','experiments','catalog_items','sites','integrations'] LOOP
    EXECUTE format('ALTER TABLE agent_content.%I ENABLE ROW LEVEL SECURITY', t);
    EXECUTE format(
      'CREATE POLICY %I ON agent_content.%I FOR ALL TO authenticated '
      'USING (user_id = (SELECT auth.uid()) OR (SELECT agent_content.is_owner())) '
      'WITH CHECK (user_id = (SELECT auth.uid()) OR (SELECT agent_content.is_owner()))',
      t || '_tenant', t);
  END LOOP;
END $$;

-- Tokens: RLS ligado, nenhuma política e nenhum grant para authenticated.
ALTER TABLE agent_content.integration_secrets ENABLE ROW LEVEL SECURITY;
REVOKE ALL ON agent_content.integration_secrets FROM authenticated, anon;
GRANT ALL ON agent_content.integration_secrets TO service_role;
