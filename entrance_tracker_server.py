from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from scraper import scrape_all
import json
import os

class Handler(SimpleHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/api/check":
            body = json.dumps(scrape_all()).encode()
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
