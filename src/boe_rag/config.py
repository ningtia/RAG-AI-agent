import os
from pathlib import Path
from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parents[2]

DATA_RAW = ROOT / "data" / "raw"
DATA_PROCESSED = ROOT / "data" / "processed"

BOE_API_BASE = "https://www.boe.es/datosabiertos/api/legislacion-consolidada"
LAWS = {
    "LO_4_2000": "BOE-A-2000-544",       # Ley Orgánica 4/2000（外国人法）
    "RD_1155_2024": "BOE-A-2024-24099",  # Reglamento de Extranjería（2024 新条例）
}

load_dotenv(ROOT / ".env")
LLM_API_KEY = os.getenv("LLM_API_KEY")