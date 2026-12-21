"""What a key and a condition of «Вид за запитом» may be (T475): a column of the catalog — a lab's by its number too — or a named
set; a condition read the way core/ui/tableFilter.js passes() reads it. The reasons are for the teacher's eyes."""
import re
from datetime import date

SET = re.compile(r"polls:.*|fields:(lab\d*)?|b:.+")  # a named set of columns that opens by itself
OF_LAB = re.compile(r"lab(\d+)(\..+)?|(f\.[^.]+)\.(\d+)")  # lab3.answer — lab.answer of lab 3; f.q.3 — f.q.lab
NUM = r"\d+(\.\d+)?"
NUMBER = re.compile(rf"[<>]?{NUM}|{NUM}-({NUM})?|-{NUM}")
DAYS = re.compile(r"[~^]\d+")
DAY = re.compile(r"[<>]\d{4}-\d{2}-\d{2}")
PLAIN = ("text", "number", "date", "bool", "link")  # the rest hold answers out of a list
OF_TYPE = {"number": "числа", "date": "дати", "bool": "галочки", "link": "посилання"}


def short(c: dict) -> str:
    return c.get("short") or c.get("name") or c["key"]


def column(key: str, cols: dict, labs: int, sets: bool = False) -> tuple[dict, str, str]:
    """(the catalog's column, its name for the item, why it does not pass — "" when it does). `sets` — a named set may stand here."""
    if SET.fullmatch(key):
        return {"key": key}, key, "" if sets else f"набір „{key}“ — лише в колонках"
    if key in cols:
        return cols[key], short(cols[key]), ""
    m = OF_LAB.fullmatch(key)
    col = cols.get(f"lab{m[2] or ''}" if m and m[1] else f"{m[3]}.lab" if m else "")
    if not (col and col.get("lab")):
        return {}, "", f"колонки „{key}“ нема в каталозі"
    n = int(m[1] or m[4])
    return col, f"{short(col)} (лаба {n})", "" if 1 <= n <= labs else f"лаби {n} нема: у курсі {labs}"


def real_day(s: str) -> bool:
    try:
        return bool(date.fromisoformat(s))
    except ValueError:
        return False


def spec_why(col: dict, spec: str) -> str:
    """Why `spec` is no filter of `col`; "" — it is one."""
    kind, bad = col.get("type", "text"), f"умова „{spec}“ не підходить до {OF_TYPE.get(col.get('type'), 'колонки')}"
    if spec in ("+", "-"):
        return ""
    if not spec:
        return "умова порожня"
    if kind in ("bool", "link"):
        return "" if spec in ("1", "0") else bad
    if kind == "date":
        return "" if spec in ("1", "0") or DAYS.fullmatch(spec) or (DAY.fullmatch(spec) and real_day(spec[1:])) else bad
    if kind == "number":
        return "" if NUMBER.fullmatch(spec) else bad
    if kind == "text":
        return "" if spec[0] != "=" or all(spec[1:].split(",")) else f"умова „{spec}“: порожнє значення в переліку"
    opts = col.get("options") or {}
    miss = [x for x in spec.split(",") if x != "-" and x not in opts] if opts else []  # a column without answers takes any
    return f"значення „{miss[0]}“ нема серед відповідей колонки" if miss else ""


def tidy(col: dict, spec: str) -> str:
    """Spaces around the values of a list dropped: a filter compares them whole."""
    spec, kind = spec.strip(), col.get("type")
    if kind == "text" and spec.startswith("="):
        return "=" + ",".join(x.strip() for x in spec[1:].split(","))
    return spec if kind in PLAIN else ",".join(x.strip() for x in spec.split(","))
