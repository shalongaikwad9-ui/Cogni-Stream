
import json
from pathlib import Path

# Project root directory
BASE_DIR = Path(__file__).resolve().parents[3]

DATA_DIR = BASE_DIR / "data" / "raw"


def read_json(filename):
    """Read records from a JSON file."""

    file_path = DATA_DIR / filename

    if not file_path.exists():
        return []

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            return json.load(file)

    except json.JSONDecodeError as error:
        raise ValueError(
            f"Invalid JSON in {filename}: {error}"
        ) from error


def write_json(filename, data):
    """Write records into a JSON file."""

    file_path = DATA_DIR / filename

    DATA_DIR.mkdir(parents=True, exist_ok=True)

    with open(file_path, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)

    return True


def get_all_data():
    """Load all project data."""

    return {
        "events": read_json("events.json"),
        "commits": read_json("commits.json"),
        "messages": read_json("messages.json")
    }
