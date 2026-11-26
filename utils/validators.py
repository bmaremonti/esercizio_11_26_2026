from utils.errors import ErroreValidazione


def normalizza_email(email: str) -> str:
    """Pulisce e normalizza un indirizzo email in minuscolo."""
    if not isinstance(email, str):
        raise ErroreValidazione("L'email deve essere una stringa.")
    normalizzata = email.strip().lower()
    if not normalizzata or "@" not in normalizzata:
        raise ErroreValidazione("Formato email non valido.")
    return normalizzata


def valida_testo_obbligatorio(valore: str, campo: str) -> str:
    """Verifica che una stringa obbligatoria non sia vuota o solo spazi."""
    if not isinstance(valore, str):
        raise ErroreValidazione(f"Il campo '{campo}' deve essere una stringa.")
    pulito = valore.strip()
    if not pulito:
        raise ErroreValidazione(f"Il campo '{campo}' è obbligatorio.")
    return pulito


def valida_quantita(quantita: int, minimo: int = 1) -> int:
    """Valida una quantità intera (es. > 0 per ordini o >= 0 per giacenze)."""
    if isinstance(quantita, bool) or not isinstance(quantita, int):
        raise ErroreValidazione("La quantità deve essere un numero intero.")
    if quantita < minimo:
        raise ErroreValidazione(f"La quantità deve essere almeno {minimo}.")
    return quantita


def valida_prezzo(prezzo: float | int) -> float:
    """Valida un prezzo unitario non negativo e lo converte in float."""
    if isinstance(prezzo, bool) or not isinstance(prezzo, (int, float)):
        raise ErroreValidazione("Il prezzo deve essere un valore numerico.")
    valore = float(prezzo)
    if valore < 0:
        raise ErroreValidazione("Il prezzo non può essere negativo.")
    return valore