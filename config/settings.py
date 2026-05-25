from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
OUTPUT_DIR = BASE_DIR / "output"

CREDENTIALS_FILE = BASE_DIR / "gcp_key.json"
SPREADSHEET_ID = "1pb-3IInNV9IYFvife0OEcg5jhc3678lldyBkAJlURR4"
RAW_CSV_FILE = DATA_DIR / "responses.csv"