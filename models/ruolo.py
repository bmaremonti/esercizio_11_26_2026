class Ruolo:

    """Rappresenta un ruolo utente nel sistema."""

    def __init__(self, ruolo: str, id: int | None = None):
        
        """Inizializza un ruolo con nome e ID opzionale."""

        self.ruolo = ruolo
        self.id = id

    def __str__(self):

        return f"[RUOLO]: {self.ruolo} | [ID]: {self.id}"