"""The rule of deadlines 3 and 4 as «Бали» announces it (data/guide/score.md #pace, #deadlines) and the clock it goes by."""
import math
from datetime import UTC, date, datetime, timedelta
from itertools import pairwise
from zoneinfo import ZoneInfo

TZ = ZoneInfo("Europe/Kyiv")
LABS = (3, 4)
PLANS = ("demo", "async", "online")  # 🟣 🔵 🟢, low to high
NEED = {3: {"demo": 15, "async": 45, "online": 90}, 4: {"demo": 20, "async": 60, "online": 120}}  # ☘️ on the deadline's day
REQUIRED = {3: ("lab3-classes", "lab3-base-class", "lab3-init-str", "logic-render-split"),  # a scan card per required task
            4: ("lab4-package", "custom-exceptions", "lab4-type-hints", "unit-tests")}
SCRIPT = 1  # bump when «by the deadline» is counted another way: a card says which script froze it
SLIP = timedelta(hours=1)  # as core/due_case.py: a clock or a slow push — still on time (T502 Q3)


def slipped(at: str | None, due: str) -> bool:
    return bool(at) and timedelta(0) < datetime.fromisoformat(at) - datetime.fromisoformat(due) <= SLIP


def iso(t: datetime | None) -> str | None:
    return t.astimezone(UTC).isoformat(timespec="seconds") if t else None


def day(t: datetime) -> date:
    return t.astimezone(TZ).date()


def late(t: datetime, due: datetime) -> int:
    """Whole days past the deadline by the calendar: ten past midnight is a day late."""
    return 0 if t <= due else max(1, (day(t) - day(due)).days)


def agree() -> None:
    """The announced ☘️ against the site's scale (grading.py): another scale would mean cards counted by another rule."""
    from grading import DEFENSE, SCALE
    from grading import LABS as PARTS

    def wood_for(grade: int) -> float:
        (w0, g0), (w1, g1) = next((a, b) for a, b in pairwise(SCALE) if grade <= b[1])
        return w0 + (w1 - w0) * (grade - g0) / (g1 - g0)

    for lab, need in NEED.items():
        for plan, n in need.items():
            if (got := math.ceil(wood_for(DEFENSE[plan][0]) * lab / PARTS - 1e-9)) != n:
                raise SystemExit(f"шкала сайту розійшлась із «Балами»: дедлайн {lab}, {plan} — {got} ☘️ проти оголошених {n}")
