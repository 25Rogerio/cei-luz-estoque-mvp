import os
from dotenv import load_dotenv
from flask import Flask, redirect, render_template_string, request, url_for
from sqlalchemy import Column, Integer, String, create_engine
from sqlalchemy.engine.url import make_url
from sqlalchemy.orm import declarative_base, sessionmaker

load_dotenv()


def obter_database_url() -> str:
  url = os.environ.get("DATABASE_URL", "").strip().strip('"').strip("'")
  if not url:
    return "sqlite:///cei_luz_local.db"
  if url.startswith("postgres://"):
    url = "postgresql://" + url[len("postgres://") :]
  parsed = make_url(url)
  if parsed.get_backend_name() == "postgresql":
    url = parsed.set(drivername="postgresql+psycopg2").render_as_string(
        hide_password=False
    )
  return url


DATABASE_URL = obter_database_url()

engine_kwargs = {"pool_pre_ping": True}
if DATABASE_URL.startswith("sqlite"):
  engine_kwargs["connect_args"] = {"check_same_thread": False}

engine = create_engine(DATABASE_URL, **engine_kwargs)
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)
Base = declarative_base()

app = Flask(__name__)
app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY", "dev-secret-key")


class LoteModel(Base):
  __tablename__ = "lotes"

  id = Column(Integer, primary_key=True, index=True)
  insumo = Column(String(120), nullable=False)
  lote = Column(String(60), nullable=False)
  saldo = Column(Integer, nullable=False, default=0)
  vencimento = Column(String(20), nullable=False)
  status = Column(String(30), nullable=False, default="OK")


LOTES_INICIAIS = [
    {
        "insumo": "Arroz Agulhinha 5kg",
        "lote": "L2026-01",
        "saldo": 18,
        "vencimento": "2026-12-20",
        "status": "OK",
    },
    {
        "insumo": "Macarrão",
        "lote": "L2026-06",
        "saldo": 13,
        "vencimento": "2027-02-25",
        "status": "OK",
    },
    {
        "insumo": "Fórmula Infantil Fase 1",
        "lote": "L2026-04",
        "saldo": 12,
        "vencimento": "2027-03-15",
        "status": "OK",
    },
]


def init_db():
  Base.metadata.create_all(bind=engine)
  db = SessionLocal()
  try:
    if db.query(LoteModel).count() == 0:
      for item in LOTES_INICIAIS:
        db.add(LoteModel(**item))
      db.commit()
  except Exception:
    db.rollback()
    raise
  finally:
    db.close()


HTML = """<!doctype html>
<html lang="pt-br">
<head>
  <meta charset="utf-8">
  <title>CEI Luz – Controle de Despensa</title>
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
    body.alto-contraste th { background: #ffff00; color: #000000; }
    body.alto-contraste td { border-color: #ffff00; }
    body.alto-contraste input, body.alto-contraste button { background: #000000; color: #ffff00; border: 2px solid #ffff00; }
    .fonte-ampliada { font-size: 20px; }
  </style>
</head>
<body>
  <main id="conteudo-principal" aria-label="Controle de Despensa CEI Luz">
    <h1>CEI Luz – Controle de Despensa (MVP)</h1>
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
  db = SessionLocal()
  try:
    registos = db.query(LoteModel).all()
    ordenados = sorted(registos, key=lambda x: x.vencimento)
    return render_template_string(HTML, lotes=ordenados)
  finally:
    db.close()


@app.route("/add", methods=["POST"])
def add():
  saldo = int(request.form["saldo"])
  if saldo > 0:
    db = SessionLocal()
    try:
      novo_lote = LoteModel(
          insumo=request.form["insumo"].strip(),
          lote=request.form["lote"].strip(),
          saldo=saldo,
          vencimento=request.form["vencimento"].strip(),
          status="OK",
      )
      db.add(novo_lote)
      db.commit()
    except Exception:
      db.rollback()
      raise
    finally:
      db.close()
  return redirect(url_for("index"))


if __name__ == "__main__":
  init_db()
  debug_mode = os.environ.get("FLASK_ENV") == "development"
  port = int(os.environ.get("PORT", 5000))
  app.run(host="0.0.0.0", port=port, debug=debug_mode)