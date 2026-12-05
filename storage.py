import json
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
DATA_FILE = DATA_DIR / "donations.json"


def load_donations():
    DATA_DIR.mkdir(parents=True, exist_ok=True)

    if not DATA_FILE.exists():
        return []

    try:
        with DATA_FILE.open("r", encoding="utf-8") as file:
            data = json.load(file)

        if not isinstance(data, list):
            raise ValueError("Donation data must be a JSON list.")

        return data

    except json.JSONDecodeError as error:
        raise RuntimeError(
            "The donation data file contains invalid JSON."
        ) from error


def save_donations(donations):
    DATA_DIR.mkdir(parents=True, exist_ok=True)

    temporary_file = DATA_FILE.with_suffix(".tmp")

    with temporary_file.open("w", encoding="utf-8") as file:
        json.dump(donations, file, indent=4)

    temporary_file.replace(DATA_FILE)
