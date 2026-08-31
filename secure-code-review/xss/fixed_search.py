"""
CORRIGIDO — Cross-Site Scripting (XSS Refletido)

Duas mudanças resolvem o problema:

1. Usar `render_template_string` com a entrada do usuário passada como
   VARIÁVEL do template (`{{ q }}`), não interpolada na string do
   template via f-string. Assim o autoescape do Jinja2 continua ativo
   e escapa automaticamente caracteres perigosos (`<`, `>`, `"`, `'`,
   `&`) antes de inserir no HTML.

2. Como reforço de defesa em profundidade, definir o header
   `Content-Type` explicitamente e (idealmente) uma política de
   Content-Security-Policy (CSP) que bloqueia scripts inline — assim,
   mesmo que algum outro ponto do código escape um XSS, o navegador
   ainda recusa executar o script injetado.

Com o payload `<script>alert(1)</script>`, a resposta agora mostra o
texto literal `&lt;script&gt;alert(1)&lt;/script&gt;` na página — ou
seja, aparece como TEXTO, não é executado como código.
"""

from flask import Flask, request, render_template_string

app = Flask(__name__)

TEMPLATE = """
<html>
  <body>
    <h1>Resultados para: {{ q }}</h1>
  </body>
</html>
"""


@app.route("/search")
def search():
    q = request.args.get("q", "")

    # Seguro: `q` é passado como variável de template, o autoescape do
    # Jinja2 (ativo por padrão em render_template_string) cuida do resto.
    response = render_template_string(TEMPLATE, q=q)
    return response, 200, {"Content-Type": "text/html; charset=utf-8"}


if __name__ == "__main__":
    app.run(debug=True)
