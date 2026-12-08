"""Local-only, single-page HTML audit. Do not expose this fetcher to untrusted users."""
import ipaddress
import socket
import time
from html.parser import HTMLParser
from urllib.parse import urlsplit
from urllib.request import build_opener, HTTPRedirectHandler, Request

class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None

class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.titles = []
        self.in_title = False
        self.description = ""
        self.h1 = 0
        self.images = 0
        self.missing_alt = 0
        self.links = 0
        self.canonical = ""
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "title":
            self.in_title = True
        elif tag == "meta" and (a.get("name") or "").lower() == "description":
            self.description = a.get("content") or ""
        elif tag == "h1":
            self.h1 += 1
        elif tag == "img":
            self.images += 1
            self.missing_alt += int("alt" not in a)
        elif tag == "a" and a.get("href"):
            self.links += 1
        elif tag == "link" and "canonical" in (a.get("rel") or "").lower().split():
            self.canonical = a.get("href") or ""
    def handle_endtag(self, tag):
        if tag == "title":
            self.in_title = False
    def handle_data(self, data):
        if self.in_title:
            self.titles.append(data)

def analyze_html(html):
    page = Page()
    page.feed(html)
    title = "".join(page.titles).strip()
    return {"title": title, "description": page.description.strip(), "h1_count": page.h1,
            "images": page.images, "images_missing_alt": page.missing_alt,
            "links": page.links, "canonical": page.canonical}

def scan(url):
    parsed = urlsplit(url)
    if parsed.scheme not in ("http", "https") or not parsed.hostname or parsed.username or parsed.password or parsed.port not in (None, 80, 443):
        raise ValueError("Enter a public HTTP(S) URL without credentials or custom ports")
    addresses = socket.getaddrinfo(parsed.hostname, parsed.port or (443 if parsed.scheme == "https" else 80))
    if not addresses or any(not ipaddress.ip_address(a[4][0]).is_global for a in addresses):
        raise ValueError("Private and special-use addresses are not allowed")
    start = time.monotonic()
    with build_opener(NoRedirect()).open(Request(url, headers={"User-Agent": "SEO-Portfolio-Audit/1.0"}), timeout=10) as response:
        if response.headers.get_content_type() != "text/html":
            raise ValueError("Expected an HTML page")
        body = response.read(2_000_001)
        if len(body) > 2_000_000:
            raise ValueError("Page exceeds 2 MB")
        result = analyze_html(body.decode(response.headers.get_content_charset() or "utf-8", errors="replace"))
        result.update(status=response.status, fetch_ms=round((time.monotonic()-start)*1000))
        return result
