"""Download the NVD records of every CVE listed in the CISA KEV catalogue.

Source: NVD CVE API 2.0 (https://nvd.nist.gov/developers/vulnerabilities).
The `hasKev` filter returns only CVEs that appear in the KEV catalogue.
No API key needed (public rate limit: 5 requests / 30 s).

Output: data/raw/nvd_kev.json (raw API answer, not edited).
Run with:  uv run python scripts/get_nvd.py
"""
import json
import time
import urllib.request
from pathlib import Path

API_URL = "https://services.nvd.nist.gov/rest/json/cves/2.0"
PAGE_SIZE = 2000
OUT_PATH = Path("data/raw/nvd_kev.json")


def fetch_page(start_index: int) -> dict:
    url = f"{API_URL}?hasKev&resultsPerPage={PAGE_SIZE}&startIndex={start_index}"
    with urllib.request.urlopen(url, timeout=120) as response:
        return json.load(response)


def main() -> None:
    vulnerabilities, start, total = [], 0, None
    while total is None or start < total:
        page = fetch_page(start)
        total = page["totalResults"]
        vulnerabilities += page["vulnerabilities"]
        start += PAGE_SIZE
        print(f"{len(vulnerabilities)} / {total} CVE downloaded")
        if start < total:
            time.sleep(6)  # stay under the public rate limit

    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUT_PATH.write_text(json.dumps({"totalResults": total, "vulnerabilities": vulnerabilities}))
    print(f"Saved to {OUT_PATH}")


if __name__ == "__main__":
    main()
