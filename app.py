from flask import Flask, render_template_string, request, redirect, url_for

app = Flask(__name__)

lotes = [
    {"id": 1, "insumo": "Arroz Agulhinha 5kg", "lote": "L2026-01", "saldo": 18, "vencimento": "2026-12-20", "status": "Atenção"},
    {"id": 2, "insumo": "Macarrão", "lote": "L2026-06", "saldo": 13, "vencimento": "2027-02-25", "status": "OK"},
    {"id": 3, "insumo": "Fórmula Infantil Fase 1", "lote": "L2026-04", "saldo": 12, "vencimento": "2027-03-15", "status": "OK"},
]

HTML = """
<!doctype html>
<html lang="pt-br">
<head>
  <meta charset="utf-8">
  <title>CEI Luz — Controle de Despensa</title>
  <style>
    body { font-family: Arial, sans-serif; margin: 24px; background: #f8fafc; color: #0f172a; font-size: 16px; }
    .barra-acessibilidade { display: flex; gap: 10px; flex-wrap: wrap; margin-bottom: 16px; }
    table { width: 100%; border-collapse: collapse; background: #fff; margin-top: 16px; }
    th, td { border: 1px solid #475569; padding: 10px; text-align: left; }
    th { background: #1e293b; color: #fff; }
    form { display: flex; gap: 8px; flex-wrap: wrap; background: #fff; padding: 12px; border: 1px solid #475569; }
    button { padding: 8px 14px; min-height: 44px; min-width: 44px; cursor: pointer; font-weight: bold; }
    body.alto-contraste { background: #000000; color: #ffff00; }
    body.alto-contraste form, body.alto-contraste table { background: #000000; color: #ffff00; border-color: #ffff00; }
    body.alto-contraste th { background: #ffff00; color: #000000; border-color: #ffff00; }
    body.alto-contraste td { border-color: #ffff00; }
    body.alto-contraste input, body.alto-contraste button { background: #000000; color: #ffff00; border: 2px solid #ffff00; }
    .fonte-ampliada { font-size: 20px; }
  </style>
</head>
<body>
  <main id="conteudo-principal" aria-label="Controle de Despensa CEI Luz">
    <h1>CEI Luz — Controle de Despensa (MVP)</h1>
    <p>Fluxo operacional: cadastro de lotes, saldo e ordenação por validade (PVPS).</p>

    <div class="barra-acessibilidade" role="region" aria-label="Controles de acessibilidade">
      <button id="btn-contraste" type="button" aria-pressed="false" onclick="alternarContraste()">
        Ativar Alto Contraste
      </button>
      <button id="btn-fonte" type="button" aria-pressed="false" onclick="alternarFonte()">
        Aumentar Fonte
      </button>
    </div>

    <form method="post" action="/add">
      <input name="insumo" aria-label="Insumo" placeholder="Insumo (ex.: Feijão Carioca)" required>
      <input name="lote" aria-label="Lote" placeholder="Lote (ex.: L2026-09)" required>
      <input name="saldo" type="number" min="1" aria-label="Saldo" placeholder="Saldo" required>
      <input name="vencimento" type="date" aria-label="Validade" required>
      <button type="submit">Cadastrar Lote</button>
    </form>

    <table>
      <thead>
        <tr><th>Insumo</th><th>Lote</th><th>Saldo</th><th>Validade</th><th>Status PVPS</th></tr>
      </thead>
      <tbody>
        {% for item in lotes %}
        <tr>
          <td>{{ item.insumo }}</td>
          <td>{{ item.lote }}</td>
          <td>{{ item.saldo }}</td>
          <td>{{ item.vencimento }}</td>
          <td>
            {% if item.status == "Atenção" %}
              ⚠ Atenção (Vencimento próximo)
            {% else %}
              ✓ OK (Dentro do prazo)
            {% endif %}
          </td>
        </tr>
        {% endfor %}
      </tbody>
    </table>
  </main>

  <script>
    function alternarContraste() {
      const ativo = document.body.classList.toggle("alto-contraste");
      const btn = document.getElementById("btn-contraste");
      btn.setAttribute("aria-pressed", String(ativo));
      btn.textContent = ativo ? "Desativar Alto Contraste" : "Ativar Alto Contraste";
    }
    function alternarFonte() {
      const ativa = document.body.classList.toggle("fonte-ampliada");
      const btn = document.getElementById("btn-fonte");
      btn.setAttribute("aria-pressed", String(ativa));
      btn.textContent = ativa ? "Fonte Padrão" : "Aumentar Fonte";
    }
  </script>
</body>
</html>
"""

@app.route("/")
def index():
    ordenados = sorted(lotes, key=lambda x: x["vencimento"])
    return render_template_string(HTML, lotes=ordenados)

@app.route("/add", methods=["POST"])
def add():
    saldo = int(request.form["saldo"])
    if saldo > 0:
        lotes.append({
            "id": len(lotes) + 1,
            "insumo": request.form["insumo"],
            "lote": request.form["lote"],
            "saldo": saldo,
            "vencimento": request.form["vencimento"],
            "status": "OK",
        })
    return redirect(url_for("index"))

if __name__ == "__main__":
    app.run(debug=True)
