"""Rewrite the latest-posts list in README.md from the blog's RSS feed."""

import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path
from urllib.request import urlopen

BLOCK = re.compile(r"(<!-- posts:start -->\n).*?(<!-- posts:end -->)", re.DOTALL)


def main(feed_url: str) -> None:
    """Put the three newest posts between the markers."""
    with urlopen(feed_url, timeout=30) as response:
        items = ET.parse(response).findall("./channel/item")[:3]
    if not items:
        sys.exit("feed has no posts")
    posts = "".join(f"- [{i.findtext('title')}]({i.findtext('link')})\n" for i in items)

    readme = Path("README.md")
    text, found = BLOCK.subn(lambda m: m[1] + posts + m[2], readme.read_text())
    if found != 1:
        sys.exit("README.md needs exactly one pair of posts markers")
    readme.write_text(text)


if __name__ == "__main__":
    main(sys.argv[1])
