# Secure Code Review Project

Exemplos didáticos de vulnerabilidades web comuns — **SQL Injection**
e **Cross-Site Scripting (XSS)** — cada um com uma versão vulnerável,
uma versão corrigida, e um script executável que **prova** a
exploração e a correção.

Este material é para fins educacionais/defensivos: aprender a
reconhecer e corrigir esses padrões em code review.

## Estrutura

```
secure-code-review/
├── sql-injection/
│   ├── vulnerable_login.py   # concatenação de string na query SQL
│   └── fixed_login.py        # query parametrizada (prepared statement)
├── xss/
│   ├── vulnerable_search.py    # XSS refletido — Flask, autoescape desligado
│   ├── fixed_search.py         # XSS refletido — corrigido com autoescape do Jinja2
│   ├── vulnerable_comments.html  # XSS armazenado/DOM — innerHTML
│   └── fixed_comments.html       # XSS armazenado/DOM — textContent
└── tests/
    ├── demo_sql_injection.py   # prova o bypass de login e o bloqueio
    └── demo_xss.py             # prova o reflexo cru vs. o escape
```

## Como rodar as provas

```bash
cd secure-code-review
pip install flask   # necessário só para os exemplos de xss/*.py

python3 tests/demo_sql_injection.py
python3 tests/demo_xss.py
```

Os arquivos `.html` em `xss/` são para abrir direto no navegador
(`vulnerable_comments.html` executa o `alert`/`fetch` malicioso ao
carregar; `fixed_comments.html` mostra o payload como texto inofensivo).

## Resumo das vulnerabilidades

### SQL Injection (`sql-injection/`)
- **Causa raiz:** entrada do usuário concatenada diretamente na
  string SQL.
- **Impacto:** bypass de autenticação, leitura/alteração/exclusão de
  dados arbitrários no banco.
- **Correção:** sempre usar queries parametrizadas / prepared
  statements (placeholders como `?` ou `%s`, nunca f-string/`.format()`/`+`).

### XSS Refletido (`xss/vulnerable_search.py` → `fixed_search.py`)
- **Causa raiz:** entrada do usuário (query string) inserida no HTML
  de resposta sem escapar.
- **Impacto:** execução de JavaScript arbitrário no navegador da
  vítima (roubo de cookie/sessão, phishing, defacement).
- **Correção:** deixar o autoescape do template engine ativo (passar
  dados como variável de template, não interpolar na string do
  template) + Content-Security-Policy como defesa em profundidade.

### XSS Armazenado / DOM-based (`xss/vulnerable_comments.html` → `fixed_comments.html`)
- **Causa raiz:** conteúdo do usuário inserido via `innerHTML`.
- **Impacto:** ataque persistente — afeta todo visitante da página,
  sem precisar de um link malicioso individual.
- **Correção:** usar `textContent` para texto puro; se precisar de
  HTML rico, sanitizar com uma biblioteca confiável (ex.: DOMPurify)
  antes de inserir.

## Checklist rápido para code review

- [ ] Toda query SQL usa parâmetros/placeholders? Nenhuma
      concatenação/f-string com entrada do usuário?
- [ ] Toda saída HTML de dados do usuário passa pelo autoescape do
      template engine (ou por uma função de escape explícita)?
- [ ] Nenhum uso de `innerHTML`/`outerHTML`/`document.write` com dado
      do usuário sem sanitização?
- [ ] Headers de segurança configurados (CSP, `X-Content-Type-Options`,
      cookies com `HttpOnly`/`Secure`/`SameSite`)?
- [ ] Senhas armazenadas com hash+salt (bcrypt/argon2), nunca em
      texto puro?

## Referências

- OWASP Top 10 — https://owasp.org/www-project-top-ten/
- OWASP Cheat Sheet: SQL Injection Prevention
- OWASP Cheat Sheet: Cross Site Scripting Prevention
