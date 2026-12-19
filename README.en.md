<div align="center">

# Secure Code Review · SQL Injection and XSS

**Teaching examples of the two most common web vulnerabilities: for each one, the vulnerable version, the fixed version and a script that proves the attack working and then blocked.**

![Python](https://img.shields.io/badge/Python-3.9%2B-3776AB?style=flat-square&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-000000?style=flat-square&logo=flask&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-003B57?style=flat-square&logo=sqlite&logoColor=white)
![OWASP](https://img.shields.io/badge/OWASP-Top%2010-000000?style=flat-square&logo=owasp&logoColor=white)
[![MIT License](https://img.shields.io/badge/license-MIT-blue?style=flat-square)](LICENSE)

[🇧🇷 Português](README.md) · 🇺🇸 English

</div>

> Educational and defensive material: the goal is to learn to recognize and fix these patterns in code review. Code comments and script output are in Portuguese.

## The problem

SQL Injection and Cross-Site Scripting (XSS) have been on the OWASP Top 10 for years and keep showing up in new code,
including AI-generated code. The reason is that vulnerable code works perfectly in normal use: the login accepts the
right password, the search shows the term you typed. The flaw only appears when someone sends malicious input, and in
code review it often slips through because it "looks right". Text-only explanations don't convince anyone: you need
to **see** the attack happen.

## The solution

Small vulnerable/fixed pairs, side by side, with an executable proof for each:

| Vulnerability | Vulnerable | Fixed | Fix applied |
|---|---|---|---|
| **SQL Injection** | `sql-injection/vulnerable_login.py`: input concatenated into the query | `sql-injection/fixed_login.py` | Parameterized query (`?` placeholders) |
| **Reflected XSS** | `xss/vulnerable_search.py`: Flask with the term interpolated into the template | `xss/fixed_search.py` | Jinja2 autoescaping (CSP recommended as an extra layer) |
| **Stored / DOM XSS** | `xss/vulnerable_comments.html`: comment inserted with `innerHTML` | `xss/fixed_comments.html` | `textContent` (or DOMPurify for rich HTML) |

The scripts in `tests/` set up the scenario, fire the attack at the vulnerable version, repeat it against the fixed
one and end with an `assert`: if the behavior ever changes, the script fails instead of claiming something false.

### The vulnerabilities in brief

**SQL Injection.** User input goes straight into the SQL string. With `admin' --` as the username, the rest of the
query (the password check) becomes a comment and the login succeeds without a password; the same path allows reading,
changing or deleting data. The fix is to always use parameters, never f-strings, `.format()` or `+` with user data.

**Reflected XSS.** The search term comes back in the HTML unescaped, so a `<script>` in the URL runs in the victim's
browser (session theft, phishing, defacement). The fix is to let the template engine escape the output by passing the
data as a variable, with CSP as defense in depth.

**Stored / DOM XSS.** A saved comment is inserted with `innerHTML` and runs for every visitor of the page, no
malicious link required. The fix is `textContent` for plain text, or sanitizing with a trusted library before
inserting HTML.

## Tech stack

Python 3, SQLite (`sqlite3` from the standard library), Flask/Jinja2 and plain HTML/JavaScript.

## Results

- **Both proofs pass** (`demo_sql_injection.py` and `demo_xss.py`): the vulnerable version is exploited, the fixed one withstands the same attack and the legitimate login keeps working.
- **Runs in any terminal**, including Windows (output is forced to UTF-8).
- **A reusable code review checklist** (below).

```
=== Testando fixed_login.py ===
[fixed - login legítimo] Login legítimo funciona? True
[fixed - ataque] Ataque bloqueado, login negado (esperado)

Resultado confirmado: vulnerável explorável, corrigida resistente. ✔
```

<sub>("Testing fixed_login.py · legitimate login works? True · attack blocked, login denied (expected) · Result confirmed: vulnerable version exploitable, fixed version resistant.")</sub>

## Running it

```bash
pip install -r requirements.txt   # Flask, used by the xss/*.py examples

python tests/demo_sql_injection.py
python tests/demo_xss.py
```

The `.html` files in `xss/` open directly in a browser: `vulnerable_comments.html` runs the payload on load, and
`fixed_comments.html` shows the same payload as harmless text.

## Quick code review checklist

- [ ] Does every SQL query use parameters? No concatenation or f-strings with user input?
- [ ] Does all HTML output with user data go through the template engine's autoescaping (or an explicit escape function)?
- [ ] No `innerHTML`, `outerHTML` or `document.write` with unsanitized user data?
- [ ] Security headers configured (CSP, `X-Content-Type-Options`, `HttpOnly`/`Secure`/`SameSite` cookies)?
- [ ] Passwords stored with hash and salt (bcrypt/argon2), never in plain text?

## Project structure

```
sql-injection/
  vulnerable_login.py     string concatenation in the SQL query
  fixed_login.py          parameterized query
xss/
  vulnerable_search.py    reflected XSS (Flask, no escaping)
  fixed_search.py         fixed with Jinja2 autoescaping
  vulnerable_comments.html  stored/DOM XSS with innerHTML
  fixed_comments.html       fixed with textContent
tests/
  demo_sql_injection.py   proves the login bypass and the block
  demo_xss.py             proves the raw reflection and the escaping
```

## References

- [OWASP Top 10](https://owasp.org/www-project-top-ten/)
- [OWASP Cheat Sheet: SQL Injection Prevention](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html)
- [OWASP Cheat Sheet: Cross Site Scripting Prevention](https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html)

## License

[MIT](LICENSE).

---

<div align="center">

Made by **Roberto Belchior** · [Bit & Traço](https://any.bittracos.workers.dev)

</div>
