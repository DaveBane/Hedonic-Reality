"""Mirror publicly listed Hedonic Reality feed records and checksum-verified assets."""
import asyncio
import re
import hashlib
import json
from pathlib import Path, PurePosixPath
from urllib.parse import unquote, urljoin, urlsplit
from urllib.request import urlopen, Request
from playwright.async_api import async_playwright

ORIGIN = "https://hedonicreality.com"
ROOT = Path("feed")
MAX_BYTES = 50 * 1024 * 1024

def download_asset(route, digest):
    u = urlsplit(route)
    if not route.startswith("/") or route.startswith("//") or u.scheme or u.netloc or u.query or u.fragment:
        raise ValueError(f"Unexpected asset route: {route}")
    name = PurePosixPath(u.path).name
    if not name or name in (".", "..") or not all(c.isalnum() or c in "._-" for c in name):
        raise ValueError(f"Unexpected asset name: {name}")
    target = ROOT / "assets" / digest / name
    if target.exists() and hashlib.sha256(target.read_bytes()).hexdigest() == digest:
        return
    url = urljoin(ORIGIN, route)
    with urlopen(Request(url, headers={"User-Agent": "HedonicReality-PublicArchive/1"}), timeout=60) as response:
        if urlsplit(response.geturl()).netloc != urlsplit(ORIGIN).netloc:
            raise ValueError("Asset redirected outside public source origin")
        content = response.read(MAX_BYTES + 1)
    if len(content) > MAX_BYTES or hashlib.sha256(content).hexdigest() != digest:
        raise ValueError(f"Size limit or checksum mismatch: {route}")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(content)

def archive_terms(terms):
    if not isinstance(terms, list) or not terms:
        raise ValueError("Missing term definitions")
    directory = ROOT / "terms"
    directory.mkdir(parents=True, exist_ok=True)
    manifest = {}
    for term in terms:
        fields = {"id", "name", "definition", "route"}
        if not isinstance(term, dict) or set(term) != fields or not all(isinstance(v, str) and v.strip() for v in term.values()):
            raise ValueError("Invalid public definition")
        key = term["id"]
        if not re.fullmatch(r"[a-z0-9-]+", key) or key in manifest or not term["route"].startswith("/wiki/"):
            raise ValueError("Invalid or duplicate term ID")
        data = (json.dumps(term, ensure_ascii=False, indent=2) + "\n").encode()
        target = directory / (key + ".json")
        target.write_bytes(data)
        manifest[key] = hashlib.sha256(target.read_bytes()).hexdigest()
    (ROOT / "term-checksums.json").write_text(json.dumps(manifest, sort_keys=True, indent=2) + "\n", encoding="utf-8")
    print(f"Archived {len(manifest)} public definitions.")

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page()
        await page.goto(ORIGIN + "/feed", wait_until="domcontentloaded", timeout=90000)
        link = page.get_by_role("link", name="Download records")
        href = await link.get_attribute("href", timeout=45000)
        definitions = await page.get_by_role("link", name="Download definitions").get_attribute("href", timeout=45000)
        await browser.close()
    prefix = "data:application/json;charset=utf-8,"
    if not href or not href.startswith(prefix):
        raise ValueError("Public feed export format changed")
    records = json.loads(unquote(href[len(prefix):]))
    if not definitions or not definitions.startswith(prefix):
        raise ValueError("Definition export format changed")
    archive_terms(json.loads(unquote(definitions[len(prefix):])))
    required = {"category", "title", "summary", "route", "action", "date"}
    if not isinstance(records, list) or not records or not all(isinstance(x, dict) and required <= x.keys() for x in records):
        raise ValueError("Invalid or empty feed")
    for record in records:
        if record.get("category") not in {"Terms", "Papers", "Models"}:
            raise ValueError("Unknown record category")
        if record.get("asset"):
            digest = record.get("sha256", "")
            if len(digest) != 64 or any(c not in "0123456789abcdef" for c in digest):
                raise ValueError("Invalid asset checksum")
            download_asset(record["asset"], digest)
    ROOT.mkdir(exist_ok=True)
    (ROOT / "records.json").write_text(json.dumps(records, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Synced {len(records)} records and checksum-verified assets.")

if __name__ == "__main__":
    asyncio.run(main())
