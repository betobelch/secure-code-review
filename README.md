<div align="center">

# Secure Code Review · SQL Injection e XSS

**Exemplos didáticos das duas falhas web mais comuns: para cada uma, a versão vulnerável, a versão corrigida e um script que prova o ataque funcionando e depois bloqueado.**

![Python](https://img.shields.io/badge/Python-3.9%2B-3776AB?style=flat-square&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-000000?style=flat-square&logo=flask&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-003B57?style=flat-square&logo=sqlite&logoColor=white)
![OWASP](https://img.shields.io/badge/OWASP-Top%2010-000000?style=flat-square&logo=owasp&logoColor=white)
[![Licença MIT](https://img.shields.io/badge/licen%C3%A7a-MIT-blue?style=flat-square)](LICENSE)

🇧🇷 Português · [🇺🇸 English](README.en.md)

</div>

> Material educacional e defensivo: o objetivo é aprender a reconhecer e corrigir esses padrões em code review.

## O problema

SQL Injection e Cross-Site Scripting (XSS) estão no OWASP Top 10 há anos e continuam aparecendo em código novo,
inclusive em código gerado por IA. O motivo é que o código vulnerável funciona perfeitamente no uso normal: o login
aceita a senha certa, a busca mostra o termo pesquisado. A falha só aparece quando alguém manda uma entrada
maliciosa, e em code review é comum ela passar despercebida porque "parece certo". Explicações só em texto não
convencem: é preciso **ver** o ataque acontecer.

## A solução

Pares vulnerável/corrigido, pequenos e lado a lado, com uma prova executável para cada um:

| Falha | Vulnerável | Corrigido | Correção aplicada |
|---|---|---|---|
| **SQL Injection** | `sql-injection/vulnerable_login.py`: entrada concatenada na query | `sql-injection/fixed_login.py` | Query parametrizada (placeholders `?`) |
| **XSS refletido** | `xss/vulnerable_search.py`: Flask com o termo interpolado no template | `xss/fixed_search.py` | Autoescape do Jinja2 (CSP recomendada como reforço) |
| **XSS armazenado / DOM** | `xss/vulnerable_comments.html`: comentário inserido com `innerHTML` | `xss/fixed_comments.html` | `textContent` (ou DOMPurify para HTML rico) |

Os scripts em `tests/` montam o cenário, disparam o ataque contra a versão vulnerável, repetem contra a corrigida e
terminam com um `assert`: se o comportamento mudar, o script falha em vez de afirmar algo falso.

### Resumo das falhas

**SQL Injection.** A entrada do usuário vai direto para a string SQL. Com `admin' --` no usuário, o resto da query
(a checagem da senha) vira comentário e o login é aceito sem senha; o mesmo caminho permite ler, alterar ou apagar dados. A correção é sempre usar parâmetros, nunca
f-string, `.format()` ou `+` com dado do usuário.

**XSS refletido.** O termo da busca volta no HTML sem escape, e um `<script>` na URL roda no navegador da vítima
(roubo de sessão, phishing, desfiguração). A correção é deixar o template escapar a saída, passando o dado como
variável, com CSP como defesa em profundidade.

**XSS armazenado / DOM.** Um comentário salvo é inserido com `innerHTML` e executa para todo visitante da página, sem
precisar de link malicioso. A correção é `textContent` para texto puro, ou sanitizar com uma biblioteca confiável
antes de inserir HTML.

## Tecnologias

Python 3, SQLite (`sqlite3` da biblioteca padrão), Flask/Jinja2 e HTML/JavaScript puro.

## Resultado

- **As duas provas passam** (`demo_sql_injection.py` e `demo_xss.py`): a versão vulnerável é explorada, a corrigida resiste ao mesmo ataque e o login legítimo continua funcionando.
- **Roda em qualquer terminal**, inclusive no Windows (a saída é forçada para UTF-8).
- **Checklist de code review** pronto para reutilizar (abaixo).

```
=== Testando fixed_login.py ===
[fixed - login legítimo] Login legítimo funciona? True
[fixed - ataque] Ataque bloqueado, login negado (esperado)

Resultado confirmado: vulnerável explorável, corrigida resistente. ✔
```

## Como rodar

```bash
pip install -r requirements.txt   # Flask, usado pelos exemplos de xss/*.py

python tests/demo_sql_injection.py
python tests/demo_xss.py
```

Os arquivos `.html` em `xss/` abrem direto no navegador: `vulnerable_comments.html` executa o payload ao carregar, e
`fixed_comments.html` mostra o mesmo payload como texto inofensivo.

## Checklist rápido para code review

- [ ] Toda query SQL usa parâmetros? Nenhuma concatenação ou f-string com entrada do usuário?
- [ ] Toda saída HTML com dados do usuário passa pelo autoescape do template (ou por uma função de escape explícita)?
- [ ] Nenhum `innerHTML`, `outerHTML` ou `document.write` com dado do usuário sem sanitização?
- [ ] Cabeçalhos de segurança configurados (CSP, `X-Content-Type-Options`, cookies `HttpOnly`/`Secure`/`SameSite`)?
- [ ] Senhas guardadas com hash e salt (bcrypt/argon2), nunca em texto puro?

## Estrutura

```
sql-injection/
  vulnerable_login.py     concatenação de string na query SQL
  fixed_login.py          query parametrizada
xss/
  vulnerable_search.py    XSS refletido (Flask, sem escape)
  fixed_search.py         corrigido com o autoescape do Jinja2
  vulnerable_comments.html  XSS armazenado/DOM com innerHTML
  fixed_comments.html       corrigido com textContent
tests/
  demo_sql_injection.py   prova o bypass de login e o bloqueio
  demo_xss.py             prova o reflexo cru e o escape
```

## Referências

- [OWASP Top 10](https://owasp.org/www-project-top-ten/)
- [OWASP Cheat Sheet: SQL Injection Prevention](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html)
- [OWASP Cheat Sheet: Cross Site Scripting Prevention](https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html)

## Licença

[MIT](LICENSE).

---

<div align="center">

Feito por **Roberto Belchior** · [Bit & Traço](https://any.bittracos.workers.dev)

</div>
