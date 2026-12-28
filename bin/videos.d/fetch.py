"""One link → its files on the disk, by yt-dlp; and the facts of a file, by ffprobe."""
import json
import os
import subprocess
import zipfile
from pathlib import Path

from source import dropbox_folder, folder_id, host, listing

YT = ["uv", "tool", "run", "--from", "yt-dlp[default]", "yt-dlp", "--no-warnings", "-q"]  # the brew one (2026.07) fails on some YouTube links
ENV = {k: v for k, v in os.environ.items() if k not in ("UV_PROJECT_ENVIRONMENT", "VIRTUAL_ENV")}  # a tool lives outside the project's venv
PICK = ["-S", "res:1080,vcodec:h264,acodec:aac", "-f", "bv*+ba/b", "--merge-output-format", "mp4", "--no-playlist"]
SUBS = ["--write-auto-subs", "--sub-langs", "uk.*,ru.*,en.*", "--sub-format", "json3", "--skip-download"]  # gone with the video
SIDE = (".json3", ".part", ".ytdl", ".zip", ".json", ".jsonl", ".txt", ".md")  # beside a video, not one
MOVIES = (".mp4", ".mov", ".mkv", ".webm", ".avi", ".m4v")


def facts(path: Path) -> dict:
    p = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration:stream=codec_type,height", "-of", "json", str(path)],
                       check=False, capture_output=True, text=True)
    j = json.loads(p.stdout or "{}")
    streams = j.get("streams", [])
    return {"dur": round(float(j.get("format", {}).get("duration") or 0)), "h": max((s.get("height") or 0 for s in streams), default=0),
            "audio": any(s.get("codec_type") == "audio" for s in streams), "size": path.stat().st_size}


def left(stem: Path) -> list[Path]:
    return sorted(f for f in stem.parent.glob(stem.name + ".*") if f.suffix not in SIDE)


def subs(f: Path) -> int:
    return len(list(f.parent.glob(f.stem + ".*.json3")))


def ytdlp(link: str, stem: Path, more: list[str]) -> list[Path]:
    p = subprocess.run([*YT, *more, "-o", f"{stem}.%(ext)s", link], check=False, capture_output=True, text=True, env=ENV)
    if p.returncode and not left(stem):
        raise RuntimeError(next((x for x in p.stderr.splitlines() if x.startswith("ERROR")), p.stderr[-200:])[:300])
    return left(stem)


def unpack(pack: Path, stem: Path) -> list[Path]:
    with zipfile.ZipFile(pack) as z:
        names = sorted(n for n in z.namelist() if n.lower().endswith(MOVIES))
        out = [Path(f"{stem}-{i}{Path(n).suffix.lower()}") for i, n in enumerate(names, 1)]
        for n, f in zip(names, out):
            f.write_bytes(z.read(n))
    pack.unlink()
    return out


def fetch(link: str, stem: Path) -> list[Path]:
    """A video, or every video of a folder (-1, -2 …)."""
    if fid := folder_id(link):
        return [f for i, x in enumerate(listing(fid), 1) for f in fetch(f"https://drive.google.com/file/d/{x}/view", stem.with_name(f"{stem.name}-{i}"))]
    if dropbox_folder(link):  # yt-dlp sees its first video only — take the folder whole
        return unpack(ytdlp(link, stem, ["-f", "original"])[0].rename(f"{stem}.zip"), stem)
    out = ytdlp(link, stem, PICK)
    if host(link) == "youtube" and os.environ.get("SUBS"):  # a call of their own: a 429 on the subtitles would take the video down with it
        subprocess.run([*YT, *SUBS, "-o", f"{stem}.%(ext)s", link], check=False, capture_output=True, env=ENV)
    return out
