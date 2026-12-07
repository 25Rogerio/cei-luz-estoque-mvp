
import importlib.util
import sys
from pathlib import Path

app_file = Path(__file__).resolve().parent / "app.py"

spec = importlib.util.spec_from_file_location(
    "cei_luz_wsgi_app",
    app_file
)

if spec is None or spec.loader is None:
    raise RuntimeError("Não foi possível localizar app.py")

module = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = module
spec.loader.exec_module(module)

app = module.app
