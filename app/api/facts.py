"""The facts of a student in the teacher's table (T459, the plan T453 §D): the row's `def`, `queue`, `way` (facts_defense),
`msg` (facts_msg) and `lost` (facts_lost). The teacher's eyes only: students.TEACHER, like the grade after a defense."""
from core.models.user import User
from core.routes import students

import facts_defense
import facts_lost
import facts_msg


async def row(users: list[User]) -> dict[str, dict]:
    defense, msg = await facts_defense.of(users), await facts_msg.of(users)
    held = {e: f["way"]["fact"] for e, f in defense.items()}
    lost = await facts_lost.of(users, held, {e: m["last"] for e, m in msg.items()})
    return {u.email: defense[u.email] | {"msg": facts_msg.api(msg[u.email]), "lost": lost[u.email]} for u in users}


students.TEACHER.append(row)
