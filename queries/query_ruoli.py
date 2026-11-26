import sqlite3

from db.dati import DB_PATH
from utils.errors import NonTrovatoError


class QueryRuoli:
    """Query di sola lettura per la tabella ruoli."""

    def __init__(self) -> None:
        self.db_path = DB_PATH
        self.conn = sqlite3.connect(self.db_path)

    def _chiudi_connessione(self) -> None:
        self.conn.close()

    def get_by_id(self, ruolo_id: int):
        """Recupera un singolo ruolo tramite id."""
        cursor = self.conn.cursor()
        cursor.execute(
            """
            SELECT * FROM ruoli
            WHERE id = ?
            """,
            (ruolo_id,),
        )
        riga = cursor.fetchone()
        self._chiudi_connessione()

        if riga is None:
            raise NonTrovatoError(f"Nessun ruolo trovato con id={ruolo_id}.")

        # TODO - convertire in Ruolo quando si sistema il layer/UI
        return riga

    def get_all(self) -> list:  # TODO - ricordarsi di fare check sul return / modello
        """Recupera tutti i ruoli dal database."""
        cursor = self.conn.cursor()
        cursor.execute(
            """
            SELECT * FROM ruoli
            """
        )
        ruoli = cursor.fetchall()
        self._chiudi_connessione()

        return ruoli