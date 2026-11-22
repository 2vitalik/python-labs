# T393 · Ключі API Anthropic — тип, scope, де ліміти, скільки ключів і куди їх класти

`2026-11-21` · 🔆 clarification

Контекст: питання Vitalik у чаті з відкритою формою «Create key» у Claude Console — «scope там лише два варіанти… чи тут все банально просто… чи є окремі налаштування на ключ, чи на весь API». Ключ потрібен ШІ-помічникові «Описати словами» ([T291](../../games/.t/T291-P--game-desc-v8-design.md) §14, [T392](../../games/.t/T392--ai-two-steps/plan.md)) і розкладанню зауважень захисту ([T331](../../defense/.t/T331-Q--defense-choices.md) Q7). Звірено з документацією Anthropic 2026-11-22 (джерела — внизу); самої форми на його екрані я не бачила.

## Коротко

- Ключ — це лише пропуск. На ньому самому налаштовується чотири речі, і всі — при створенні: **назва, строк дії, чий він, де діє**.
- **Грошей і лімітів на ключі нема.** Стеля витрат і ліміти швидкості живуть на **workspace** і на **організації**. Хочеш окрему стелю для проєкту — окремий workspace, а не окремий ключ.
- Для нашого сайту: scope — **один workspace** (не «вся організація»); інакше кожен запит мусить нести заголовок `anthropic-workspace-id`, якого наш код не шле.

## Форма «Create key»: чотири поля

| Поле | Що означає | Що обрати нам |
|---|---|---|
| **Name** | підпис у списку ключів і у звітах витрат; на роботу не впливає | `python-labs-prod`, `python-labs-dev` — видно, де ключ лежить |
| **Expiration** | 3 години · 1 день · 7 днів · 30 днів · свій строк · **Never**; задається раз, змінити потім не можна; прострочений ключ — `401`, оживити не можна, лише створити новий; лист-попередження за 7 днів (строк ≥ 14 днів) | серверу — Never: ключ, що згас посеред семестру, зупинить помічника; для разових проб — короткий |
| **Linked account** | чий ключ: ти сам (**personal key**) або **service account** (окрема «особа» для сервісу, щоб ключ не зникав разом із людиною, яка пішла з команди) | ти сам; service account — для команд |
| **Scope** | де ключ діє: **один workspace** або **вся організація** (усі workspace, куди є доступ) | один workspace |

Два варіанти scope — це ті самі два значення, що їх показує API: `{"type": "workspace", "workspace_id": …}` і `{"type": "organization"}`.

- **Один workspace**: ключ завжди працює в ньому, запит нічого додатково не каже. Нашому коду (`app/api/ai/client.py` — `AsyncAnthropic(api_key=…)`) цього досить.
- **Вся організація**: у кожному запиті треба назвати workspace заголовком `anthropic-workspace-id: wrkspc_…`, без нього — `400 invalid_request_error` («This API key is not scoped to a workspace…»). Такий ключ ще й пускає в Admin API (учасники, workspace, ключі) — на сервері сайту це зайва влада.

Після створення з ключем можна: перейменувати, **Disable** (оборотно — **Re-enable**), **Delete** (назавжди). Сам секрет `sk-ant-api03-…` видно один раз, при створенні.

Чого на ключі **нема**: своєї стелі витрат, свого ліміту швидкості, переліку дозволених моделей, прав «лише читати», привʼязки до IP.

## Що на якому рівні

| Рівень | Що тут налаштовується | Де в Console |
|---|---|---|
| **Ключ** | назва · строк · чий · scope; вимкнути / видалити | Settings → API keys |
| **Workspace** | місячна стеля витрат і лист-сповіщення · ліміти швидкості по моделях (нижчі за ліміти організації) · учасники й ролі · окремі файли, пакети (batches), skills і кеш промптів · окремий рядок у звітах витрат | Settings → Workspaces; стеля — Settings → Spend limits → Workspace limits; швидкість — Usage → Limits → Workspace |
| **Організація** | гроші (Billing) · тарифний рівень і його стеля (Start $500 · Build $1 000 · Scale $200 000 на місяць; нова організація може починати з Evaluation з нижчими лімітами) · власна стеля нижче тарифної · ліміти швидкості по моделях · IP allowlist (бета, на всю організацію) · учасники · найдовший дозволений строк ключів | Billing; Settings → Spend limits; Usage → Limits; Settings → Security |

