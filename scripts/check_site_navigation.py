"""Validate identical branch-root and MkDocs research pages."""
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LABS = ("preprint", "collapse-lab", "intact-lab", "cdcabi-lab", "qat-lab")
BASE = "https://xulytiengviet.github.io/JEPA/"


class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.hrefs = []

    def handle_starttag(self, tag, attrs):
        if tag == "a":
            self.hrefs.append(dict(attrs).get("href", ""))


for page in LABS:
    local = (ROOT / page / "index.html").read_bytes()
    assert local == (ROOT / "docs" / page / "index.html").read_bytes(), page
    parser = Links()
    parser.feed(local.decode())
    assert all(BASE + lab + "/" in parser.hrefs for lab in LABS[1:]), page
    assert BASE in parser.hrefs, page
    assert "https://github.com/xulytiengviet/JEPA" in parser.hrefs, page
    assert BASE + "documentation.html" in parser.hrefs, page
assert (ROOT / "index.html").read_bytes() == (ROOT / "preprint/index.html").read_bytes()
assert (ROOT / "documentation.html").is_file()
print("PASS: canonical root, five mirrored pages, shared navigation and documentation fallback")
