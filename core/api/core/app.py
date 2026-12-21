import asyncio
from contextlib import asynccontextmanager
from time import perf_counter

from fastapi import FastAPI, Request
from starlette.middleware.sessions import SessionMiddleware

from core.bot import errors
from core.config import settings
from core.db import init_db
from core.guide_io import seed
from core.models.activity import Activity, client
from core.routes import (activity, attendance, auth, fields, front_errors, guide, health, labs, lesson_clicks, lesson_files, lessons, me, my_week,
                         poll_actions, poll_chats, poll_results, poll_templates, polls, profile, student_labs, student_messages, students, table,
                         view_as, view_bricks, view_folders, view_steps, view_versions, views, views_ai, weeks)

ROUTERS = [health.router, auth.router, me.router, view_as.router, profile.router, students.router, student_messages.router, guide.router,
           activity.router, front_errors.router, my_week.router, weeks.router, lessons.router, lesson_files.router, lesson_clicks.router, attendance.router,
           labs.router, student_labs.router, table.router, fields.router, view_bricks.router, view_steps.router, views_ai.router, views.router, view_versions.router, view_folders.router,
           # /api/polls/<word> before /api/polls/{id}: the path matches first, the id's type is checked after
           poll_templates.router, poll_chats.router, poll_results.router, polls.router, poll_actions.router]
QUIET = {("GET", "/api/me"), ("POST", "/api/me/view")}  # session probe and page views: they have their own rows
SILENT = ("/api/auth/", "/api/uploads/", "/api/activity")  # the activity page polls, its own calls would flood what it shows
# pages that refresh themselves every few seconds: their reads would flood it too; the page view has its own row
POLLED = ("/api/polls", "/api/weeks")


async def footprint(request: Request, call_next):
    """Every API call of a signed-in user → `activity` kind=api (T139): what they did inside a page, not just that they opened it."""
    t = perf_counter()
    status = 500  # a crash gets here as an exception, not as a response
    try:
        response = await call_next(request)
        status = response.status_code
        return response
    finally:
        path, method = request.url.path, request.method
        email = request.session.get("email") or getattr(request.state, "agent", "")
        if email and path.startswith("/api/") and not path.startswith(SILENT) and (method, path) not in QUIET \
                and not (method == "GET" and path.startswith(POLLED)) and not path.endswith("/seen") \
                and "x-sandbox" not in request.headers:  # a view's use count ticks by itself; a scratch copy leaves no trace
            await Activity(user=email, kind="api", method=method, path=path + (f"?{request.url.query}" if request.url.query else ""),
                           status=status, ms=int((perf_counter() - t) * 1000), **client(request)).insert()


def create_app(routers=(), models=(), jobs=()) -> FastAPI:
    """The platform plus the site's own routers and documents; `jobs` — the site's clocks, coroutines that live as long as
    the API does (a daily round, T425): the API runs as one process, so each runs once."""
    @asynccontextmanager
    async def lifespan(app: FastAPI):
        await init_db(models)
        await seed()  # guide pages from the site's files on the first run
        running = [asyncio.create_task(job()) for job in jobs]
        yield
        for task in running:
            task.cancel()

    app = FastAPI(title=settings.site_name, lifespan=lifespan)
    app.add_exception_handler(Exception, errors.api_handler)
    app.middleware("http")(footprint)
    # added last = outermost: the session is set before footprint()
    app.add_middleware(SessionMiddleware, secret_key=settings.session_secret, session_cookie=settings.session_cookie)
    for router in (*ROUTERS, *routers):
        app.include_router(router)
    return app
