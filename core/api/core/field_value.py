"""A value of the teacher's own column (T240) checked against the field's type, as it is stored."""
from datetime import date
from typing import Any

from fastapi import HTTPException

from core.models.field import Field

TEXT = 500  # characters a text value and a link keep


def clean_value(field: Field, value: Any) -> Any:
    """The value as it is stored; None — the cell is cleared."""
    if value is None or value == "" or value == []:
        return None
    if field.type == "bool":
        return bool(value) if not isinstance(value, str) else value.lower() in ("1", "true", "yes", "так")
    if field.type == "number":
        try:
            n = float(value)
        except (TypeError, ValueError):
            raise HTTPException(422, f"«{value}» — не число")
        return int(n) if n.is_integer() else n
    if field.type == "text":
        return str(value).strip()[:TEXT] or None
    if field.type == "link":
        url = str(value).strip()
        if url and (not url.startswith(("http://", "https://")) or len(url) > TEXT):
            raise HTTPException(422, f"«{url[:60]}» — не посилання")
        return url or None
    if field.type == "date":
        try:
            return date.fromisoformat(str(value)[:10]).isoformat()
        except ValueError:
            raise HTTPException(422, f"«{value}» — не дата (рік-місяць-день)")
    ids = [o.id for o in field.options]
    picked = [str(v) for v in (value if isinstance(value, list) else [value])]
    if unknown := [v for v in picked if v not in ids]:
        raise HTTPException(422, f"У поля «{field.title}» нема варіанта {', '.join(unknown)}")
    if field.type == "select":
        return picked[-1]
    return [i for i in ids if i in picked]  # multi: in the field's own order, no twins
