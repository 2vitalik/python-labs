"""The one call to the Claude API (T291 §14): the stable start cached, the answer as JSON by the schema, no streaming.
A failure comes back as AskError with a line for the student and the cause for the teacher (T392); its `usage` is kept —
a refusal is paid for too."""
import json
import logging
from functools import cache

import anthropic

from core.config import settings

FALLBACK = ("claude-sonnet-5-5", "claude-opus-5-5")  # the server retries a classifier's refusal on another model; Haiku has none
TOKENS = ("input_tokens", "cache_creation_input_tokens", "cache_read_input_tokens", "output_tokens")
DOWN = "ШІ-помічник тимчасово недоступний — викладач уже знає"
logger = logging.getLogger(__name__)


class AskError(Exception):
    def __init__(self, message: str, usage: dict | None = None, reason: str = ""):
        super().__init__(message)
        self.message, self.usage, self.reason = message, usage or {}, reason


@cache
def client(key: str) -> anthropic.AsyncAnthropic:
    return anthropic.AsyncAnthropic(api_key=key, timeout=180, max_retries=1)


def request(model: str, system: str, user: str, schema: dict) -> dict:
    """The named arguments of messages.create — the smoke checks the SDK takes each of them."""
    kw = {"model": model, "max_tokens": 16000, "messages": [{"role": "user", "content": user}],
          "system": [{"type": "text", "text": system, "cache_control": {"type": "ephemeral"}}],
          "output_config": {"effort": settings.ai_effort, "format": {"type": "json_schema", "schema": schema}}}
    return kw | ({"betas": ["server-side-fallback-2026-07-01"], "fallbacks": "default"} if model in FALLBACK else {})


def failed(e: anthropic.APIError) -> AskError:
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


async def ask(model: str, system: str, user: str, schema: dict) -> tuple[dict, dict]:
    """(the answer, usage with the model that answered)."""
    kw, api = request(model, system, user, schema), client(settings.anthropic_api_key)
    try:
        r = await (api.beta.messages.create(**kw) if "betas" in kw else api.messages.create(**kw))
    except anthropic.APIError as e:
        raise failed(e) from e
    usage = {"model": r.model} | {k: getattr(r.usage, k, 0) or 0 for k in TOKENS}
    if r.stop_reason == "refusal":
        raise AskError("Модель відмовилась розбирати цей текст — спробуй сформулювати інакше", usage)
    if r.stop_reason == "max_tokens":
        raise AskError("Текст завеликий для одного розбору — розбий на частини", usage)
    try:
        return json.loads(next(b.text for b in r.content if b.type == "text")), usage
    except (StopIteration, json.JSONDecodeError):
        raise AskError("Модель відповіла не за формою — спробуй ще раз", usage)
