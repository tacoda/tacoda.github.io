#!/usr/bin/env python3
"""Static internal-link checker for tacoda.github.io.

Scans every index.html on the site (root index.html, 404.html, and each
essay directory's index.html), extracts href/src attribute values, and
resolves each target against the repo root — the site deploys at its
domain root, so "/factory/" means <repo>/factory/index.html (or the
directory itself).

Skipped, by design:
  - external URLs (any URI scheme: http, https, mailto, tel, data, ...)
  - fragment-only links ("#...")
  - JavaScript template text (values containing "${", e.g. "${p.href}")

Note: this is a *static file* checker. Client-side routes handled by the
SPA in index.html (e.g. /about, /projects, /resources) do not exist as
files and will be reported; whether that is acceptable is a decision for
humans, not this tool.

Usage:
    python3 tools/check-links.py

Exits 0 when every internal link resolves, 1 with a per-page list
otherwise. Python 3 stdlib only.
"""

import re
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urljoin, urlsplit

REPO_ROOT = Path(__file__).resolve().parent.parent

# Any value with a URI scheme (mailto:, https:, tel:, data:, ...) is external.
SCHEME_RE = re.compile(r"^[a-zA-Z][a-zA-Z0-9+.-]*:")


class LinkCollector(HTMLParser):
    """Collects href/src attribute values from a single HTML document."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.values = []

    def handle_starttag(self, tag, attrs):
        for name, value in attrs:
            if name in ("href", "src") and value is not None:
                self.values.append(value)

    # Self-closing tags (img src=..., link href=...) arrive here in XHTML.
    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)


def extract_values(html_path):
    """Return all href/src values in the file, in document order."""
    parser = LinkCollector()
    parser.feed(html_path.read_text(encoding="utf-8", errors="replace"))
    return parser.values


def is_checkable(value):
    """True if a value is an internal, non-template link worth resolving."""
    value = value.strip()
    if not value or value.startswith("#"):
        return False  # empty or fragment-only
    if "${" in value:
        return False  # JS template text, e.g. ${p.href}
    if SCHEME_RE.match(value):
        return False  # external (http, https, mailto, tel, data, ...)
    return True


def target_exists(url_path):
    """Does a site-root-relative URL path resolve to a real file?

    "/factory/"    -> <repo>/factory/index.html or the directory itself
    "/favicon.ico" -> <repo>/favicon.ico
    "/foo"         -> <repo>/foo, or <repo>/foo/index.html (dir serving)
    "/"            -> <repo>/index.html
    """
    target = REPO_ROOT / url_path.lstrip("/")
    if url_path.endswith("/"):
        return (target / "index.html").is_file() or target.is_dir()
    return target.is_file() or (target / "index.html").is_file()


def check_page(page_path):
    """Return {broken_target: count} for one page, keyed as a URL path."""
    page_url = "/" + page_path.relative_to(REPO_ROOT).as_posix()
    broken = {}
    for value in extract_values(page_path):
        if not is_checkable(value):
            continue
        absolute = urljoin(page_url, value.strip())
        parts = urlsplit(absolute)
        if parts.scheme or parts.netloc:  # became external after join
            continue
        url_path = parts.path or "/"
        if not target_exists(url_path):
            broken[url_path] = broken.get(url_path, 0) + 1
    return broken


def main():
    pages = sorted(REPO_ROOT.glob("*/index.html"))
    for extra in (REPO_ROOT / "index.html", REPO_ROOT / "404.html"):
        if extra.is_file() and extra not in pages:
            pages.append(extra)
    if not pages:
        print("check-links: no HTML pages found under", REPO_ROOT, file=sys.stderr)
        return 2

    results = []  # (page, {target: count})
    for page in pages:
        broken = check_page(page)
        if broken:
            results.append((page, broken))

    if not results:
        print(f"OK: {len(pages)} pages scanned, no broken internal links.")
        return 0

    total_refs = sum(sum(counts.values()) for _, counts in results)
    per_target = {}  # target -> (occurrences, pages)
    for page, counts in results:
        rel = page.relative_to(REPO_ROOT).as_posix()
        print(rel)
        for target, count in sorted(counts.items()):
            print(f"  {target}  (x{count})")
        for target, count in counts.items():
            occs, pages_with = per_target.setdefault(target, (0, set()))
            per_target[target] = (occs + count, pages_with | {rel})

    print()
    print(f"Broken internal links: {total_refs} occurrences of "
          f"{len(per_target)} targets across {len(results)} pages "
          f"({len(pages)} scanned).")
    print("By target:")
    for target, (occs, pages_with) in sorted(per_target.items()):
        print(f"  {target}  {occs} refs from {len(pages_with)} pages")
    return 1


if __name__ == "__main__":
    sys.exit(main())
