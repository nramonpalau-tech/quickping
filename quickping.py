import sys
import time
import urllib.request

def check_url(url):
    if not url.startswith(("http://", "https://")):
        url = "https://" + url
    start = time.time()
    try:
        req = urllib.request.Request(url, method="HEAD")
        with urllib.request.urlopen(req, timeout=5) as res:
            ms = round((time.time() - start) * 1000)
            print(f"[OK] {url} -> {res.status} ({ms} ms)")
    except Exception as e:
        print(f"[ERROR] {url} -> {e}")

if __name__ == "__main__":
    urls = sys.argv[1:] or ["https://github.com", "https://google.com"]
    for u in urls:
        check_url(u)
