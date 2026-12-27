# Entrance form tracker

2027 application-form status tracker for BITSAT, JEE Advanced, COMEDK, KCET, PES University, IISER IAT, IIIT Hyderabad UGEE, and IIIT Delhi.

## Live page

After GitHub Pages is enabled: https://dolananda12.github.io/entrance-form-tracker/

## Scraper backend

The Python scraper fetches official admissions pages and saves short date-related snippets plus categorized error details to status.json. It retries transient failures and uses the operating system certificate store through truststore when available; TLS certificate verification stays enabled. The GitHub Actions workflow runs it every six hours and can also be started manually from the Actions tab. The frontend keeps scrape detail off the main cards; open Scraper diagnostics for failures.

For an immediate local refresh, run run_entrance_tracker.ps1 on Windows and open http://127.0.0.1:8765.
