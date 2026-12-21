from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Read in the site's folder: `site.env` — what the site is, kept in git; `.env` — secrets and this machine's values."""
    site_name: str = "Labs"  # the API title, the bot's texts
    mongo_uri: str = "mongodb://localhost:27017"
    db_name: str = "labs"
    google_client_id: str = ""
    google_client_secret: str = ""
    session_secret: str
    session_cookie: str = "session"  # own name per site: on one host (127.0.0.1 in dev) cookies ignore the port
    admin_emails: str = ""
    fake_user_email: str = ""
    tg_bot_name: str = ""
    tg_bot_token: str = ""  # from BotFather; empty = bot refuses to start
    site_url: str = "http://127.0.0.1:5000"  # links in bot messages; Telegram won't link `localhost`
    guide_dir: str = "data/guide"  # the guide's seed and snapshot, *.md
    guide_readers: str = "admin"  # who reads the guide: admin — while it is unfinished (T136) · active — students too · all — anyone (T214); drafts stay the admin's
    guide_staff: str = ""  # slug prefixes, comma-separated: pages for admins and agents only, the rest get 404 (T357; ods: `old-`)
    guide_guests: str = ""  # slug prefixes, comma-separated: pages a guest reads where the guide is not open to all (T464; ods: `lab` — the labs)
    uploads_dir: str = ""  # files people upload; what they are and the default folder — the site's
    agent_tokens: str = ""  # `name:token,…` — AI agents that edit the site's texts (deps.editor_user); empty = no such way in
    week_hours: str = "15-23"  # «Мій тиждень» (T177): the hours of the grid, from-to
    week_days: int = 6  # …and its days, counted from Monday
    labs: int = 5  # labs in the course: the columns of /deadlines, what /due and the reviews may name (T235)
    repos: bool = True  # labs come as GitHub repositories: the morning digest asks for the link (ods: false)
    grade_scale: str = "draft"  # the estimate «coins → grade» in «Моя гра» (T284): draft — the teacher sees it · open — students too
    tz: str = "Europe/Kyiv"  # the clock the classes go by: a lesson's «18:35», a Zoom report's local times (T333)
    zoom_account_id: str = ""  # a Server-to-Server OAuth app in Zoom Marketplace (T221): attendance of a lesson from its meeting
    zoom_client_id: str = ""
    zoom_client_secret: str = ""  # all three empty = «Оновити із Zoom» says it is not set up
    game_insides: str = "admin"  # a game beyond its head — entities, rules, windows, cards, the AI (T407): admin — the teacher and test students · students
    code_claims: str = "off"  # claims from code (T401): off · admin · map — students see what was found, a claim wants their own line · defense — one click for those who defended · all
    ai_describe: str = "off"  # «Описати словами» (T291 §14): off · admin — the teacher only · soon — the teacher, students read when it comes (T425) · students — every active user
    ai_model: str = "claude-opus-5-5"  # the pick of the three measured on the etalons (T292): the fewest proposals to fix by hand
    ai_effort: str = "medium"
    ai_per_day: int = 10  # requests of one student; the admin has no such limits
    ai_total: int = 60  # …per semester
    ai_max_chars: int = 4000
    ai_direct_chars: int = 600  # a text up to this may skip the outline and go to the proposals at once (T392)
    ai_outline_chars: int = 6000  # the outline the student approved, with the answers
    ai_budget_usd: float = 30  # a calendar month, everybody together — the admin too
    anthropic_api_key: str = ""  # .env; empty = «ще не підключено»
    remark_coins: str = "off"  # a reward on a defense's remark (T329): off · draft — the teacher sees it · open — students too
    ai_remarks: str = "off"  # a model sorts a defense's remarks (T328 §6): off · on — once the key is there
    ai_remarks_model: str = "claude-haiku-5-5"  # a pick from a short list of tags: the cheapest model does it
    ai_views: str = "off"  # a view of /table by a request in words (T475): off · on — once the key is there
    ai_views_model: str = "claude-sonnet-5-5"
    ai_views_effort: str = "low"
    ai_views_chars: int = 2000  # the request's length

    model_config = {"env_file": ("site.env", ".env"), "extra": "ignore"}

    @property
    def admin_list(self) -> list[str]:
        return [e.strip() for e in self.admin_emails.split(",") if e.strip()]

    @property
    def staff_pages(self) -> tuple[str, ...]:
        return tuple(p.strip() for p in self.guide_staff.split(",") if p.strip())

    @property
    def guest_pages(self) -> tuple[str, ...]:
        return tuple(p.strip() for p in self.guide_guests.split(",") if p.strip())

    @property
    def agents(self) -> dict[str, str]:
        """token → the agent's email; an empty token opens nothing."""
        pairs = (p.strip().partition(":") for p in self.agent_tokens.split(","))
        return {token: f"{name}@agent" for name, _, token in pairs if name and token}


settings = Settings()
