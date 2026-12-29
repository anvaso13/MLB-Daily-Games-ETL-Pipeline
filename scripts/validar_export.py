"""Decide si el export de Databricks se puede publicar.  python validar_export.py mlb_web_data.json 8"""
import json
import sys
from datetime import datetime, timezone

data = json.load(open(sys.argv[1], encoding="utf-8"))
max_dias = int(sys.argv[2])
problemas = []

edad = datetime.now(timezone.utc) - datetime.fromisoformat(data["meta"]["generated_at"])
if edad.days > max_dias:
    problemas.append(f"export viejo: {edad.days} dias")

for tabla in ("teams", "games", "batting", "pitching", "quality"):
    if not data[tabla]["rows"]:
        problemas.append(f"tabla vacia: {tabla}")

q = data["quality"]
i = {c: n for n, c in enumerate(q["cols"])}
for fila in q["rows"]:
    if fila[i["severity"]] == "CRITICAL" and fila[i["status"]] == "FAIL":
        problemas.append(f"calidad critica: {fila[i['check_id']]}")

if problemas:
    sys.exit("No se publica -> " + "; ".join(problemas))
print("Export valido. Datos hasta", data["meta"]["last_game_date"])
