"""Structural validation of the standalone HTML publication."""
from html.parser import HTMLParser
from pathlib import Path
import sys


class Check(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = set()
        self.anchors = []
        self.figures = 0
        self.svgs = 0

    def handle_starttag(self, tag, attrs):
        values = dict(attrs)
        if "id" in values:
            assert values["id"] not in self.ids, values["id"]
            self.ids.add(values["id"])
        if tag == "a" and values.get("href", "").startswith("#"):
            self.anchors.append(values["href"][1:])
        self.figures += tag == "figure"
        self.svgs += tag == "svg"


source = Path(sys.argv[1]).read_text(encoding="utf-8")
check = Check()
check.feed(source)
assert all(anchor in check.ids for anchor in check.anchors)
assert check.figures == check.svgs == 6
assert "Action-Semantic Integrity under Ternary Quantization" in source
assert "68.00%" in source and "12.33%" in source
assert "federation smoke" in source.lower() and "FAIL" in source
print("Preprint structural checks passed: six SVG figures and internal anchors.")
