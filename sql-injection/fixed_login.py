"""
CORRIGIDO — SQL Injection

A correção usa uma "prepared statement" (query parametrizada): os
valores do usuário são passados separadamente da string SQL, via
placeholders (`?` no sqlite3). O driver do banco trata esses valores
sempre como DADOS, nunca como parte do comando SQL — então não importa
o que o atacante coloque em `username` ou `password`, é impossível
"escapar" da query.

Nota de bônus: este exemplo também mantém o mesmo formato do exemplo
vulnerável para fins didáticos (comparação de senha em texto puro).
Em produção, senhas NUNCA devem ser armazenadas/comparadas em texto
puro — use um hash com salt (ex.: bcrypt, argon2, scrypt) e compare o
hash. Isso é uma vulnerabilidade separada (armazenamento inseguro de
credenciais), não SQL Injection, mas vale citar.
"""

import sqlite3


def login(conn: sqlite3.Connection, username: str, password: str):
    cursor = conn.cursor()

    # Query parametrizada — os "?" são placeholders, não interpolação de string
    query = "SELECT id, username FROM users WHERE username = ? AND password = ?"
    cursor.execute(query, (username, password))

    return cursor.fetchone()
