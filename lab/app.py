"""
LABORATÓRIO EDUCACIONAL DE APPSEC (VERSÃO CORRIGIDA E MITIGADA)
---------------------------------------------------------------
Esta versão corrige o SQL Injection de lab/app_vulnerable.py aplicando:
1. Consultas parametrizadas (placeholders '?') no SQLite — separa código SQL de dados;
2. Armazenamento seguro de senha com hash PBKDF2-HMAC-SHA256 e salt por registro;
3. Comparação em tempo constante (hmac.compare_digest) e validação básica de entrada.
"""

import hashlib
import hmac
import secrets
import sqlite3
from typing import Optional, Tuple

MAX_INPUT_LEN = 64
PBKDF2_ITERATIONS = 200_000


def gerar_hash_senha(senha: str, salt: Optional[bytes] = None) -> Tuple[str, str]:
    """Gera hash seguro PBKDF2-HMAC-SHA256 com salt aleatório."""
    salt_bytes = salt if salt is not None else secrets.token_bytes(16)
    hash_bytes = hashlib.pbkdf2_hmac(
        "sha256",
        senha.encode("utf-8"),
        salt_bytes,
        PBKDF2_ITERATIONS,
    )
    return salt_bytes.hex(), hash_bytes.hex()


def criar_banco_seguro() -> sqlite3.Connection:
    """Cria um banco SQLite em memória com credenciais de laboratório protegidas por hash."""
    conn = sqlite3.connect(":memory:")
    cursor = conn.cursor()
    cursor.execute(
        """
        CREATE TABLE usuarios (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL UNIQUE,
            password_salt TEXT NOT NULL,
            password_hash TEXT NOT NULL,
            role TEXT NOT NULL
        )
        """
    )

    contas_iniciais = [
        ("admin_lab", "SenhaForteLab123!", "admin"),
        ("estudante", "DioEstudo2026!", "student"),
    ]

    for username, senha_plana, role in contas_iniciais:
        salt_hex, hash_hex = gerar_hash_senha(senha_plana)
        cursor.execute(
            """
            INSERT INTO usuarios (username, password_salt, password_hash, role)
            VALUES (?, ?, ?, ?)
            """,
            (username, salt_hex, hash_hex, role),
        )

    conn.commit()
    return conn


def autenticar_seguro(
    conn: sqlite3.Connection, username: str, password: str
) -> Optional[Tuple[int, str, str]]:
    """
    [MITIGADO] Utiliza consulta parametrizada ('?') para impedir SQL Injection
    e verifica o hash da senha em tempo constante.
    """
    if not username or not password:
        return None
    if len(username) > MAX_INPUT_LEN or len(password) > MAX_INPUT_LEN:
        return None

    cursor = conn.cursor()
    cursor.execute(
        """
        SELECT id, username, password_salt, password_hash, role
        FROM usuarios
        WHERE username = ?
        """,
        (username.strip(),),
    )
    registro = cursor.fetchone()
    if registro is None:
        return None

    user_id, db_username, salt_hex, hash_esperado, role = registro
    _, hash_calculado = gerar_hash_senha(password, bytes.fromhex(salt_hex))

    if hmac.compare_digest(hash_calculado, hash_esperado):
        return (user_id, db_username, role)

    return None


if __name__ == "__main__":
    conexao = criar_banco_seguro()
    print("=== Laboratório Local AppSec (Versão Corrigida e Parametrizada) ===")
    usuario_digitado = input("Usuário: ")
    senha_digitada = input("Senha: ")

    usuario = autenticar_seguro(conexao, usuario_digitado, senha_digitada)
    if usuario:
        print(f"Acesso autenticado com segurança: {usuario[1]} (perfil: {usuario[2]})")
    else:
        print("Credenciais inválidas.")
