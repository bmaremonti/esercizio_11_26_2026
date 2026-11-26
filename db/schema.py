from db.dati import DB_PATH

import sqlite3

with sqlite3.connect(DB_PATH) as conn:
    conn.executescript("""

        CREATE TABLE IF NOT EXISTS ruoli (
            id INTEGER PRIMARY KEY,
            nome TEXT NOT NULL UNIQUE
        );

        CREATE TABLE IF NOT EXISTS utenti (
            id INTEGER PRIMARY KEY,
            username TEXT NOT NULL UNIQUE,
            email TEXT NOT NULL UNIQUE,
            password_hash TEXT NOT NULL,
            ruolo_id INTEGER NOT NULL,
            FOREIGN KEY (ruolo_id) REFERENCES ruoli(id)
        );

        CREATE TABLE IF NOT EXISTS articoli (
            id INTEGER PRIMARY KEY,
            nome TEXT NOT NULL,
            quantita_disponibile INTEGER NOT NULL DEFAULT 0,
            prezzo_unitario REAL NOT NULL
        );

        CREATE TABLE IF NOT EXISTS ordini (
            id INTEGER PRIMARY KEY,
            utente_id INTEGER NOT NULL,
            articolo_id INTEGER NOT NULL,
            quantita INTEGER NOT NULL,
            stato TEXT NOT NULL DEFAULT 'NUOVO' CHECK (stato IN ('NUOVO', 'CONFERMATO', 'ANNULLATO')),
            FOREIGN KEY (utente_id) REFERENCES utenti(id),
            FOREIGN KEY (articolo_id) REFERENCES articoli(id)
        );

        INSERT OR IGNORE INTO ruoli VALUES 
            (1, 'admin'), 
            (2, 'user');

        INSERT OR IGNORE INTO utenti VALUES
            (1, 'mrossi', 'mario.rossi@example.com', 'hash_mrossi_1234', 2),
            (2, 'lbianchi', 'luigi.bianchi@example.com', 'hash_lbianchi_5678', 2),
            (3, 'gverdi', 'giuseppe.verdi@example.com', 'hash_gverdi_1234', 1);

        INSERT OR IGNORE INTO articoli VALUES
            (1, 'Tastiera Meccanica', 15, 59.90),
            (2, 'Mouse Wireless', 25, 24.50),
            (3, 'Monitor 24 Pollici', 8, 149.00),
            (4, 'Cavo HDMI 2m', 40, 8.99),
            (5, 'Hub USB-C', 12, 34.00);

        """
    )