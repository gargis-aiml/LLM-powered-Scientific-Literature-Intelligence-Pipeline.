import json
from pathlib import Path

INPUT_FILE = Path("data/raw_json/PMC5798869.json")

OUTPUT_FOLDER = Path("data/output")
OUTPUT_FOLDER.mkdir(parents=True, exist_ok=True)

FULL_TEXT_FILE = OUTPUT_FOLDER / "PMC11728965_full_text.txt"
METHODS_FILE = OUTPUT_FOLDER / "PMC11728965_methods.txt"


with open(INPUT_FILE, "r", encoding="utf-8") as f:
    data = json.load(f)

document = data[0]["documents"][0]
passages = document["passages"]

full_text = []
methods_text = []

for passage in passages:

    text = passage.get("text", "").strip()

    if not text:
        continue

    full_text.append(text)

    section = passage.get("infons", {}).get("section_type", "").upper()

    if section == "METHODS":
        methods_text.append(text)


with open(FULL_TEXT_FILE, "w", encoding="utf-8") as f:
    f.write("\n\n".join(full_text))

with open(METHODS_FILE, "w", encoding="utf-8") as f:
    f.write("\n\n".join(methods_text))

print(f"Full text saved to: {FULL_TEXT_FILE}")
print(f"Methods saved to: {METHODS_FILE}")
print(f"Full text passages: {len(full_text)}")
print(f"Methods passages: {len(methods_text)}")
