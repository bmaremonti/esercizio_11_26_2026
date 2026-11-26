
================================================================================
ROADMAP PROGETTO PYTHON - GESTIONE ORDINI E MAGAZZINO (CLI + SQLITE + WERKZEUG)
================================================================================

STEP 1 - SETUP REPOSITORY E AMBIENTE (COMPLETATO)
--------------------------------------------------------------------------------
- Cartella locale del progetto creata e inizializzata con: git init
- Repository remoto configurato su GitHub
- Virtual environment creato (.venv), attivato e verificato vuoto
- Pacchetto Werkzeug installato e registrato con: pip freeze > requirements.txt
- File .gitignore configurato con: *.db, __pycache__/, .venv/

STEP 2 - DATABASE E SCHEMA (cartella: db/) COMPLETATO
--------------------------------------------------------------------------------
- Creare db/schema.py con tabelle collegate e vincoli:
  * ruoli: id, nome (UNIQUE, CHECK in ('admin', 'user'))
  * utenti: id, username (UNIQUE), email (UNIQUE, normalizzata minuscola),
    password_hash, ruolo_id (FOREIGN KEY -> ruoli.id)
  * articoli: id, codice (UNIQUE), nome, quantita_disponibile (CHECK >= 0),
    prezzo_unitario (CHECK >= 0)
  * ordini: id, utente_id (FOREIGN KEY -> utenti.id),
    articolo_id (FOREIGN KEY -> articoli.id), quantita (CHECK > 0),
    stato (CHECK in ('NUOVO', 'CONFERMATO', 'ANNULLATO'))
  * Popolamento iniziale dei ruoli 'admin' e 'user'
- Creare db/database.py con classe DatabaseManager:
  * Usare pathlib.Path per costruire il percorso del DB in modo dinamico
  * Aprire connessioni SQLite con PRAGMA foreign_keys = ON
  * Inizializzare lo schema leggendo db/schema.sql
  * Nessun print() o input() dentro questo livello

STEP 3 - MODELLI DI DOMINIO (cartella: models/) COMPLETATO
--------------------------------------------------------------------------------
- Creare le classi di dominio con Type Hinting e Docstring:
  * Ruolo
  * Utente
  * Articolo
  * Ordine
- Mantenere solo dati, struttura e rappresentazione (niente SQL, niente UI)

STEP 4 - SICUREZZA E VALIDAZIONI (cartella: utils/) COMPLETATO
--------------------------------------------------------------------------------
- Creare utils/security.py:
  * Funzioni basate su Werkzeug: generate_password_hash() e check_password_hash()
- Creare utils/validators.py:
  * Normalizzazione email (.strip().lower()) e controllo campi obbligatori
  * Validazione valori numerici (quantita, prezzo) con sollevamento di ValueError
  * Nessun print() o input()

STEP 5 - REPOSITORY: CRUD E RICERCHE (cartella: repositories/) COMPLETATO
--------------------------------------------------------------------------------
- Creare un repository per ogni tabella:
  * ruolo_repository.py
  * utente_repository.py
  * articolo_repository.py
  * ordine_repository.py
- Implementare CRUD completo (create, get_by_id, get_all, update, delete)
  e funzioni di ricerca mirate usando query SQL parametrizzate (?)
- Propagare errori/eccezioni verso i livelli superiori (niente print() o input())

STEP 6 - SERVIZI: LOGICA APPLICATIVA E PERMESSI (cartella: services/)
--------------------------------------------------------------------------------
- Creare auth_service.py: COMPLETATO
  * Registrazione (assegna ruolo 'user', normalizza email, hasha password)
  * Login (verifica credenziali con check_password_hash)
  * Controllo autorizzazioni per operazioni riservate ad 'admin'
- Creare magazzino_service.py:
  * Creazione ordine con controllo disponibilita a magazzino e scalamento giacenza
  * Gestione stato/annullamento ordine e ripristino giacenza quando previsto

STEP 7 - INTERFACCIA TERMINALE E ENTRY POINT (cartella: ui/ e main.py)
--------------------------------------------------------------------------------
- Creare menu interattivo CLI:
  * Menu iniziale: Registrazione, Login, Esci
  * Menu user: visualizza/cerca articoli, crea ordine, visualizza i propri ordini
  * Menu admin: tutte le funzioni user + sezione amministrativa (CRUD e ricerca)
    su ognuna delle 4 tabelle (ruoli, utenti, articoli, ordini)
- Concentrare qui input(), output leggibile e blocchi try / except esterni
  che trasformano le eccezioni in messaggi chiari senza bloccare il programma

STEP 8 - TEST, DOCUMENTAZIONE E COMMIT FINALE
--------------------------------------------------------------------------------
- Testare casi limite: email duplicata o maiuscola, password errata,
  quantita non valida o superiore alla giacenza, accesso admin negato a user
- Scrivere README.md con:
  * Scopo del progetto e dominio scelto
  * Stack tecnologico e ruolo dei pacchetti (es. Werkzeug, sqlite3, pathlib)
  * Istruzioni per clonare il repo, creare/attivare il venv, installare i
    requisiti e avviare l'applicazione
  * Scelte architetturali e procedurali (separazione strati, propagazione
    errori, type hinting, docstring)
- Aggiornare requirements.txt se necessario e fare commit/push su GitHub
================================================================================