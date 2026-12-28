from fastapi.staticfiles import StaticFiles

import check_row  # the free checks of report and code: the teacher's /table rows, the push from the laptop (T456)
import facts  # noqa: F401 — the defense, the queue, the chat and «загубився» in the teacher's /table rows
import game_days
import lesson_defenses  # noqa: F401 — defenses as parts of a lesson's day
import table_seed  # noqa: F401 — the site's views of /table
import uploads
from core.app import create_app
from db import MODELS
from routes import (asks, card_history, catalog, defenses, etalon, features, game_history, games, grades, ludopedia, my_ai, my_claim_shots, my_claims,
                    my_game, my_own, my_parts, my_remarks, my_rules, my_shots, my_states, my_template, my_videos, queue, queue_days, refs, remarks,
                    sandbox, scans, student_games, tasks, taxonomy, videos, vocab)

app = create_app(models=MODELS, routers=[
    student_games.router, game_history.router, games.router, etalon.router, sandbox.router, tasks.router, taxonomy.router, catalog.router,
    card_history.router, asks.router, vocab.router, features.router, my_game.router, my_parts.router, my_states.router, my_shots.router, my_claims.router,
    my_own.router, my_claim_shots.router, my_rules.router, my_template.router, my_videos.router, videos.router, my_ai.router, refs.router, ludopedia.router,
    defenses.router, remarks.router, my_remarks.router, grades.router, scans.router, queue.router, queue_days.router,
    check_row.router,
], jobs=[game_days.loop])  # every game's page at midnight (T425)
uploads.ROOT.mkdir(parents=True, exist_ok=True)
app.mount("/api/uploads", StaticFiles(directory=uploads.ROOT), name="uploads")
