from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from html import unescape
from urllib.request import Request, urlopen
import json
import re
from pathlib import Path

SOURCES = [
    "https://admissions.bits-pilani.ac.in/FD/FD.html",
    "https://jeeadv.ac.in/",
    "https://www.comedk.org/",
    "https://cetonline.karnataka.gov.in/kea/",
    "https://admissions.pes.edu/registration/index.html",
    "https://www.iiseradmission.in/",
    "https://ugadmissions.iiit.ac.in/",
    "https://ia.iiitd.ac.in/ia-impdates-btech.html",
]
PATTERN = re.compile(
    r".{0,100}(?:2027|application|registration|form|open|deadline|"
    r"\d{1,2}[/-](?:Jan|Feb|Mar|Apr|May|Jun)|(?:Jan|Feb|Mar|Apr|May|Jun)\s+\d{1,2}).{0,140}",
    re.I,
)

def scrape(url):
    item = {"url": url, "ok": False, "snippets": []}
    try:
        req = Request(url, headers={"User-Agent": "Mozilla/5.0 EntranceFormTracker/1.0"})
        with urlopen(req, timeout=20) as response:
            raw = response.read(1_500_000).decode("utf-8", errors="ignore")
        text = unescape(re.sub(r"<[^>]*>", " ", raw))
        text = re.sub(r"\s+", " ", text)
        for match in PATTERN.finditer(text):
            snippet = match.group(0).strip()
            if snippet and snippet not in item["snippets"]:
                item["snippets"].append(snippet)
            if len(item["snippets"]) >= 4:
                break
        item["ok"] = True
    except Exception as exc:
        item["error"] = type(exc).__name__
    item["checked_at"] = datetime.now(timezone.utc).isoformat()
    return item

def main():
    with ThreadPoolExecutor(max_workers=8) as pool:
        rows = list(pool.map(scrape, SOURCES))
    output = {"checked_at": datetime.now(timezone.utc).isoformat(), "sources": rows}
    Path("status.json").write_text(json.dumps(output, indent=2) + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()
