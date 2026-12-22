import table_seed  # noqa: F401 — the site's views of /table
import student_facts  # noqa: F401 — Telegram, the way of the defence and «lost» on a student's row
from core.app import create_app
from db import MODELS
from intake_words import catch_up
from lab_first import fill
from routes import content, intake, lab_files, lab_gates, lab_live, lab_loose, lab_pages, lab_review, lab_run, lab_start, lab_stats, labs, lecture_changes, media, student_variants  # noqa: F401 — student_variants: lab cards on a student's row

LABS = [labs.router, lab_start.router, lab_files.router, lab_review.router, lab_loose.router, lab_stats.router, lab_run.router, lab_live.router, lab_gates.router]
LECTURES = [lecture_changes.router, lecture_changes.put_router]
app = create_app(models=MODELS, routers=[media.router, *LABS, lab_pages.router, content.router, intake.router, *LECTURES], jobs=[fill, catch_up])
