"""Course guide pages: markdown in Mongo (`guide`), edited on the site by admins (T126) and by AI agents with a token
(T153, `bin/guide`); every save goes to `history` with a note, and a note also lands in the «Що змінилось» draft page
until published — by an admin only.
Who reads is the site's `guide_readers`: admins and agents only while the guide is unfinished (T136), students too (`active`),
or anyone, a guest too (`all`, T214); a guest elsewhere reads the pages of `guide_guests` only (ods: the labs, T464);
a non-admin gets `public` as the body and 404 for DRAFT (T157, drafts.py) and for the staff's pages (`guide_staff`, T357)."""
from datetime import date

from fastapi import APIRouter, Depends, HTTPException, Request
from pydantic import BaseModel

from core.config import settings
from core.deps import admin_user, agent, allow, current_user, editor_user
from core.models.guide import DRAFT, Guide, save
from core.models.history import Change, stamp
from core.models.user import Status, User

router = APIRouter(prefix="/api/guide")


class PageIn(BaseModel):
    title: str
    body: str
    rev: int
    note: str = ""  # one line for the changes draft; empty = silent edit
    section: str = ""  # heading of the edited part, named in the draft line


class LineIn(BaseModel):
    line: str


async def page(slug: str) -> Guide:
    g = await Guide.find_one(Guide.slug == slug)
    if not g:
        raise HTTPException(404)
    return g


async def reader(request: Request, user: User | None = Depends(current_user)) -> User | None:
    """None — a guest; one signed in but not let in reads as a guest too where some pages are open to anyone."""
    if settings.guide_readers == "all":
        return agent(request) or user
    try:
        if settings.guide_readers == "active":
            return agent(request) or allow(user, user and user.status != Status.pending)
        return await editor_user(request, user)
    except HTTPException:
        if settings.guest_pages:
            return None
        raise


def foreign(user: User | None, slug: str) -> bool:
    """A page a guest asks for in vain: the guide is not open to all, and the page is not one of `guide_guests`."""
    return not user and settings.guide_readers != "all" and not slug.startswith(settings.guest_pages)


STAFF = []  # a site's own rules on pages for the teacher only: async () → (slug → bool), asked once a request; ods — hidden labs


def staff_page(slug: str) -> bool:
    """A page for admins and agents only (`guide_staff`): the old labs on ods."""
    return slug.startswith(settings.staff_pages)


async def closed():
    """slug → bool: a page not for students — by the site's prefixes or by its own rules."""
    rules = [await make() for make in STAFF]
    return lambda slug: staff_page(slug) or any(rule(slug) for rule in rules)


@router.get("")
async def list_pages(user: User | None = Depends(reader)):
    staff = user and user.status == Status.admin
    shut = await closed()
    pages = [g for g in await Guide.find(Guide.slug != DRAFT).to_list() if staff or not (shut(g.slug) or foreign(user, g.slug))]
    return [{"slug": g.slug, "title": g.title, "updated": stamp(g.updated_at)} for g in pages]


@router.get("/history")
async def history(slug: str = "", user: User = Depends(editor_user)):
    pages = {g.id: g for g in await Guide.find_all().to_list()}
    query = {"coll": "guide"} | ({"doc_id": (await page(slug)).id} if slug else {})
    out = []
    for c in await Change.find(query).sort("-at").limit(200).to_list():
        if g := pages.get(c.doc_id):
            body, title = c.changes.get("body", {}), c.changes.get("title", {})
            out.append({"id": str(c.id), "at": stamp(c.at), "actor": c.actor.split("@")[0], "note": c.note,
                        "slug": g.slug, "title": g.title, "old": body.get("old"), "new": body.get("new"),
                        "old_title": title.get("old"), "new_title": title.get("new")})
    return out


@router.get("/{slug}")
async def get_page(slug: str, user: User | None = Depends(reader)):
    if user and user.status == Status.admin:
        return (await page(slug)).api()
    if foreign(user, slug):
        raise HTTPException(401)  # the SPA asks to sign in
    if slug == DRAFT or (await closed())(slug):
        raise HTTPException(404)
    data = (await page(slug)).api()
    return data | {"body": data["public"]}


@router.put("/{slug}")
async def put_page(slug: str, data: PageIn, user: User = Depends(editor_user)):
    g = await page(slug)
    if data.rev != g.rev:
        raise HTTPException(409, "Сторінку вже змінили в іншій вкладці — перезавантаж і повтори правку")
    note = data.note.strip()
    if await save(g, data.title.strip(), data.body.strip(), user.email, note) and note and slug != DRAFT:
        where = g.title + (f" › {data.section.strip()}" if data.section.strip() else "")
        await add_draft(f"- **{date.today().isoformat()}** — {where}: {note}", user.email)
    return g.api()


async def add_draft(line: str, actor: str):
    d = await Guide.find_one(Guide.slug == DRAFT)
    d = d or await Guide(slug=DRAFT, title="Чернетка «Що змінилось»", body="", updated_by=actor).insert()
    await save(d, d.title, f"{line}\n{d.body}".strip(), actor)


@router.post("/changes/publish")
async def publish(data: LineIn, user: User = Depends(admin_user)):
    """Move one draft line into the public «Що змінилось» — newest first, above the earlier entries."""
    d, c = await page(DRAFT), await page("changes")
    lines = c.body.split("\n")
    at = next((i for i, l in enumerate(lines) if l.startswith(("- ", "<!--"))), None)  # above a draft too
    lines[at:at] = [data.line] if at is not None else ["", data.line]
    await save(c, c.title, "\n".join(lines), user.email)
    await save(d, d.title, "\n".join(l for l in d.body.split("\n") if l != data.line), user.email)
    return c.api()
