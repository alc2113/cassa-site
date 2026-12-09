"""Local preview server. Serves /about from about.html the way GitHub Pages does.
Usage: python3 serve.py [port]"""
import http.server, os, sys

ROOT = os.path.dirname(os.path.abspath(__file__))

class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *a, **k):
        super().__init__(*a, directory=ROOT, **k)

    def translate_path(self, path):
        p = super().translate_path(path)
        if not os.path.isfile(p) and os.path.isfile(p.rstrip("/") + ".html"):
            return p.rstrip("/") + ".html"
        return p

    def send_head(self):
        # serve work.html for /work even though a work/ folder exists
        clean = self.path.split("?")[0].split("#")[0]
        candidate = os.path.join(ROOT, clean.strip("/") + ".html")
        if clean != "/" and not clean.endswith("/") and os.path.isfile(candidate):
            self.path = clean + ".html"
        return super().send_head()

if __name__ == "__main__":
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8765
    http.server.ThreadingHTTPServer(("127.0.0.1", port), Handler).serve_forever()
