"""The one call to the Claude API (T291 §14): the stable start cached, the answer as JSON, no streaming — held to a schema by
the API's grammar, or, for a schema too big to compile (the proposals', T392), parsed from the text leniently. A failure
comes back as AskError with a line for the student and the cause for the teacher; its `usage` is kept — it is paid for.
A site without the key or the package (ods, T475) has no model: ready() says so, ask() fails with a line."""
import json
import logging
import re
from functools import cache

from core.config import settings

try:
    import anthropic
except ImportError:
    anthropic = None

FALLBACK = ("claude-sonnet-5-5", "claude-opus-5-5")  # the server retries a classifier's refusal on another model; Haiku has none
TOKENS = ("input_tokens", "cache_creation_input_tokens", "cache_read_input_tokens", "output_tokens")
DOWN = "ШІ-помічник тимчасово недоступний — викладач уже знає"
FENCE = re.compile(r"```(?:json)?(.*?)```", re.DOTALL)
logger = logging.getLogger(__name__)


class AskError(Exception):
    def __init__(self, message: str, usage: dict | None = None, reason: str = ""):
        super().__init__(message)
        self.message, self.usage, self.reason = message, usage or {}, reason


def ready() -> bool:
    return bool(anthropic and settings.anthropic_api_key)


@cache
def client(key: str):
    return anthropic.AsyncAnthropic(api_key=key, timeout=180, max_retries=1)


def request(model: str, system: str, user: str, schema: dict | None, effort: str = "") -> dict:
    """The named arguments of messages.create — the smoke checks the SDK takes each of them. No schema — no grammar."""
    out = {"effort": effort or settings.ai_effort} | ({"format": {"type": "json_schema", "schema": schema}} if schema else {})
    kw = {"model": model, "max_tokens": 16000, "messages": [{"role": "user", "content": user}],
          "system": [{"type": "text", "text": system, "cache_control": {"type": "ephemeral"}}], "output_config": out}
    return kw | ({"betas": ["server-side-fallback-2026-07-01"], "fallbacks": "default"} if model in FALLBACK else {})


def failed(e) -> AskError:
    """The SDK's error → the student's line and the cause. Unpaid credits, spend limits and a key without a workspace have no
    error code of their own (the tier's cap has): the API's message tells them."""
    status, said = getattr(e, "status_code", 0), getattr(e, "api_message", None) or ""
    if isinstance(e, anthropic.APITimeoutError):
        line, why = "ШІ-помічник не встиг відповісти — спробуй ще раз", "не відповів за 180 с"
    elif getattr(e, "error_code", None) == "enforced_spend_limit_reached":
        line, why = DOWN, "місячна стеля тарифу"
    elif status == 400 and "credit balance is too low" in said:
        line, why = DOWN, "кредити API вичерпано"
    elif status == 400 and said.startswith("You have reached your specified"):
        line, why = DOWN, "ліміт витрат робочого простору"
    elif status == 400 and "not scoped to a workspace" in said.lower():  # an org-wide key needs the anthropic-workspace-id header
        line, why = DOWN, "ключ API не привʼязаний до робочого простору"
    elif status == 402:
        line, why = DOWN, "оплата API"
    elif status == 429:
        line, why = "ШІ-помічник зараз перевантажений — спробуй за хвилину", "забагато запитів"
    elif status in (401, 403):
        line, why = "Ключ API Anthropic не прийнято — напиши викладачеві", f"ключ не прийнято ({status})"
    elif status:
        line, why = "API Anthropic не відповів — спробуй пізніше", f"HTTP {status}"
    else:
        line, why = "Нема звʼязку з API Anthropic — спробуй пізніше", "нема звʼязку"
    logger.error("anthropic: %s · %s", why, e)
    return AskError(line, reason=why)


def parsed(text: str) -> dict | None:
    """The answer's object: inside a ```json fence if there is one, from the first { to the last }; None — no object."""
    m = FENCE.search(text)
    body = m[1] if m else text
    i, j = body.find("{"), body.rfind("}")
    try:
        v = json.loads(body[i:j + 1]) if 0 <= i < j else None
    except json.JSONDecodeError:
        return None
    return v if isinstance(v, dict) else None


async def ask(model: str, system: str, user: str, schema: dict | None = None, effort: str = "") -> tuple[dict, dict]:
    """(the answer, usage with the model that answered). No schema — the caller fits the answer to its shape (ai_schema.fit).
    `effort` — this call's own; none — the site's."""
    if not ready():
        raise AskError(DOWN, reason="нема ключа API" if anthropic else "нема пакета anthropic")
    kw, api = request(model, system, user, schema, effort), client(settings.anthropic_api_key)
    try:
        r = await (api.beta.messages.create(**kw) if "betas" in kw else api.messages.create(**kw))
    except anthropic.APIError as e:
        raise failed(e) from e
    usage = {"model": r.model} | {k: getattr(r.usage, k, 0) or 0 for k in TOKENS}
    if r.stop_reason == "refusal":
        raise AskError("Модель відмовилась розбирати цей текст — спробуй сформулювати інакше", usage)
    if r.stop_reason == "max_tokens":
        raise AskError("Текст завеликий для одного розбору — розбий на частини", usage)
    answer = parsed("".join(b.text for b in r.content if b.type == "text"))
    if answer is None:
        raise AskError("Модель відповіла не за формою — спробуй ще раз", usage)
    return answer, usage
