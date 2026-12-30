"""The site's view of the folder «Виставляю оцінки» (T548): whose grade for the labs is no longer the one of the last recount — the coins,
the videos, the way of defense or the grade after it moved since (app/vue/src/tableMoved.js). Only where it starts: the teacher
edits it afterwards. The folder's other views are the base's own, made through the API."""
GRADES = "Виставляю оцінки"


def views(labs: list[int]) -> list[dict]:
    return [{"slug": "moved", "title": "Змінилось після рахунку", "emoji": "🔄", "folder": GRADES, "pinned": True,
             "about": "Хто після перерахунку оцінок щось змінив — заявив чи зняв монетки, надіслав відеодемку чи захист — і перерахунок дасть "
                      "інше число: угорі ті, в кого оцінка інша, далі — числа вручну, під якими щось змінилось, і ті, в кого оцінка та сама. "
                      "Порожньо — усе пораховане чинне.",
             "query": {"cols": "moved,fin.lab,est,grade,way,claims,waiting,lastc,last,f.fin-lab,f.fin-say", "f.moved": "+",
                       "group": "moved.kind", "sort": "-moved"}}]
