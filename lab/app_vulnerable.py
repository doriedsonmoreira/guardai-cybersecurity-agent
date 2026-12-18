"""
LABORATÓRIO EDUCACIONAL DE APPSEC (VERSÃO VULNERÁVEL - APENAS ESTUDO LOCAL)
---------------------------------------------------------------------------
Este arquivo demonstra intencionalmente a falha de SQL Injection (CWE-89)
causada pela concatenação direta da entrada do usuário na consulta SQL.
NUNCA utilize este padrão em sistemas reais.
Veja a versão corrigida e mitigada em: lab/app.py
"""

import sqlite3


def criar_banco_laboratorio() -> sqlite3.Connection:
    """Cria um banco SQLite em memória apenas para simulação local."""
    conn = sqlite3.connect(":memory:")
    cursor = conn.cursor()
    cursor.execute(
        """
        CREATE TABLE usuarios (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL UNIQUE,
            password TEXT NOT NULL,
            role TEXT NOT NULL
        )
        """
    )
    cursor.execute(
        "INSERT INTO usuarios (username, password, role) VALUES ('admin_lab', 'SenhaForteLab123!', 'admin')"
    )
    cursor.execute(
        "INSERT INTO usuarios (username, password, role) VALUES ('estudante', 'DioEstudo2026!', 'student')"
    )
    conn.commit()
    return conn


def autenticar_vulneravel(conn: sqlite3.Connection, username: str, password: str):
    """
    [VULNERÁVEL] Monta o comando SQL juntando diretamente o que foi digitado.
    Qualquer aspa simples ou operador SQL altera a lógica da consulta.
    """
    cursor = conn.cursor()
    query = (
        f"SELECT id, username, role FROM usuarios "
        f"WHERE username = '{username}' AND password = '{password}'"
    )
    cursor.execute(query)
    return cursor.fetchone()


if __name__ == "__main__":
    conexao = criar_banco_laboratorio()
    print("=== Laboratório Local AppSec (Versão Vulnerável) ===")
    usuario_digitado = input("Usuário: ")
    senha_digitada = input("Senha: ")

    usuario = autenticar_vulneravel(conexao, usuario_digitado, senha_digitada)
    if usuario:
        print(f"Acesso concedido ao perfil de laboratório: {usuario[1]} (perfil: {usuario[2]})")
    else:
        print("Credenciais inválidas.")
