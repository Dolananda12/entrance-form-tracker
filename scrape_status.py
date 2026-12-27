"""Fetch admissions pages and write status.json for GitHub Pages."""
import json
from pathlib import Path
from scraper import scrape_all

def main():
    snapshot = scrape_all()
    Path("status.json").write_text(json.dumps(snapshot, indent=2) + "\n", encoding="utf-8")
    failed = [row for row in snapshot["sources"] if not row["ok"]]
    for row in failed:
        error = row.get("error", {})
        print(f"FAIL {row['url']} [{error.get('category', 'unknown')}]: {error.get('message', 'no details')}")
    print(f"Scraped {len(snapshot['sources'])} sources: {len(snapshot['sources'])-len(failed)} ok, {len(failed)} failed.")

if __name__ == "__main__":
    main()
