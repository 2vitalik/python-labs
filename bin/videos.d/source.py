"""What a student's link leads to: the site, the video, the folder and the files in it."""
import re
import urllib.request


def host(link: str) -> str:
    return "youtube" if "youtu" in link else "drive" if "drive.google" in link else "other"


def src(link: str) -> str:
    """The register's word for it."""
    return "dropbox" if "dropbox" in link else {"youtube": "yt", "drive": "gfile", "other": "other"}[host(link)]


def ident(link: str) -> str:
    """The video behind the link: the same one comes as youtu.be/<id>, …?si=…, /file/d/<id>/view?usp=…"""
    m = re.search(r"(?:youtu\.be/|[?&]v=|/shorts/|/file/d/|/folders/|[?&]id=)([\w-]{6,})", link)
    return m.group(1) if m else link


def folder_id(link: str) -> str:
    m = re.search(r"/folders/([\w-]+)", link)
    return m.group(1) if m else ""


def dropbox_folder(link: str) -> bool:
    return "dropbox.com/scl/fo/" in link


def listing(fid: str) -> list[str]:
    """The files of a Drive folder shared by link: its embedded view needs no sign-in (yt-dlp's own folder extractor is broken)."""
    req = urllib.request.Request(f"https://drive.google.com/embeddedfolderview?id={fid}#list", headers={"User-Agent": "Mozilla/5.0"})
    html = urllib.request.urlopen(req, timeout=30).read().decode("utf-8", "replace")
    return sorted(set(re.findall(r"https://drive\.google\.com/file/d/([\w-]+)/view", html)))
