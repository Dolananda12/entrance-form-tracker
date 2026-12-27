"""Shared official-page fetcher with actionable failure diagnostics."""
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from html.parser import HTMLParser
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen
import re
import socket
import ssl
import time
try:
    import truststore
    truststore.inject_into_ssl()
    CERTIFICATE_STORE = "system"
except ImportError:
    CERTIFICATE_STORE = "python-default"

SOURCES = [
    # The BITS owned admissions alias serves the same First Degree portal with a valid chain.
    "https://www.bitsadmission.com/FD/FD.html",
    "https://jeeadv.ac.in/",
    "https://www.comedk.org/",
    "https://cetonline.karnataka.gov.in/kea/",
    "https://admissions.pes.edu/registration/index.html",
    "https://www.iiseradmission.in/",
    # IIIT Hyderabad's main institutional domain links to the official UG admissions system.
    "https://www.iiit.ac.in/undergraduate-admissions-2/ugee/",
    "https://ia.iiitd.ac.in/ia-impdates-btech.html",
]
PATTERN = re.compile(
    r".{0,90}(?:2027|application|registration|form|open|deadline|"
    r"\d{1,2}[/-](?:Jan|Feb|Mar|Apr|May|Jun)|(?:Jan|Feb|Mar|Apr|May|Jun)\s+\d{1,2}).{0,110}",
    re.I,
)

class VisibleText(HTMLParser):
    """Collect readable page text while excluding scripts and styles."""
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.parts = []
        self.skip_depth = 0
    def handle_starttag(self, tag, attrs):
        if tag.lower() in {"script", "style", "noscript", "svg"}:
            self.skip_depth += 1
    def handle_endtag(self, tag):
        if tag.lower() in {"script", "style", "noscript", "svg"} and self.skip_depth:
            self.skip_depth -= 1
    def handle_data(self, data):
        if not self.skip_depth and data.strip():
            self.parts.append(data.strip())

def describe_error(exc):
    """Return a concise category and the underlying reason, not just class name."""
    if isinstance(exc, HTTPError):
        code = exc.code
        reason = str(exc.reason or "HTTP error")
        category = "rate_limited" if code == 429 else ("server_error" if code >= 500 else "http_error")
        return {"category": category, "message": f"HTTP {code}: {reason}", "http_status": code}

    reason = exc.reason if isinstance(exc, URLError) else exc
    if isinstance(reason, socket.gaierror):
        category = "dns"
        message = f"DNS lookup failed: {reason}"
    elif isinstance(reason, (TimeoutError, socket.timeout)):
        category = "timeout"
        message = f"Connection timed out: {reason}"
    elif isinstance(reason, ssl.SSLError):
        category = "tls"
        message = f"TLS handshake/certificate error: {reason}"
    elif isinstance(reason, (ConnectionResetError, ConnectionRefusedError, BrokenPipeError)):
        category = "connection"
        message = f"Connection failed: {reason}"
    elif isinstance(exc, URLError):
        category = "url_error"
        message = f"URL/network error ({type(reason).__name__}): {reason}"
    else:
        category = "unexpected"
        message = f"{type(exc).__name__}: {exc}"

    return {"category": category, "message": str(message)[:500]}

def fetch_one(url, attempts=2, timeout=25):
    item = {"url": url, "ok": False, "snippets": [], "attempts": 0}
    for attempt in range(1, attempts + 1):
        item["attempts"] = attempt
        try:
            req = Request(url, headers={
                "User-Agent": "Mozilla/5.0 (compatible; EntranceFormTracker/1.1; +https://github.com/Dolananda12/entrance-form-tracker)",
                "Accept": "text/html,application/xhtml+xml,application/pdf;q=0.8,*/*;q=0.5",
            })
            with urlopen(req, timeout=timeout) as response:
                item["http_status"] = response.status
                content_type = response.headers.get("Content-Type", "")
                raw = response.read(2_000_000)
            if "text/html" in content_type or not content_type:
                html = raw.decode("utf-8", errors="replace")
                parser = VisibleText()
                parser.feed(html)
                text = re.sub(r"\s+", " ", " ".join(parser.parts))
                for match in PATTERN.finditer(text):
                    snippet = match.group(0).strip()
                    if snippet and snippet not in item["snippets"]:
                        item["snippets"].append(snippet[:240])
                    if len(item["snippets"]) >= 4:
                        break
            item["ok"] = True
            item["content_type"] = content_type[:120]
            item["checked_at"] = datetime.now(timezone.utc).isoformat()
            return item
        except (HTTPError, URLError, OSError, ValueError) as exc:
            item["error"] = describe_error(exc)
            transient = item["error"]["category"] in {"timeout", "connection", "server_error", "rate_limited", "url_error"}
            if attempt < attempts and transient:
                time.sleep(attempt * 1.5)
            else:
                break
        except Exception as exc:
            item["error"] = describe_error(exc)
            break

    item["checked_at"] = datetime.now(timezone.utc).isoformat()
    return item

def scrape_all():
    with ThreadPoolExecutor(max_workers=4) as pool:
        rows = list(pool.map(fetch_one, SOURCES))
    return {
        "checked_at": datetime.now(timezone.utc).isoformat(),
        "certificate_store": CERTIFICATE_STORE,
        "sources": rows,
    }
