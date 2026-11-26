from db.dati import STATO_ORDINE

class Ordine:
    """Rappresenta un ordine nel sistema."""

    def __init__(
        self,
        utente_id: int,
        articolo_id: int,
        quantita: int,
        stato: STATO_ORDINE = "NUOVO",
        id: int | None = None,
    ):
        """Inizializza un ordine con i riferimenti, quantità, stato e ID opzionale."""
        self.utente_id = utente_id
        self.articolo_id = articolo_id
        self.quantita = quantita
        self.stato = stato
        self.id = id

    def __str__(self):
        return (
            f"[ID]: {self.id} | [UTENTE_ID]: {self.utente_id} | "
            f"[ARTICOLO_ID]: {self.articolo_id} | [QUANTITA]: {self.quantita} | "
            f"[STATO]: {self.stato}"
        )