- **Default Workspace** є завжди й не видаляється. Стеля на ньому ненадійна: частина витрат (Playground у Console, Managed Agents, Claude Code через Console-акаунт) може її не рахувати. Тому сайту — свій workspace.
- Workspace **Claude Code** зʼявляється сам, коли входиш у Claude Code Console-акаунтом; ключів у ньому руками не створюють.
- Ще є **Admin API key** (`sk-ant-admin…`) — окремий вид для керування організацією, запитів до моделей він не робить. Нам не потрібен.

Що побачить код, коли щось із цього спрацює:

| Причина | Відповідь API |
|---|---|
| ключ прострочений, вимкнений, видалений | `401 authentication_error` |
| власна стеля витрат (workspace чи організації) | `400 invalid_request_error`, «You have reached your specified (workspace) API usage limits…» |
| стеля тарифного рівня | `429 rate_limit_error` без `retry-after`, `error.details.error_code = enforced_spend_limit_reached` |
| ліміт швидкості | `429 rate_limit_error` з `retry-after` |
| IP поза allowlist | `403 permission_error` |
| ключ на всю організацію без заголовка workspace | `400 invalid_request_error` |

Мапу цих помилок у рядки для студента веде сесія T392 у `app/api/ai/client.py` (записка між сесіями 2026-11-22).

## Як раджу для python-labs

1. **Workspace `python-labs`** (Settings → Workspaces). Для s-labs — свій: у маніфесті сервера `apps/s-labs/env.conf` уже є `ANTHROPIC_API_KEY!`. Один workspace на проєкт = окрема стеля й окремий рядок витрат.
2. **Стеля workspace — близько $40 на місяць.** Сайт сам рахує `AI_BUDGET_USD=30` (`app/api/ai/limits.py`) і зупиняє помічника ввічливо; стеля в Console — запобіжник за ним: якщо ключ витече або лічильник схибить, більше не спишеться.
3. **Два ключі в цьому workspace**: `python-labs-prod` — серверу, `python-labs-dev` — ноутбуку. Витік чи заміна одного не чіпає іншого, і у звіті видно, хто скільки витратив. Обидва: Linked account — ти, scope — workspace `python-labs`, строк — Never.
4. **Куди класти.**
   - Ноутбук: `app/api/.env`, рядок `ANTHROPIC_API_KEY=sk-ant-api03-…`; файл поза git (`.gitignore`), після запису — перезапуск дев-API.
   - Сервер: у маніфесті `vps-infra/apps/python-labs/env.conf` рядка `ANTHROPIC_API_KEY` ще **нема** — його треба додати, далі значення в `shared/env` і перезапуск API. Кроки з репетицією підготую окремо за словом (чуже репо, команди для сервера — спершу відтворити).
   - Секрет — у 1Password, як решта секретів проду ([T141](T141-C--env-secret-uploads.md)).
5. **Ключ у чат не вставляти**: чат лягає у витяги сесій (`.dev/.sessions/`) і в Dropbox. Вставити одразу у `.env`.
6. Ключ живе лише на бекенді (FastAPI); у Vue він не потрапляє — так і є в коді.

## Джерела

- Authentication — типи ключів, поля форми, строк дії, заголовок workspace: `https://platform.claude.com/docs/en/manage-claude/authentication`
- Workspaces — що ізольовано, ролі, ліміти, Default і Claude Code: `https://platform.claude.com/docs/en/manage-claude/workspaces`
- Rate limits — тарифні рівні, стелі витрат, відповіді API: `https://platform.claude.com/docs/en/api/rate-limits`
- IP allowlisting (бета): `https://platform.claude.com/docs/en/manage-claude/ip-allowlist`

Не перевірено: точні підписи двох варіантів scope у формі (звірено за змістом документації, не за екраном); як саме поповнюється баланс організації Vitalik-а — про це йому відповідала сесія T392.

## Твої думки та питання

> 
