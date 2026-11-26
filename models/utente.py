class Utente:

    """Rappresenta un utente nel sistema."""

    def __str__(self, 
                username: str,
                email: str,
                password_hash: str,
                id: int | None = None,
                ruolo_id: int | None = None
                ):

        """Inizializza un utente con nome e ID opzionale."""

        self.username = username
        self.email = email
        self.password_hash = password_hash
        self.id = id
        self.ruolo_id = ruolo_id

    def __str__(self):
    
        return f"[USER]: {self.username} | [EMAIL]: {self.email}"

# id INTEGER PRIMARY KEY,
# username TEXT NOT NULL UNIQUE,
# email TEXT NOT NULL UNIQUE,
# password_hash TEXT NOT NULL,
# ruolo_id INTEGER NOT NULL,
# FOREIGN KEY (ruolo_id) REFERENCES ruoli(id)