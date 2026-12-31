"""Render canonical/hreflang URLs from the Pages deployment's configured base.

Only the four SEO links in each page are rewritten. The public portal
availability state, styling, local assets and language navigation are unchanged.
"""
import argparse
import re
import shutil
from pathlib import Path
from urllib.parse import urljoin, urlsplit

PAGES = ("index.html", "en/index.html", "fr/index.html")
SEO = re.compile(r'(<link rel="(?:canonical|alternate)"[^>]*?href=")([^"]+)(")')


def normalized_base(base_url):
    parts = urlsplit(base_url)
    if (
        parts.scheme != "https" or not parts.hostname or parts.username
        or parts.password or parts.port is not None or parts.query or parts.fragment
        or not re.fullmatch(r"[a-zA-Z0-9.-]+", parts.hostname)
        or not re.fullmatch(r"(?:/[a-zA-Z0-9._~-]+)*/?", parts.path)
        or any(segment in (".", "..") for segment in parts.path.split("/"))
    ):
        raise ValueError("Expected a configured HTTPS GitHub Pages base URL")
    return base_url.rstrip("/") + "/"


def render(source, destination, base_url):
    source, destination = Path(source), Path(destination)
    base = normalized_base(base_url)
    allowed = {base, base + "en/", base + "fr/"}
    # Always use a separate build directory; never modify source assets.
    if destination.exists():
        raise ValueError("Pages output directory must not already exist")
    shutil.copytree(source, destination)
    for filename in PAGES:
        path = destination / filename
        page_base = urljoin(base, filename)
        canonical = urljoin(page_base, "./")
        html = path.read_text(encoding="utf-8")
        links = []

        def link(match):
            prefix, relative, suffix = match.groups()
            if urlsplit(relative).scheme or urlsplit(relative).netloc:
                raise ValueError("Source SEO URLs must be relative")
            absolute = urljoin(page_base, relative)
            if absolute not in allowed:
                raise ValueError("Unexpected canonical or alternate-language target")
            if 'rel="canonical"' in prefix and absolute != canonical:
                raise ValueError("Canonical URL does not match page")
            links.append(absolute)
            return prefix + absolute + suffix

        rendered, count = SEO.subn(link, html)
        if count != 4 or set(links) != allowed:
            raise ValueError("Expected canonical and three alternate-language links")
        path.write_text(rendered, encoding="utf-8")
    return destination


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--source", required=True)
    parser.add_argument("--output", required=True)
    parser.add_argument("--base-url", required=True)
    args = parser.parse_args()
    render(args.source, args.output, args.base_url)
