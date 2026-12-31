"""Serve the HTML+JS dashboard locally. Vercel serves index.html as a static site."""
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import os

ROOT = Path(__file__).resolve().parent
os.chdir(ROOT)

if __name__ == "__main__":
    print("Carbon Atlas available at http://localhost:8501")
    ThreadingHTTPServer(("0.0.0.0", 8501), SimpleHTTPRequestHandler).serve_forever()
