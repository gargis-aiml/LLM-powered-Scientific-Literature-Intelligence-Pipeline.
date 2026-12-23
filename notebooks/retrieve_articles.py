import json
import os
import time
import requests
import pandas as pd
from tqdm import tqdm
print("SCRIPT STARTED")
from config import PMC_IDS, BIOC_URL

SAVE_DIR = "data/raw_json"
METADATA_DIR = "data/metadata"

os.makedirs(SAVE_DIR, exist_ok=True)
os.makedirs(METADATA_DIR, exist_ok=True)

print("SCRIPT STARTED")
def download_article(pmcid):

    url = BIOC_URL.format(pmcid)

    try:
        response = requests.get(url, timeout=30)

        if response.status_code != 200:
            return False, response.status_code, "HTTP Error"

        try:
            data = response.json()
        except ValueError:
            return False, response.status_code, "API returned non-JSON response"

        output_file = os.path.join(
            SAVE_DIR,
            f"{pmcid}.json"
        )

        with open(output_file, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)

        return True, response.status_code, ""

    except Exception as e:
        return False, None, str(e)


def main():

    success = 0
    failed_downloads = []

    print(f"Downloading {len(PMC_IDS)} articles...")

    for pmcid in tqdm(PMC_IDS):

        print(f"\nDownloading {pmcid}")

        success_flag, status_code, error = download_article(pmcid)

        if success_flag:
            success += 1
        else:
            failed_downloads.append({
                "PMCID": pmcid,
                "HTTP_Status": status_code,
                "Error": error
            })

        time.sleep(0.4)

    print(f"\nDownloaded {success}/{len(PMC_IDS)} articles")

    if failed_downloads:

        df = pd.DataFrame(failed_downloads)

        output_csv = os.path.join(
            METADATA_DIR,
            "failed_downloads.csv"
        )

        df.to_csv(output_csv, index=False)

        print(f"\nFailure log saved to {output_csv}")


if __name__ == "__main__":
    main()
