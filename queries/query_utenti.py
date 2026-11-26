import sqlite3

from models.utente import Utente
from db.dati import DB_PATH
from utils.errors import ConflittoDatiError, NonTrovatoError
from utils.security import generate_password_hash

class QueryUtenti:
    """Query CRUD e ricerche per la tabella utenti."""

    def __init__(self) -> None:

        self.db_path = DB_PATH
        self.conn = sqlite3.connect(self.db_path)

    def _chiudi_connessione(self) -> None:
        self.conn.close()

    def create(self, utente: Utente):
        """Aggiunge un utente al database"""

        cursor = self.conn.cursor()

        try:
            cursor.execute(
            """
            INSERT INTO utenti (username, email, password_hash, ruolo_id) 
            VALUES (?,?,?,?)           
            """,
            [utente.username, utente.email, utente.password_hash, utente.ruolo_id],
            )

            self.conn.commit()            

        except sqlite3.IntegrityError as exc:

            raise ConflittoDatiError(
                "Username o email già presenti nel database."
            ) from exc

        finally:
            self._chiudi_connessione()
        
    def get_by_id(self, utente_id: int) -> Utente:
        """recupera un singolo utente tramite id"""
        
        cursor = self.conn.cursor()
        cursor.execute(
            """
            SELECT * FROM utenti
            WHERE id = ?        
            """,
            (utente_id,)
            )

        utente_selezionato = cursor.fetchall()
        self._chiudi_connessione()

        return utente_selezionato

    def get_all(self) -> list[tuple]: # TODO - ricordarsi di fare check sul return
        """Recupera tutti gli utenti dal database."""
        
        cursor = self.conn.cursor()
        cursor.execute(
            """
            SELECT * FROM utenti
            """
            )

        utenti = cursor.fetchall()        
        self._chiudi_connessione()

        return utenti

    def update(self, utente: Utente) -> None:
        """Aggiorna i dati di un utente esistente nel database."""

        if utente.id is None:
            raise ValueError("Impossibile aggiornare un utente senza id.")

        cursor = self.conn.cursor()

        try:
            cursor.execute(
                """
                UPDATE utenti
                SET username = ?, email = ?, password_hash = ?, ruolo_id = ?
                WHERE id = ?
                """,
                [
                    utente.username,
                    utente.email,
                    utente.password_hash,
                    utente.ruolo_id,
                    utente.id,
                ],
            )
            
            if cursor.rowcount == 0: # 0 righe toccate = nessun record trovato con quell'id
                raise NonTrovatoError(f"Nessun utente trovato con id={utente.id}.")
            
            self.conn.commit()
            
        except sqlite3.IntegrityError as exc:

            raise ConflittoDatiError(
                "Username o email già presenti nel database."
            ) from exc

        finally:
            self._chiudi_connessione()

    def delete(self, utente_id: int) -> None:
            """Elimina un singolo utente tramite id"""
            
            cursor = self.conn.cursor()
            cursor.execute(
                """
                DELETE FROM utenti
                WHERE id = ?        
                """,
                (utente_id,)
                )

            if cursor.rowcount == 0: # 0 righe toccate = nessun record trovato con quell'id
                raise NonTrovatoError(f"Nessun utente trovato con id={utente_id}.")
            
            self.conn.commit()
            self._chiudi_connessione()

if __name__ == "__main__":

    u = Utente(
        username = "maria23_rossi",
        email = "maria23@example.com",
        password_hash = generate_password_hash("hash_di_prova2223"),
        ruolo_id = 2,
    )
    
    test = QueryUtenti()
    test.create(u)