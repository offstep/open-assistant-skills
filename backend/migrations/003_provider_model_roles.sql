CREATE TABLE IF NOT EXISTS provider_model_roles (
  role TEXT PRIMARY KEY CHECK (role IN ('router', 'execution', 'improvement')),
  provider_id UUID NOT NULL REFERENCES providers(id) ON DELETE CASCADE,
  model TEXT NOT NULL,
  updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE INDEX IF NOT EXISTS provider_model_roles_provider_idx
  ON provider_model_roles (provider_id);
