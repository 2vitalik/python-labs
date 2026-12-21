from datetime import datetime, timezone

from beanie import Document
from pydantic import Field
from pymongo import IndexModel

from core.models.history import when

DATES = ("created_at", "updated_at", "archived_at", "opened_at", "used_at")


class View(Document):
    """A saved look at the table (T240, T315): the columns, filters, sort and grouping as the URL carries them, under a name,
    with its versions, where it came from, its folder and how much it is used."""
    slug: str
    title: str
    emoji: str = ""
    about: str = ""  # what the view is for, one line
    folder: str = ""
    tags: list[str] = []
    etalon: bool = False  # ⭐ a good start for a new view
    pinned: bool = True  # on the tabs of /table
    query: dict = {}  # cols · group · sort · lab · f.<column> — what /table?… holds
    version: int = 0  # the current one of its ViewVersion; 0 — a view from before T316, core.views gives it its 1
    parent: str = ""  # the view it was made from, at its version
    parent_version: int = 0
    order: int = 0
    by: str = ""  # "" — the site's own (views_seed.py)
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    updated_at: datetime | None = None
    archived_at: datetime | None = None
    opens: int = 0
    opened_at: datetime | None = None
    uses: int = 0  # opened and worked with (T315 §9)
    used_at: datetime | None = None
    seconds: int = 0

    class Settings:
        name = "views"
        indexes = [IndexModel([("slug", 1)], unique=True)]

    def api(self) -> dict:
        out = self.model_dump(exclude={"id", "revision_id"})
        return out | {k: when(out[k]) for k in DATES} | {"by": self.by.split("@")[0]}


class ViewVersion(Document):
    """A view as it was saved: a new one on every save, but the same person's quick re-saves amend the last (core/views.py)."""
    view: str  # slug
    n: int
    title: str
    emoji: str = ""
    query: dict = {}
    name: str = ""
    note: str = ""
    star: bool = False
    by: str = ""
    at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

    class Settings:
        name = "view_versions"
        indexes = [IndexModel([("view", 1), ("n", 1)], unique=True)]

    def api(self) -> dict:
        return self.model_dump(exclude={"id", "revision_id"}) | {"by": self.by.split("@")[0], "at": when(self.at)}


class ViewStep(Document):
    """A person's step on a view (T460 §5): the look whole after a change and the change in words. The step touched last
    (`on`) is where the person is — a bare /table?view= opens there, in any browser; `prev` is the step it was made from."""
    by: str
    view: str  # slug
    n: int
    prev: int = 0
    kind: str = "change"  # start — a look written as the place the changes began from: the saved one, a browser's old draft
    text: str = ""
    query: dict = {}
    clean: bool = False  # it was the view's saved look when the person was last on it: nothing waits unsaved
    at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    on: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

    class Settings:
        name = "view_steps"
        indexes = [IndexModel([("by", 1), ("view", 1), ("n", 1)], unique=True), IndexModel([("by", 1), ("on", -1)])]

    def api(self) -> dict:
        return self.model_dump(exclude={"id", "revision_id", "by"}) | {"at": when(self.at), "on": when(self.on)}


class ViewBrick(Document):
    """A named piece of a look, of one kind (T474): a set of columns, a filter, a grouping, a sort. A view names it — `b:<slug>`
    where that kind lives in its query — and reads what it holds each time, so a brick changed is changed in every view that
    names it. Never deleted: the unused go to the archive."""
    slug: str
    title: str
    about: str = ""  # what it is for, one line
    section: str = ""  # where it stands in the lists
    kind: str  # cols · filter · group · sort
    part: dict = {}  # that kind's keys as a view's query keeps them: cols · w or f.<column> · group · sort
    order: int = 0
    by: str = ""  # "" — the site's own (bricks_seed.py)
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    updated_at: datetime | None = None
    archived_at: datetime | None = None
    past: list[dict] = []  # what it held before each change: { part, at, by } — the latest ones

    class Settings:
        name = "view_bricks"
        indexes = [IndexModel([("slug", 1)], unique=True)]

    def api(self) -> dict:
        out = self.model_dump(exclude={"id", "revision_id"})
        past = [{"part": p["part"], "at": when(p["at"]), "by": p["by"].split("@")[0]} for p in self.past]
        return out | {k: when(out[k]) for k in ("created_at", "updated_at", "archived_at")} | {"by": self.by.split("@")[0], "past": past}
