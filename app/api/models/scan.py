from datetime import datetime, timezone
from typing import Annotated

from beanie import Document, Indexed
from pydantic import Field


class Scan(Document):
    """What the rules saw in a student's repository (T401): one per student, replaced whole by the next scan."""
    user: Annotated[str, Indexed(unique=True)]  # email
    repo: str = ""  # https://github.com/<owner>/<name>: a ref becomes a link on it
    head: dict = {}  # {sha, at} — the newest commit that was read
    findings: list[dict] = []  # scan.types.Finding.api() + sha (the commit its refs stand on) + since (when first seen whole, ISO)
    stats: dict = {}  # {files, lines, broken: [...]}
    engine: str = ""  # scan.ENGINE of the rules that made it
    by: str = ""
    made_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

    class Settings:
        name = "scans"

    def api(self) -> dict:
        return {"repo": self.repo, "head": self.head, "findings": self.findings, "stats": self.stats, "engine": self.engine,
                "by": self.by, "made_at": self.made_at.isoformat()}
