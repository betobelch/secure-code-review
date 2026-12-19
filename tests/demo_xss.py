"""
Demo executável: prova que vulnerable_search.py reflete o payload de
XSS sem escapar (executável como script), e que fixed_search.py
escapa o mesmo payload corretamente.

Rodar com:  python3 tests/demo_xss.py
"""

import sys

# O terminal do Windows pode usar cp1252, que não tem o caractere "✔" do
# resultado final. Força UTF-8 na saída para o script rodar em qualquer terminal.
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "xss"))

import importlib

payload = "<script>alert(document.cookie)</script>"


def test_app(module_name, label):
    mod = importlib.import_module(module_name)
    client = mod.app.test_client()
    resp = client.get("/search", query_string={"q": payload})
    body = resp.get_data(as_text=True)

    contains_raw_script = "<script>alert(document.cookie)</script>" in body
    contains_escaped = "&lt;script&gt;" in body

    print(f"[{label}] payload aparece como HTML executável (<script> cru)? {contains_raw_script}")
    print(f"[{label}] payload aparece escapado (&lt;script&gt;)?          {contains_escaped}")
    return contains_raw_script


if __name__ == "__main__":
    print("=== Testando vulnerable_search.py ===")
    vuln_raw = test_app("vulnerable_search", "vulnerable")

    print()
    print("=== Testando fixed_search.py ===")
    fixed_raw = test_app("fixed_search", "fixed")

    print()
    assert vuln_raw is True, "esperado: vulnerable_search deveria refletir o <script> cru"
    assert fixed_raw is False, "esperado: fixed_search deveria escapar o <script>"
    print("Resultado confirmado: vulnerável reflete script cru, corrigida escapa. ✔")
