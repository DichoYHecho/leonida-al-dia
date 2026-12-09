"""Solo lectura: cuenta las publicaciones de Airtable por estado y tipo, y lista las últimas publicadas y las pendientes."""
import collections
import airtable
from config import T_PUB

regs = airtable.listar(T_PUB, ["Titular", "Estado", "Tipo", "Creada", "Publicada", "Para el día", "Comprobación", "Avisos", "Orden dato"])
print("Total filas:", len(regs))
c = collections.Counter((r["fields"].get("Estado"), r["fields"].get("Tipo")) for r in regs)
for k, v in sorted(c.items(), key=lambda x: str(x[0])):
    print("  ", k, v)
pub = sorted([r for r in regs if r["fields"].get("Estado") == "Publicado"], key=lambda r: r["fields"].get("Publicada") or "", reverse=True)
print("\nÚltimas 25 publicadas (fecha UTC de Publicada):")
for r in pub[:25]:
    f = r["fields"]
    print(f"  {f.get('Publicada')} | {f.get('Tipo')} | {(f.get('Titular') or '')[:60]} | {(f.get('Comprobación') or '')[:50]}")
print("\nPendientes (Por Revisar / Aprobado):")
for r in regs:
    f = r["fields"]
    if f.get("Estado") in ("Por Revisar", "Aprobado"):
        print(f"  {f.get('Estado')} | {f.get('Tipo')} | creada {f.get('Creada')} | {(f.get('Titular') or '')[:60]} | {(f.get('Avisos') or '')[:60]}")
