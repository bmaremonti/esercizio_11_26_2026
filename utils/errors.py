class ErroreApplicazione(Exception):
    """Eccezione base per gli errori del dominio gestionale."""


class ErroreValidazione(ErroreApplicazione):
    """Dati in ingresso non validi o malformattati."""


class NonTrovatoError(ErroreApplicazione):
    """Entità richiesta non presente nel database."""


class ConflittoDatiError(ErroreApplicazione):
    """Violazione di unicità o conflitto con dati esistenti."""


class DisponibilitaInsufficienteError(ErroreApplicazione):
    """Giacenza a magazzino insufficiente per soddisfare la richiesta."""


class PermessoNegatoError(ErroreApplicazione):
    """Utente privo dei permessi necessari per l'operazione."""