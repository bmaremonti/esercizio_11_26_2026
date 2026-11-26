class Articolo:

    """Rappresenta un articolo nel sistema."""

    def __init__(self,
                nome: str,
                prezzo_unitario: float,
                quantita_disponibile: int = 0,                
                id: int | None = None
                ):

        """Inizializza un articolo con nome e ID opzionale."""

        self.nome = nome
        self.prezzo_unitario = prezzo_unitario
        self.quantita_disponibile = quantita_disponibile
        self.id = id

    def __str__(self):
        
        return f"[NOME]: {self.nome} | [PREZZO]: {self.prezzo_unitario} | [DISPONIBILI]: {self.quantita_disponibile}"
        
