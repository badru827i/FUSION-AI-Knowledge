PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS entities (
  id TEXT PRIMARY KEY,
  label TEXT NOT NULL,
  entity_type TEXT NOT NULL,
  description TEXT,
  created_at INTEGER NOT NULL,
  updated_at INTEGER NOT NULL
);

CREATE TABLE IF NOT EXISTS facts (
  id TEXT PRIMARY KEY,
  subject_entity_id TEXT,
  predicate TEXT NOT NULL,
  object_value TEXT NOT NULL,
  object_entity_id TEXT,
  confidence REAL NOT NULL DEFAULT 0.5 CHECK(confidence >= 0 AND confidence <= 1),
  status TEXT NOT NULL DEFAULT 'candidate',
  source_uri TEXT,
  source_title TEXT,
  captured_at INTEGER NOT NULL,
  valid_from INTEGER,
  valid_until INTEGER,
  FOREIGN KEY(subject_entity_id) REFERENCES entities(id),
  FOREIGN KEY(object_entity_id) REFERENCES entities(id)
);

CREATE TABLE IF NOT EXISTS relations (
  id TEXT PRIMARY KEY,
  from_entity_id TEXT NOT NULL,
  relation_type TEXT NOT NULL,
  to_entity_id TEXT NOT NULL,
  confidence REAL NOT NULL DEFAULT 0.5 CHECK(confidence >= 0 AND confidence <= 1),
  source_fact_id TEXT,
  created_at INTEGER NOT NULL,
  FOREIGN KEY(from_entity_id) REFERENCES entities(id),
  FOREIGN KEY(to_entity_id) REFERENCES entities(id),
  FOREIGN KEY(source_fact_id) REFERENCES facts(id)
);

CREATE TABLE IF NOT EXISTS image_assets (
  id TEXT PRIMARY KEY,
  sha256 TEXT NOT NULL UNIQUE,
  original_uri TEXT NOT NULL,
  compressed_uri TEXT,
  thumbnail_uri TEXT,
  mime_type TEXT,
  width INTEGER,
  height INTEGER,
  byte_size INTEGER,
  created_at INTEGER NOT NULL
);

CREATE TABLE IF NOT EXISTS image_observations (
  id TEXT PRIMARY KEY,
  image_id TEXT NOT NULL,
  entity_id TEXT,
  label TEXT NOT NULL,
  model_name TEXT,
  model_version TEXT,
  confidence REAL NOT NULL DEFAULT 0.5 CHECK(confidence >= 0 AND confidence <= 1),
  created_at INTEGER NOT NULL,
  FOREIGN KEY(image_id) REFERENCES image_assets(id),
  FOREIGN KEY(entity_id) REFERENCES entities(id)
);

CREATE INDEX IF NOT EXISTS idx_facts_subject ON facts(subject_entity_id);
CREATE INDEX IF NOT EXISTS idx_facts_predicate ON facts(predicate);
CREATE INDEX IF NOT EXISTS idx_relations_from ON relations(from_entity_id);
CREATE INDEX IF NOT EXISTS idx_relations_to ON relations(to_entity_id);
