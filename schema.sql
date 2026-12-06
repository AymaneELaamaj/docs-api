CREATE TABLE document_types (
    id SERIAL PRIMARY KEY,
    label TEXT NOT NULL UNIQUE
);

CREATE TABLE documents (
    id SERIAL PRIMARY KEY,
    nom TEXT NOT NULL,
    type_id INTEGER NOT NULL REFERENCES document_types(id),
    statut TEXT NOT NULL CHECK (statut IN ('brouillon', 'en_revision', 'valide')),
    created_at TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE INDEX idx_documents_type_id ON documents(statut);
