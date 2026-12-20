import getpass
import hashlib
import hmac
import secrets
import sqlite3
from contextlib import closing

DB_PATH = "lab_usuarios.db"
PBKDF2_ITERATIONS = 600_000
SALT_SIZE = 16


def _conectar() -> sqlite3.Connection:
    return sqlite3.connect(DB_PATH)


def _gerar_hash_senha(senha: str) -> str:
    salt = secrets.token_bytes(SALT_SIZE)
    digest = hashlib.pbkdf2_hmac(
        "sha256", senha.encode("utf-8"), salt, PBKDF2_ITERATIONS
    )
    return f"pbkdf2_sha256${salt.hex()}${digest.hex()}"


def _verificar_senha(senha: str, senha_hash: str) -> bool:
    try:
        algoritmo, salt_hex, digest_armazenado = senha_hash.split("$", maxsplit=2)
        salt = bytes.fromhex(salt_hex)
        digest_armazenado_bytes = bytes.fromhex(digest_armazenado)
    except (ValueError, TypeError):
        return False

    if (
        algoritmo != "pbkdf2_sha256"
        or len(salt) != SALT_SIZE
        or len(digest_armazenado_bytes) != hashlib.sha256().digest_size
    ):
        return False

    digest_calculado = hashlib.pbkdf2_hmac(
        "sha256", senha.encode("utf-8"), salt, PBKDF2_ITERATIONS
    )
    return hmac.compare_digest(digest_calculado, digest_armazenado_bytes)


def criar_banco() -> None:
    """Cria a tabela de usuários sem inserir credenciais padrão."""
    with closing(_conectar()) as conexao, conexao:
        conexao.execute(
            """
            CREATE TABLE IF NOT EXISTS usuarios (
                id INTEGER PRIMARY KEY,
                usuario TEXT NOT NULL UNIQUE,
                senha_hash TEXT NOT NULL
            )
            """
        )


def cadastrar_usuario(usuario: str, senha: str) -> bool:
    """Cadastra usuário; retorna False se o nome já estiver em uso."""
    if not isinstance(usuario, str) or not usuario.strip():
        raise ValueError("O usuário não pode ser vazio.")
    if not isinstance(senha, str) or len(senha) < 12:
        raise ValueError("A senha deve ter pelo menos 12 caracteres.")

    try:
        with closing(_conectar()) as conexao, conexao:
            conexao.execute(
                "INSERT INTO usuarios (usuario, senha_hash) VALUES (?, ?)",
                (usuario, _gerar_hash_senha(senha)),
            )
    except sqlite3.IntegrityError:
        return False
    return True


def login(usuario: str, senha: str) -> bool:
    """Versão MITIGADA: usa query parametrizada para impedir SQL Injection."""
    conexao = sqlite3.connect("lab_usuarios.db")
    cursor = conexao.cursor()

    query = "SELECT id FROM usuarios WHERE usuario = ? AND senha = ?"
    resultado = cursor.execute(query, (usuario, senha)).fetchone()

    conexao.close()
    return resultado is not None


if __name__ == "__main__":
    criar_banco()
    opcao = input("1 - Cadastrar usuário | 2 - Entrar: ").strip()
    user = input("Usuário: ")
    pwd = getpass.getpass("Senha (mínimo 12 caracteres): ")

    if opcao == "1":
        try:
            cadastrado = cadastrar_usuario(user, pwd)
            print("Usuário cadastrado." if cadastrado else "Nome de usuário já utilizado.")
        except ValueError as erro:
            print(erro)
    elif opcao == "2":
        print("Acesso liberado!" if login(user, pwd) else "Acesso negado.")
    else:
        print("Opção inválida.")