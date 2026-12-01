"""Alterna el README del perfil: un tema distinto cada hora, en orden.

El tema se calcula a partir de la hora actual. Así, si GitHub retrasa u omite
una ejecución, la siguiente vuelve a poner el tema que corresponde.
"""
import re
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
VARIANTS = ROOT / "README-variants"

# Orden de la rotación. Un .md nuevo en README-variants/ se agrega al final.
ORDER = ["personal", "catppuccin", "tokyonight", "gruvbox", "monokai", "oregon", "nord"]

found = {path.stem: path for path in VARIANTS.glob("*.md")}
themes = [name for name in ORDER if name in found]
themes += sorted(set(found) - set(ORDER))

if not themes:
    raise SystemExit("No se encontraron README alternativos.")

hour = int(time.time() // 3600)
selected = themes[hour % len(themes)]
content = found[selected].read_text(encoding="utf-8")

# Las variantes usan ../assets (se ven bien dentro de su carpeta).
# En el README principal, que está en la raíz, la ruta debe ser ./assets
content = re.sub(r'(src=")\.\./(assets)', r"\1./\2", content)

# No publicar un README con imágenes locales que no existan
missing = [p for p in re.findall(r'src="\./([^"]+)"', content) if not (ROOT / p).is_file()]
if missing:
    raise SystemExit(f"Faltan imágenes de '{selected}': {', '.join(missing)}")

(ROOT / "README.md").write_text(content, encoding="utf-8")
print(f"README activo: {selected}")
