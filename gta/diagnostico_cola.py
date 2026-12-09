"""Solo lectura: tablas de la base de Airtable y su contenido (campos, estados, últimas filas)."""
import collections, os, requests
import airtable
from config import BASE

h = {"Authorization": f"Bearer {os.environ['AIRTABLE_TOKEN']}"}
r = requests.get("https://api.airtable.com/v0/meta/bases", headers=h, timeout=60)
print("Bases:", r.status_code, r.text[:600])
r = requests.get(f"https://api.airtable.com/v0/meta/bases/{BASE}/tables", headers=h, timeout=60)
print("Tablas:", r.status_code)
if r.ok:
    for t in r.json()["tables"]:
        print(f"- {t['name']} ({t['id']}): campos {[f['name'] for f in t['fields']]}")
        recs = airtable.listar(t["name"])
        print(f"  filas: {len(recs)}")
        for estado in ("Estado", "Tipo", "Formato"):
            c = collections.Counter(str(x["fields"].get(estado)) for x in recs)
            if any(k != "None" for k in c):
                print(f"  {estado}: {dict(c)}")
        if t["name"] != "Publicaciones":
            for x in recs[:12]:
                print("   ", {k: (str(v)[:70]) for k, v in x["fields"].items() if k != "Vídeo"})
else:
    print(r.text[:400])
