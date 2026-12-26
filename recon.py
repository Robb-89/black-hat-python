import socket
import re
import requests
from urllib.parse import urlparse, urljoin
from bs4 import BeautifulSoup, Comment

HEADERS = {"User-Agent": "Mozilla/5.0 (recon-scanner)"}

# patterns worth flagging inside JS files
INTERESTING = re.compile(
    r'(/api/[\w/.\-]+|https?://[\w.\-]+|[\w.\-]+@[\w.\-]+\.\w+|'
    r'api[_-]?key|secret|token|authorization|aws_access_key_id|BEGIN RSA)',
    re.IGNORECASE,
)

targets = [
    "https://www.example.com",
    # add more in-scope URLs here
]

def scan(website, out):
    hostname = urlparse(website).netloc

    def log(line=""):
        print(line)
        out.write(line + "\n")

    log(f"\n{'='*60}\n[*] TARGET: {website}\n{'='*60}")

    # DNS
    try:
        ip = socket.gethostbyname(hostname)
        log(f"[*] Resolves to: {ip}")
    except socket.gaierror as e:
        log(f"[!] DNS failed: {e}")
        return

    # fetch
    try:
        r = requests.get(website, headers=HEADERS, timeout=10)
    except requests.exceptions.RequestException as e:
        log(f"[!] Request failed: {e}")
        return

    log(f"[*] Status: {r.status_code}")
    for h in ("Server", "X-Powered-By", "X-AspNet-Version"):
        if h in r.headers:
            log(f"[*] {h}: {r.headers[h]}")

    soup = BeautifulSoup(r.text, "html.parser")

    # links, split by scope, deduped
    internal, external = set(), set()
    for a in soup.find_all("a"):
        href = a.get("href")
        if not href:
            continue
        full = urljoin(website, href)
        if urlparse(full).netloc == hostname:
            internal.add(full)
        else:
            external.add(full)
    log(f"\n[*] Internal links ({len(internal)}):")
    for u in sorted(internal):
        log(f"    {u}")
    log(f"[*] External links ({len(external)}):")
    for u in sorted(external):
        log(f"    {u}")

    # forms
    forms = soup.find_all("form")
    log(f"\n[*] Forms ({len(forms)}):")
    for f in forms:
        action = urljoin(website, f.get("action") or "")
        method = (f.get("method") or "GET").upper()
        inputs = [i.get("name") for i in f.find_all("input") if i.get("name")]
        log(f"    [{method}] {action}  inputs={inputs}")

    # HTML comments
    comments = soup.find_all(string=lambda t: isinstance(t, Comment))
    log(f"\n[*] HTML comments ({len(comments)}):")
    for c in comments:
        c = c.strip()
        if c:
            log(f"    {c[:200]}")

    # js files, deduped
    js_files = set()
    for s in soup.find_all("script"):
        src = s.get("src")
        if src and ".js" in src:
            js_files.add(urljoin(website, src))
    log(f"\n[*] JS files ({len(js_files)}):")
    for js in sorted(js_files):
        log(f"    {js}")

    # fetch each JS and grep it
    log(f"\n[*] Grepping JS for interesting strings:")
    for js in sorted(js_files):
        try:
            jr = requests.get(js, headers=HEADERS, timeout=10)
            hits = sorted(set(INTERESTING.findall(jr.text)))
            if hits:
                log(f"  [{js}]")
                for hit in hits[:50]:
                    log(f"      {hit}")
        except requests.exceptions.RequestException as e:
            log(f"  [!] couldn't fetch {js}: {e}")

def main():
    with open("recon.txt", "w") as out:
        for t in targets:
            scan(t, out)
    print("\n[*] Results saved to recon.txt")

if __name__ == "__main__":
    main()