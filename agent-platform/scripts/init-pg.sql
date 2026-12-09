CREATE EXTENSION IF NOT EXISTS vector;

CREATE TABLE IF NOT EXISTS smoke_embeddings (
    id SERIAL PRIMARY KEY,
    content TEXT NOT NULL,
    embedding vector(768),
    created_at TIMESTAMPTZ DEFAULT NOW()
);
