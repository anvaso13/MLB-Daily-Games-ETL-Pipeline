"""Pone mis datos en el fork y conserva el crédito al autor. Se ejecuta una sola vez:
    python scripts/personalizar.py "Mi Nombre" mi_usuario_de_github
"""
import re
import sys
from pathlib import Path

nombre, usuario = sys.argv[1], sys.argv[2]
ORIGINAL = "https://github.com/Stanly06/MLB-Daily-Games-ETL-Pipeline"
MIO = f"https://github.com/{usuario}/MLB-Daily-Games-ETL-Pipeline"


def cambiar(archivo, patron, nuevo, veces=1):
    ruta = Path(archivo)
    texto, n = re.subn(patron, lambda m: nuevo, ruta.read_text(encoding="utf-8"), flags=re.S)
    if n != veces:
        sys.exit(f"{archivo}: esperaba {veces} cambio(s) y encontré {n}. No se guardó este cambio.")
    ruta.write_text(texto, encoding="utf-8")
    print(f"OK  {archivo}")


# 1. El despliegue usa mi fork
cambiar("scripts/databricks_deploy.py", r'REPO_URL = "[^"]*"', f'REPO_URL = "{MIO}"')

# 2. Fuera Google Analytics del autor
cambiar("web/template.html", r"<!-- Google tag \(gtag\.js\) -->.*?gtag\('config'[^\n]*</script>\n", "")

# 3. Los enlaces del encabezado son míos, y los scripts no se identifican como el autor
cambiar("web/template.html", r'<a class="tl" href="https://github[^"]*"', f'<a class="tl" href="{MIO}"')
cambiar("web/template.html", r'<a class="tl" href="https://stanly06[^"]*"', f'<a class="tl" href="https://github.com/{usuario}"')
for script in ("web/espn.py", "web/photos.py"):
    cambiar(script, r" \(https://github\.com/Stanly06/[^)]*\)", "")

# 4. El pie muestra mi nombre y el crédito
pie = f"""<div class="creator">
    <div class="who"><span class="k">${{lang === "es" ? "Adaptado y desplegado por" : "Adapted and deployed by"}}</span><b>{nombre}</b><span class="bio">${{lang === "es" ? "Basado en el proyecto de Stanly Fernández" : "Based on the project by Stanly Fernández"}}</span></div>
    <div class="links"><a href="{MIO}" target="_blank" rel="noreferrer">GitHub</a><a href="{ORIGINAL}" target="_blank" rel="noreferrer">${{lang === "es" ? "Proyecto original" : "Original project"}}</a></div>
  </div><p>"""
cambiar("web/template.html", r'<div class="creator">\n.*?</div><p>', pie)
cambiar("web/template.html", r"Proyecto de portafolio de Stanly Fernández", "Basado en el proyecto de Stanly Fernández")
cambiar("web/template.html", r"Non-commercial portfolio project by Stanly Fernández",
        "Non-commercial, based on the project by Stanly Fernández")

print("Listo. Revisa los cambios con: git diff")
