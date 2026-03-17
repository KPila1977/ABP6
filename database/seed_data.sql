-- Seed Data for Alke Wallet
-- Author: Carlos Pizarro Layana (c) 2026

-- 1. Insert Initial Currencies
INSERT INTO currencies (code, name, symbol) VALUES ('CLP', 'Peso Chileno', '$');
INSERT INTO currencies (code, name, symbol) VALUES ('USD', 'Dólar Estadounidense', 'US$');
INSERT INTO currencies (code, name, symbol) VALUES ('EUR', 'Euro', '€');

-- 2. Insert Test Users
-- Using placeholder password hashes
INSERT INTO users (username, email, full_name, password_hash) VALUES 
('carlos', 'carlos@example.com', 'Carlos Pizarro', 'pbkdf2_sha256$123456$hash1'),
('ana', 'ana@example.com', 'Ana Maria', 'pbkdf2_sha256$123456$hash2'),
('bob', 'bob@example.com', 'Bob Builder', 'pbkdf2_sha256$123456$hash3');

-- 3. Initialize Balances (Initial funds for testing)
INSERT INTO balances (user_id, currency_id, amount) VALUES 
(1, 1, 50000.00), -- Carlos 50k CLP
(1, 2, 100.00),   -- Carlos 100 USD
(2, 1, 30000.00), -- Ana 30k CLP
(3, 1, 0.00);      -- Bob 0 CLP

-- 4. Sample Transactions
INSERT INTO transactions (sender_id, receiver_id, currency_id, amount, type, description) VALUES 
(NULL, 1, 1, 50000.00, 'DEPOSIT', 'Initial bank deposit'),
(NULL, 1, 2, 100.00, 'DEPOSIT', 'Exchange from local bank'),
(NULL, 2, 1, 30000.00, 'DEPOSIT', 'Payment for services'),
(1, 2, 1, 5000.00, 'TRANSFER', 'Lunch split');
