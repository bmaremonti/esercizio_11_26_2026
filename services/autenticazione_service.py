# # Roadmap Finale — Step 6 (`services/`) & CLI

# Obiettivo: completare `services/` e l'interfaccia terminale entro 3 ore, scrivendo la logica a mano e lasciando i `# TODO` sulle conversioni dei modelli dove già impostati.

# ---

# ## Fase 1 — `services/autenticazione_service.py` (~45 min)

# Funzioni a livello di modulo (niente classe se non serve stato interno):

# - [ ] **Registrazione (`registra_utente`)**
#   - [ ] Validare/pulire `username` (`valida_testo_obbligatorio`) e normalizzare `email` (`normalizza_email`)
#   - [ ] Generare l'hash della password (`generate_password_hash`)
#   - [ ] Assegnare il ruolo base `'user'` (`ruolo_id = 2` da `RUOLI_VALIDI`)
#   - [ ] Creare `Utente` e salvarlo con `QueryUtenti().create(...)` (lasciando emergere `ConflittoDatiError` se già presente)
# - [ ] **Login (`login_utente`)**
#   - [ ] Verificare che identificativo (username/email) e password non siano vuoti
#   - [ ] Recuperare gli utenti con `QueryUtenti().get_all()` e cercare la corrispondenza (gestendo gli indici della tupla/riga)
#   - [ ] Controllare l'hash con `check_password_hash` e sollevare `ErroreValidazione` generico in caso di credenziali errate
#   - [ ] Restituire l'utente autenticato
# - [ ] **Controllo permessi (`verifica_admin`)**
#   - [ ] Controllare su `RUOLI_VALIDI` che il ruolo dell'utente sia `"admin"`
#   - [ ] Sollevare `PermessoNegatoError` in caso contrario

# ---
from utils.validators import valida_testo_obbligatorio, normalizza_email  
from utils.security import generate_password_hash
from queries.query_utenti import QueryUtenti
from models.utente import Utente

def registra_utente(new_username, new_email, new_password) -> Utente:

    username_validato = valida_testo_obbligatorio(new_username, "username")
    email_normalizzata = normalizza_email(new_email)
    password_hash = generate_password_hash(new_password)
    ruolo_id = 2 # default = user

    nuovo_utente = Utente(
        username = username_validato,
        email = email_normalizzata,
        password_hash = password_hash,
        ruolo_id = ruolo_id
    )

    nuova_scheda = QueryUtenti()
    nuova_scheda.create(nuovo_utente)

    return nuovo_utente