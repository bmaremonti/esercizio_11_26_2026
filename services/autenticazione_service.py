# - [ ] **Controllo permessi (`verifica_admin`)**
#   - [ ] Controllare su `RUOLI_VALIDI` che il ruolo dell'utente sia `"admin"`
#   - [ ] Sollevare `PermessoNegatoError` in caso contrario

# ---
from utils.validators import valida_testo_obbligatorio, normalizza_email  
from utils.security import generate_password_hash, check_password_hash
from utils.errors import ErroreValidazione, PermessoNegatoError
from queries.query_utenti import QueryUtenti
from models.utente import Utente
from db.dati import RUOLI_VALIDI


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

def login_utente(identificativo: str, login_password: str) -> Utente:
    """
    Autentica un utente tramite username o email e password.

    Verifica che i campi obbligatori siano valorizzati, cerca una corrispondenza
    case-insensitive su username o email tra gli utenti recuperati dal database
    e controlla l'hash della password. In caso di esito negativo solleva sempre
    lo stesso errore generico per evitare l'enumerazione degli utenti.

    Args:
        identificativo: Username o indirizzo email dell'utente.
        login_password: Password in chiaro inserita in fase di login.

    Returns:
        L'istanza di Utente autenticata.

    Raises:
        ErroreValidazione: Se i campi sono vuoti, l'identificativo non esiste
            o la password non corrisponde all'hash salvato.
    """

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

                return Utente(
                                id = utente[0],
                                username = utente[1],
                                email = utente[2],
                                password_hash = utente[3],
                                ruolo_id = utente[4],
                            )
            break

    raise ErroreValidazione("Credenziali non valide.")

def verifica_admin(utente: Utente) -> None:
    """Verifica che l'utente abbia il ruolo di amministratore.

    Controlla il ruolo associato a `utente.ruolo_id` tramite `RUOLI_VALIDI`
    e solleva `PermessoNegatoError` se l'utente non è presente o non è `"admin"`.

    Args:
        utente: Istanza di Utente da verificare.

    Raises:
        PermessoNegatoError: Se l'utente non ha il ruolo `"admin"` o il ruolo non è valido.
    """

    if utente is None:
        raise PermessoNegatoError("Permessi insufficienti: accesso riservato agli amministratori.")

    ruolo_nome = RUOLI_VALIDI.get(utente.ruolo_id) # usiamo un sistema sicuro che non da errore .get()

    if ruolo_nome != "admin":
        raise PermessoNegatoError("Permessi insufficienti: accesso riservato agli amministratori.")