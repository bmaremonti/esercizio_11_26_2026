import sqlite3

from models.utente import Utente
from db.dati import DB_PATH

class QueryUtenti:
    """Query CRUD e ricerche per la tabella utenti."""

    def __init__(self) -> None:

        self.db_path = DB_PATH
        self.conn = sqlite3.connect(self.db_path)

    def create(self, utente: Utente):
        """Aggiunge un utente al database"""

        cursor = self.conn.cursor()

        cursor.execute(
            """
           INSERT INTO utenti VALUES (username, email, password_hash, ruolo_id) VALUES
                (?,?,?,?)           
            """,
            [utente.username, utente.email, utente.password_hash, utente.ruolo_id],
            )

        self.conn.commit()
        self.conn.close()

# CHECK
test = QueryUtenti()
test.create()
