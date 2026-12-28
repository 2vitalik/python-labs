"""bin/videos sync — the whole round at once: the links off the site → what is not on the disk yet → the columns on the site."""
from pathlib import Path

import get
import links
import status
import videopush


def sync(home: Path, site: str) -> None:
    links.links(site, home)
    get.get(home, set())
    status.status(home, False)
    videopush.push(home, site, False)
