CREATE TABLE IF NOT EXISTS improvement_proposals (
  id UUID PRIMARY KEY,
  skill_id TEXT NOT NULL,
  base_version TEXT NOT NULL,
  base_digest CHAR(64) NOT NULL,
  proposed_content TEXT NOT NULL,
  summary TEXT NOT NULL,
  test_plan JSONB NOT NULL DEFAULT '[]'::jsonb,
  model TEXT NOT NULL,
  status TEXT NOT NULL DEFAULT 'proposed'
    CHECK (status IN ('proposed', 'approved_for_export', 'rejected', 'stale')),
  created_by TEXT NOT NULL,
  reviewed_by TEXT,
  review_note TEXT,
  created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
  reviewed_at TIMESTAMPTZ
);

CREATE INDEX IF NOT EXISTS improvement_proposals_skill_idx
  ON improvement_proposals (skill_id, created_at DESC);
CREATE INDEX IF NOT EXISTS improvement_proposals_status_idx
  ON improvement_proposals (status, created_at DESC);
