from pathlib import Path
from typing import Literal

BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "data" / "magazzino.db"

STATO_ORDINE = Literal["NUOVO", "CONFERMATO", "ANNULLATO"]

RUOLI_VALIDI = {1: "admin", 2: "user"}