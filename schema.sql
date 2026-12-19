CREATE TABLE IF NOT EXISTS requests (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    description TEXT NOT NULL,
    requester TEXT NOT NULL,
    priority TEXT NOT NULL CHECK (priority IN ('Baixa', 'Média', 'Alta')),
    status TEXT NOT NULL DEFAULT 'Aberta'
        CHECK (status IN ('Aberta', 'Em andamento', 'Concluída', 'Cancelada')),
    created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);
