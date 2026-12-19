"""
VULNERÁVEL — SQL Injection (Classic / Authentication Bypass)

Este código monta a query SQL concatenando diretamente a entrada do
usuário. Um atacante pode manipular a query original inserindo SQL
arbitrário no campo de login ou senha.

Exemplo de ataque (payload no campo `username`):

    username = admin' --
    password = qualquer_coisa

A query final se torna:

    SELECT * FROM users WHERE username = 'admin' --' AND password = 'qualquer_coisa'

O "--" comenta o resto da query, então a checagem de senha é
completamente ignorada e o atacante loga como "admin" sem saber a senha.

Outro payload clássico, sem nem precisar saber um usuário válido:

    username = ' OR '1'='1
    password = ' OR '1'='1

NUNCA use f-strings, .format() ou concatenação (+) para montar SQL
com dados de entrada do usuário.
"""

import sqlite3


def login(conn: sqlite3.Connection, username: str, password: str):
    cursor = conn.cursor()

    # !!! VULNERÁVEL: concatenação direta da entrada do usuário na query !!!
    query = f"SELECT id, username FROM users WHERE username = '{username}' AND password = '{password}'"
    cursor.execute(query)

    return cursor.fetchone()
