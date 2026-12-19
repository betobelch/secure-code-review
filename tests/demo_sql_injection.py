"""
Demo executável: prova que vulnerable_login.py permite bypass de
autenticação via SQL Injection, e que fixed_login.py bloqueia o
mesmo ataque.

Rodar com:  python3 tests/demo_sql_injection.py
"""

import sqlite3
import sys

# O terminal do Windows pode usar cp1252, que não tem o caractere "✔" do
# resultado final. Força UTF-8 na saída para o script rodar em qualquer terminal.
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "sql-injection"))

import vulnerable_login
import fixed_login


def setup_db():
    conn = sqlite3.connect(":memory:")
    conn.execute("CREATE TABLE users (id INTEGER PRIMARY KEY, username TEXT, password TEXT)")
    conn.execute(
        "INSERT INTO users (username, password) VALUES ('admin', 'super_senha_secreta_123')"
    )
    conn.commit()
    return conn


def run_attack(login_fn, label):
    conn = setup_db()
    attacker_username = "admin' --"
    attacker_password = "qualquer_coisa"

    result = login_fn(conn, attacker_username, attacker_password)
    conn.close()

    if result:
        print(f"[{label}] BYPASS COM SUCESSO — logou como: {result}  <-- FALHA DE SEGURANÇA")
    else:
        print(f"[{label}] Ataque bloqueado, login negado (esperado)")
    return result


def run_legitimate_login(login_fn, label):
    conn = setup_db()
    result = login_fn(conn, "admin", "super_senha_secreta_123")
    conn.close()
    ok = result is not None
    print(f"[{label}] Login legítimo funciona? {ok}")
    return ok


if __name__ == "__main__":
    print("=== Testando vulnerable_login.py ===")
    run_legitimate_login(vulnerable_login.login, "vulnerable - login legítimo")
    vuln_result = run_attack(vulnerable_login.login, "vulnerable - ataque")

    print()
    print("=== Testando fixed_login.py ===")
    run_legitimate_login(fixed_login.login, "fixed - login legítimo")
    fixed_result = run_attack(fixed_login.login, "fixed - ataque")

    print()
    assert vuln_result is not None, "esperado: vulnerable_login deveria ser explorável"
    assert fixed_result is None, "esperado: fixed_login deveria bloquear o ataque"
    print("Resultado confirmado: vulnerável explorável, corrigida resistente. ✔")
