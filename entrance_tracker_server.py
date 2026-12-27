from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from urllib.request import Request, urlopen
from html import unescape
import re
import json
import os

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

class Handler(SimpleHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/api/check":
            result = []
            for url in SOURCES:
                try:
                    req = Request(url, headers={"User-Agent": "Mozilla/5.0 entrance-calendar-source-check"})
                    with urlopen(req, timeout=12) as response:
                        raw = response.read(1_500_000).decode("utf-8", errors="ignore")
                        plain = unescape(re.sub(r"<[^>]*>", " ", raw))
                        plain = re.sub(r"\s+", " ", plain)
                        hits = []
                        pattern = r".{0,100}(?:2027|27\s+(?:May|June|April|March|February|January)|(?:May|June|April|March|February|January)\s+\d{1,2}).{0,120}"
                        for match in re.finditer(pattern, plain, re.I):
                            snippet = match.group(0).strip()
                            if snippet and snippet not in hits:
                                hits.append(snippet)
                            if len(hits) == 3:
                                break
                        result.append({"ok": 200 <= response.status < 400, "snippets": hits})
                except Exception:
                    result.append({"ok": False})
            body = json.dumps(result).encode()
            self.send_response(200)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Cache-Control", "no-store")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
            return
        if self.path == "/":
            self.path = "/entrance_tracker.html"
        super().do_GET()

os.chdir(os.path.dirname(os.path.abspath(__file__)))
ThreadingHTTPServer(("127.0.0.1", 8765), Handler).serve_forever()
