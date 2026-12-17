-- 003 — Regra nº 1: campo vazio é null ("—"), nunca zero.
-- Não converte zeros antigos: não dá para saber se eram 0 de verdade ou campo vazio.
ALTER TABLE agent_content.insight_days
  ALTER COLUMN views DROP NOT NULL, ALTER COLUMN views DROP DEFAULT,
  ALTER COLUMN likes DROP NOT NULL, ALTER COLUMN likes DROP DEFAULT,
  ALTER COLUMN replies DROP NOT NULL, ALTER COLUMN replies DROP DEFAULT;

ALTER TABLE agent_content.insight_posts
  ALTER COLUMN views DROP NOT NULL, ALTER COLUMN views DROP DEFAULT,
  ALTER COLUMN likes DROP NOT NULL, ALTER COLUMN likes DROP DEFAULT,
  ALTER COLUMN comments DROP NOT NULL, ALTER COLUMN comments DROP DEFAULT,
  ALTER COLUMN reposts DROP NOT NULL, ALTER COLUMN reposts DROP DEFAULT;
