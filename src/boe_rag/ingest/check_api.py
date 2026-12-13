import requests
from boe_rag.config import BOE_API_BASE, LAWS

for name, law_id in LAWS.items():
    url = f"{BOE_API_BASE}/id/{law_id}/metadatos"
    resp = requests.get(url, headers={"Accept": "application/json"}, timeout=30)
    resp.raise_for_status()
    data = resp.json()
    titulo = data["data"][0]["titulo"]
    fecha_actualizacion = data["data"][0]["fecha_actualizacion"]
    print({law_id: {"titulo": titulo, "fecha_actualizacion": fecha_actualizacion}})