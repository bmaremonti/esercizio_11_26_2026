import sqlite3

from models.articolo import Articolo
from db.dati import DB_PATH
from utils.errors import ConflittoDatiError, NonTrovatoError


class QueryArticoli:
    """Query CRUD e ricerche per la tabella articoli."""

    def __init__(self) -> None:
        self.db_path = DB_PATH
        self.conn = sqlite3.connect(self.db_path)

    def _chiudi_connessione(self) -> None:
        self.conn.close()

    def create(self, articolo: Articolo) -> None:
        """Aggiunge un articolo al database."""
        cursor = self.conn.cursor()

        try:
            cursor.execute(
                """
                INSERT INTO articoli (codice, nome, quantita, prezzo)
                VALUES (?, ?, ?, ?)
                """,
                [
                    articolo.codice,
                    articolo.nome,
                    articolo.quantita,
                    articolo.prezzo,
                ],
            )
            self.conn.commit()
        except sqlite3.IntegrityError as exc:
            raise ConflittoDatiError(
                "Articolo già presente o vincolo violato nel database."
            ) from exc

        finally:
            self._chiudi_connessione()

    def get_disponibili(self) -> list:

        """Recupera tutti gli articoli con quantita_disponibile maggiore di 0."""

        cursor = self.conn.cursor()
        cursor.execute(
            """
            SELECT id, nome, quantita_disponibile, prezzo_unitario FROM articoli
            WHERE quantita_disponibile > 0
            """
        )
        articoli_disponibili = cursor.fetchall()
        self._chiudi_connessione()
        
        # TODO - convertire in modello quando si sistema il layer/UI
        return articoli_disponibili

    def get_by_id(self, articolo_id: int):
        """Recupera un singolo articolo tramite id."""
        cursor = self.conn.cursor()
        cursor.execute(
            """
            SELECT * FROM articoli
            WHERE id = ?
            """,
            (articolo_id,),
        )
        riga = cursor.fetchone()

        if riga is None:
            raise NonTrovatoError(f"Nessun articolo trovato con id={articolo_id}.")

        self._chiudi_connessione()
        # TODO - convertire in modello quando si sistema il layer/UI
        return riga

    def get_all(self) -> list:  # TODO - ricordarsi di fare check sul return / modello
        """Recupera tutti gli articoli dal database."""
        cursor = self.conn.cursor()
        cursor.execute(
            """
            SELECT * FROM articoli
            """
        )

        self._chiudi_connessione()
        return cursor.fetchall()

    def update(self, articolo: Articolo) -> None:
        """Aggiorna i dati di un articolo esistente nel database."""
        if articolo.id is None:
            raise ValueError("Impossibile aggiornare un articolo senza id.")

        cursor = self.conn.cursor()

        try:
            cursor.execute(
                """
                UPDATE articoli
                SET codice = ?, nome = ?, quantita = ?, prezzo = ?
                WHERE id = ?
                """,
                [
                    articolo.codice,
                    articolo.nome,
                    articolo.quantita,
                    articolo.prezzo,
                    articolo.id,
                ],
            )
            # 0 righe toccate = nessun record trovato con quell'id
            if cursor.rowcount == 0:
                raise NonTrovatoError(f"Nessun articolo trovato con id={articolo.id}.")
            self.conn.commit()
        except sqlite3.IntegrityError as exc:
            raise ConflittoDatiError(
                "Articolo già presente o vincolo violato nel database."
            ) from exc
        finally:
            self._chiudi_connessione()

    def delete(self, articolo_id: int) -> None:
        """Elimina un articolo tramite id."""
        cursor = self.conn.cursor()
        cursor.execute(
            """
            DELETE FROM articoli
            WHERE id = ?
            """,
            (articolo_id,),
        )
        # 0 righe toccate = nessun record trovato con quell'id
        if cursor.rowcount == 0:
            raise NonTrovatoError(f"Nessun articolo trovato con id={articolo_id}.")
        self.conn.commit()
        self._chiudi_connessione()