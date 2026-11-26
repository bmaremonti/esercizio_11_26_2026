from typing import Literal
from db.dati import RUOLI_VALIDI

class Utente:

    """Rappresenta un utente nel sistema."""

    def __init__(self, 
                username: str,
                email: str,
                password_hash: str,
                id: int | None = None,
                ruolo_id: int = 2
                ):

        """Inizializza un utente con nome e ID opzionale."""

        self.username = username
        self.email = email
        self.password_hash = password_hash
        self.id = id
        self.ruolo_id = ruolo_id

    def __str__(self):
    
        return f"[USER]: {self.username} | [EMAIL]: {self.email}"