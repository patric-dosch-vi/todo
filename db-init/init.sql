-- Initial Schema für TODO API
-- Dieses Script wird automatisch beim ersten Start von PostgreSQL ausgeführt

CREATE TABLE IF NOT EXISTS todos (
    id SERIAL PRIMARY KEY,
    title VARCHAR(255) NOT NULL,
    description TEXT,
    done BOOLEAN DEFAULT FALSE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Beispiel-Daten (optional, kann entfernt werden)
INSERT INTO todos (title, description, done) VALUES
    ('Erstes Todo', 'Dies ist ein Beispiel-Todo', false),
    ('API testen', 'Swagger UI unter /docs aufrufen', false),
    ('PostgreSQL erkunden', 'pgAdmin unter localhost:5050 öffnen', false);

-- Index für Performance
CREATE INDEX idx_todos_done ON todos(done);

-- Trigger für updated_at
CREATE OR REPLACE FUNCTION update_updated_at_column()
RETURNS TRIGGER AS $$
BEGIN
    NEW.updated_at = CURRENT_TIMESTAMP;
    RETURN NEW;
END;
$$ language 'plpgsql';

CREATE TRIGGER update_todos_updated_at BEFORE UPDATE
    ON todos FOR EACH ROW
    EXECUTE FUNCTION update_updated_at_column();
