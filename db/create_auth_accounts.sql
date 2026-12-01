CREATE TABLE IF NOT EXISTS auth_accounts (
    user_id BIGINT PRIMARY KEY
        REFERENCES users(user_id) ON DELETE CASCADE,
    email VARCHAR(255) NOT NULL UNIQUE,
    password_hash TEXT NOT NULL,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE INDEX IF NOT EXISTS idx_auth_accounts_email
    ON auth_accounts(email);
