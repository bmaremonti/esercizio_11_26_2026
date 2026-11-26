# - [ ] **Controllo permessi (`verifica_admin`)**
#   - [ ] Controllare su `RUOLI_VALIDI` che il ruolo dell'utente sia `"admin"`
#   - [ ] Sollevare `PermessoNegatoError` in caso contrario

# ---
from utils.validators import valida_testo_obbligatorio, normalizza_email  
from utils.security import generate_password_hash, check_password_hash
from queries.query_utenti import QueryUtenti
from models.utente import Utente
from utils.errors import ErroreValidazione

def registra_utente(new_username: str, new_email: str, new_password: str) -> Utente:

    """Valida i dati, genera l'hash della password e registra un nuovo utente.

    Assegna di default il ruolo base ('user', ruolo_id=2) e persiste
    il record tramite QueryUtenti.

    Args:
        new_username: Username scelto dall'utente.
        new_email: Indirizzo email dell'utente.
        new_password: Password in chiaro da hashare prima del salvataggio.

    Returns:
        L'istanza di Utente appena creata.

    Raises:
        ErroreValidazione: Se username, email o password non sono validi.
        ConflittoDatiError: Se username o email sono già presenti nel database.
    """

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

def login_utente(identificativo: str, login_password: str) -> bool:

    login_effettuato = False

    try: # proviamo a validare i dati prima di confrontarli con quelli del DB

        identificativo_validato = valida_testo_obbligatorio(identificativo, "identificativo")
        password_valida = valida_testo_obbligatorio(login_password, "password")

    except ErroreValidazione as exc:
        raise ErroreValidazione("Credenziali non valide.") from exc

    identificativo_pulito = identificativo_validato.strip().lower()

    ricerca = QueryUtenti()
    utenti_esistenti = ricerca.get_all()

    for utente in utenti_esistenti:

        username_db = str(utente[1]).strip().lower()
        email_db = str(utente[2]).strip().lower()

        if (identificativo_pulito == username_db) or (identificativo_pulito == email_db):

            password_hash_esistente = utente[3]

            if check_password_hash(password_hash_esistente, password_valida):

                login_effettuato = True

                return Utente(
                                id = utente[0],
                                username = utente[1],
                                email = utente[2],
                                password_hash = utente[3],
                                ruolo_id = utente[4],
                            )
            break

    raise ErroreValidazione("Credenziali non valide.")


login_utente("ciao", "ecco")