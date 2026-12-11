"""Check local Markdown and HTML file references; no external requests."""
import re
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []
    def handle_starttag(self, tag, attrs):
        self.links.extend(v for k, v in attrs if k in ("href", "src") and v)

def main():
    broken = []
    count = 0
    for path in sorted(list(ROOT.glob("*.md")) + list((ROOT / "docs").rglob("*.md")) +
                       list((ROOT / "assets").rglob("*.md")) + list((ROOT / "data").glob("*.md")) +
                       list((ROOT / "reports").glob("*.md")) + list((ROOT / "site").rglob("*.html")) +
                       list((ROOT / "site").rglob("*.md"))):
        source = path.read_text(encoding="utf-8")
        source = re.sub(r"```.*?```", "", source, flags=re.S)
        parser = Links()
        parser.feed(source)
        refs = parser.links + re.findall(r"\]\(([^)\s]+)\)", source)
        for ref in refs:
            parsed = urlsplit(ref)
            if parsed.scheme or parsed.netloc or not parsed.path:
                continue
            target = (path.parent / unquote(parsed.path)).resolve()
            count += 1
            if not target.is_relative_to(ROOT) or not target.exists():
                broken.append(f"{path.relative_to(ROOT)} -> {ref}")
    if broken:
        raise SystemExit("\n".join(broken))
    print(f"PASS {count} local file references (external URLs and fragments not tested)")

if __name__ == "__main__":
    main()
