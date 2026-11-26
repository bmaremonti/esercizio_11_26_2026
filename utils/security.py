from werkzeug.security import (
    check_password_hash as _check_password_hash,
    generate_password_hash as _generate_password_hash,
)

from utils.errors import ErroreValidazione


def generate_password_hash(password: str) -> str:
    """Genera un hash sicuro per la password in chiaro."""
    if not isinstance(password, str) or not password:
        raise ErroreValidazione("La password non può essere vuota.")
    return _generate_password_hash(password)


def check_password_hash(password_hash: str, password: str) -> bool:
    """Verifica se la password in chiaro corrisponde all'hash salvato."""
    if not password_hash or not password:
        return False
    return _check_password_hash(password_hash, password)


# pw = "ciao123"
# print(generate_password_hash(pw))
# print(check_password_hash(generate_password_hash(pw),pw))
