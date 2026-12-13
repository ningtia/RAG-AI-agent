import json
import requests
from boe_rag.config import BOE_API_BASE, LAWS, DATA_RAW


def fetch(url, accept):
    resp = requests.get(url, headers={"Accept": accept}, timeout=60)
    resp.raise_for_status()
    return resp


def main():
    DATA_RAW.mkdir(parents=True, exist_ok=True)  

    for name, law_id in LAWS.items():
        base = f"{BOE_API_BASE}/id/{law_id}"

        # ---- 1. 全文 XML ----
        resp = fetch(f"{base}/texto", "application/xml")
        xml_path = DATA_RAW / f"{name}.xml"
        xml_path.write_bytes(resp.content)
        print(xml_path.name, xml_path.stat().st_size, "bytes")

        # ---- 2. 目录 JSON ----
        resp = fetch(f"{base}/texto/indice", "application/json")
        json_path = DATA_RAW / f"{name}_indice.json"
        with open(json_path, "w", encoding="utf-8") as f:
            json.dump(resp.json(), f, ensure_ascii=False, indent=2)
        print(json_path.name, json_path.stat().st_size, "bytes")


if __name__ == "__main__":
    main()