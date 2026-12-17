import hashlib
import hmac
import secrets
import sqlite3


_PBKDF2_ITERATIONS = 600_000
_MAX_ACCEPTED_PBKDF2_ITERATIONS = 1_000_000
_SALT_BYTES = 16
_HASH_BYTES = 32


def hash_senha(senha):
    if not isinstance(senha, str):
        raise TypeError("A senha deve ser uma string.")

    salt = secrets.token_bytes(_SALT_BYTES)
    derivado = hashlib.pbkdf2_hmac(
        "sha256", senha.encode("utf-8"), salt, _PBKDF2_ITERATIONS, dklen=_HASH_BYTES
    )
    return f"pbkdf2_sha256${_PBKDF2_ITERATIONS}${salt.hex()}${derivado.hex()}"


def verificar_senha(senha, hash_armazenado):
    if not isinstance(senha, str) or not isinstance(hash_armazenado, str):
        return False

    try:
        algoritmo, iteracoes_texto, salt_texto, hash_texto = hash_armazenado.split("$")
        iteracoes = int(iteracoes_texto)
        salt = bytes.fromhex(salt_texto)
        hash_esperado = bytes.fromhex(hash_texto)
    except ValueError:
        return False

    if (
        algoritmo != "pbkdf2_sha256"
        or not _PBKDF2_ITERATIONS <= iteracoes <= _MAX_ACCEPTED_PBKDF2_ITERATIONS
        or len(salt) != _SALT_BYTES
        or len(hash_esperado) != _HASH_BYTES
    ):
        return False

    hash_calculado = hashlib.pbkdf2_hmac(
        "sha256", senha.encode("utf-8"), salt, iteracoes, dklen=_HASH_BYTES
    )
    return hmac.compare_digest(hash_calculado, hash_esperado)


def fazer_login(usuario, senha):
    conexao = sqlite3.connect("banco_de_dados.db")
    try:
        cursor = conexao.cursor()
        cursor.execute(
            "SELECT password FROM usuarios WHERE username = ? LIMIT 1",
            (usuario,),
        )
        resultado = cursor.fetchone()
    finally:
        conexao.close()

    if resultado and verificar_senha(senha, resultado[0]):
        return "Acesso Permitido!"
    return "Acesso Negado."
