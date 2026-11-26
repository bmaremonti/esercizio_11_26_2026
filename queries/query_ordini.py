import sqlite3

from db.dati import DB_PATH
from models.ordine import Ordine
from utils.errors import ConflittoDatiError, NonTrovatoError


class QueryOrdini:
    """Query CRUD e ricerche per la tabella ordini."""

    def __init__(self) -> None:
        self.db_path = DB_PATH
        self.conn = sqlite3.connect(self.db_path)

    def _chiudi_connessione(self) -> None:
        self.conn.close()

    def create(self, ordine: Ordine) -> None:
        """Aggiunge un ordine al database."""
        cursor = self.conn.cursor()

        try:
            cursor.execute(
                """
                INSERT INTO ordini (utente_id, articolo_id, quantita, stato)
                VALUES (?, ?, ?, ?)
                """,
                [
                    ordine.utente_id,
                    ordine.articolo_id,
                    ordine.quantita,
                    ordine.stato,
                ],
            )
            self.conn.commit()
        except sqlite3.IntegrityError as exc:
            raise ConflittoDatiError(
                "Ordine già presente o vincolo violato nel database."
            ) from exc

    def get_by_id(self, ordine_id: int):
        """Recupera un singolo ordine tramite id."""
        cursor = self.conn.cursor()
        cursor.execute(
            """
            SELECT * FROM ordini
            WHERE id = ?
            """,
            (ordine_id,),
        )
        riga = cursor.fetchone()

        if riga is None:
            raise NonTrovatoError(f"Nessun ordine trovato con id={ordine_id}.")

        # TODO - convertire in modello quando si sistema il layer/UI
        return riga

    def get_all(self) -> list:  # TODO - ricordarsi di fare check sul return / modello
        """Recupera tutti gli ordini dal database."""
        cursor = self.conn.cursor()
        cursor.execute(
            """
            SELECT * FROM ordini
            """
        )
        return cursor.fetchall()

    def update(self, ordine: Ordine) -> None:
        """Aggiorna i dati di un ordine esistente nel database."""
        if ordine.id is None:
            raise ValueError("Impossibile aggiornare un ordine senza id.")

        cursor = self.conn.cursor()

        try:
            cursor.execute(
                """
                UPDATE ordini
                SET utente_id = ?, articolo_id = ?, quantita = ?, stato = ?
                WHERE id = ?
                """,
                [
                    ordine.utente_id,
                    ordine.articolo_id,
                    ordine.quantita,
                    ordine.stato,
                    ordine.id,
                ],
            )
            # 0 righe toccate = nessun record trovato con quell'id
            if cursor.rowcount == 0:
                raise NonTrovatoError(f"Nessun ordine trovato con id={ordine.id}.")
            
            self.conn.commit()

        except sqlite3.IntegrityError as exc:
            
            raise ConflittoDatiError(
                "Ordine già presente o vincolo violato nel database."
            ) from exc

    def delete(self, ordine_id: int) -> None:
        """Elimina un ordine tramite id."""
        cursor = self.conn.cursor()
        cursor.execute(
            """
            DELETE FROM ordini
            WHERE id = ?
            """,
            (ordine_id,),
        )
        # 0 righe toccate = nessun record trovato con quell'id
        if cursor.rowcount == 0:
            raise NonTrovatoError(f"Nessun ordine trovato con id={ordine_id}.")
        self.conn.commit()