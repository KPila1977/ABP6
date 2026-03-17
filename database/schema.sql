-- Esquema de Base de Datos para Alke Wallet
-- Autor: Carlos Pizarro Layana (c) 2026
-- Descripción: Esquema relacional para una aplicación de billetera digital,
-- asegurando principios ACID y normalización 3FN.

-- Habilitar soporte para claves foráneas
PRAGMA foreign_keys = ON;

-- 1. Tabla de Monedas
CREATE TABLE IF NOT EXISTS currencies (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    code TEXT NOT NULL UNIQUE,       -- e.g., 'CLP', 'USD', 'EUR'
    name TEXT NOT NULL,              -- e.g., 'Peso Chileno'
    symbol TEXT NOT NULL             -- e.g., '$'
);

-- 2. Tabla de Usuarios
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT NOT NULL UNIQUE,
    email TEXT NOT NULL UNIQUE,
    full_name TEXT NOT NULL,
    password_hash TEXT NOT NULL,      -- Almacenamiento de hashes, no texto plano
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

-- 3. Tabla de Saldos (Rastrea fondos actuales por usuario y moneda)
CREATE TABLE IF NOT EXISTS balances (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL,
    currency_id INTEGER NOT NULL,
    amount DECIMAL(18, 2) NOT NULL DEFAULT 0.00,
    last_updated DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
    FOREIGN KEY (currency_id) REFERENCES currencies(id) ON DELETE CASCADE,
    UNIQUE(user_id, currency_id)     -- Cada usuario tiene solo un registro de saldo por moneda
);

-- 4. Tabla de Transacciones
CREATE TABLE IF NOT EXISTS transactions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    sender_id INTEGER,               -- Puede ser NULL si es un depósito externo
    receiver_id INTEGER,             -- Puede ser NULL si es un retiro externo
    currency_id INTEGER NOT NULL,
    amount DECIMAL(18, 2) NOT NULL,
    type TEXT CHECK(type IN ('TRANSFER', 'DEPOSIT', 'WITHDRAWAL')) NOT NULL,
    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
    description TEXT,
    FOREIGN KEY (sender_id) REFERENCES users(id),
    FOREIGN KEY (receiver_id) REFERENCES users(id),
    FOREIGN KEY (currency_id) REFERENCES currencies(id)
);

-- CREAR ÍNDICES para optimización
CREATE INDEX IF NOT EXISTS idx_transactions_sender ON transactions(sender_id);
CREATE INDEX IF NOT EXISTS idx_transactions_receiver ON transactions(receiver_id);
CREATE INDEX IF NOT EXISTS idx_balances_user ON balances(user_id);
