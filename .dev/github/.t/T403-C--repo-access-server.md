# T403 · Доступ сервера до репозиторіїв студентів — бот-акаунт, GitHub App чи ключі

`2026-11-21` · 🔆 clarification

Задум — [T402](T402-P--code-claims-design.md) §5 · код — [T401](T401--code-claims/plan.md) · вибір — [T404](T404-Q--code-claims-choices.md) Q7 · чому досі ноутбук — [T247](T247--repos-auto/report.md), механіка колаборатора — [T48](T48-C--collaborator-access.md). Звірено з docs.github.com, листопад 2026; непідтверджене — «(?)».

## Вердикт

- **Радимо GitHub App курсу**: лише читання коду, лише репозиторій, який студент сам обрав; токен на годину, звужений до одного репозиторію; вебхук `push` — про новий коміт сервер дізнається за секунди.
- Від тебе — зареєструвати App: одна форма на GitHub, ≈15 хв, один раз.
- Від студента — чотири кліки за посиланням із сайту, ≈1 хв.

## Звідки питання

Зараз ([T247](T247--repos-auto/report.md)) ноутбук щогодини робить `pull` під твоїм акаунтом `2vitalik` і шле на сайт факти; сервер не тримає жодного секрету GitHub. Ціна — запізнення до години, залежність від ноутбука, нема «перечитати зараз».

Тим самим акаунтом сервер читати не може: fine-grained PAT чужих репозиторіїв колаборатора не бачить, а classic PAT чи SSH-ключ `2vitalik` — це запис у все, до чого має доступ твій акаунт. Варто знати: колаборатор особистого репозиторію завжди має запис — `2vitalik` і зараз може писати в усі репозиторії студентів.

## Шість варіантів

| | Студент робить | На сервері | Якщо витече | `push` одразу | Бекенд |
|:--|:--|:--|:--|:--|:--|
| **A** бот-акаунт у collaborators | додає бота, як зараз `2vitalik` | classic PAT `repo` або SSH-ключ бота | **запис** у всі репозиторії, де бот колаборатор; PAT без строку | ні — опитування `git ls-remote` | S |
| **B** GitHub App | посилання → Install → Only select repositories → свій репозиторій → Install | ключ App (`.pem`) і секрет вебхука | читання коду обраних репозиторіїв; токен — година й один студент | **так** | M |
| **C** deploy key | вставляє ключ із сайту в Settings → Deploy keys, **без** «Allow write access» | ≈110 приватних SSH-ключів | читання всіх (запис — де студент поставив галочку); ключі без строку, відкликає лише студент | ні — опитування | S |
| **D** OAuth App, scope `repo` | «Увійти через GitHub» → Authorize | ≈110 токенів у базі | **запис у всі репозиторії** кожного студента, і в чужих організаціях, де він член | ні | S–M |
| **E** публічні репозиторії | Change visibility → Public | нічого | секрету нема, але код бачать усі | ні | XS |
| **F** як зараз | нічого нового | нічого GitHub-ового | з сервера — нічого | ні | є |

Пастки:
- **A** — колаборатор особистого репозиторію read-only не буває; fine-grained PAT тут не діє; ToS — щонайбільше один безкоштовний машинний акаунт, і реєструє його людина, не бот.
- **B** — `installation_id` на Setup URL можна підробити (звірка — нижче); студент може обрати «All repositories»; вебхуку потрібна публічна HTTPS-адреса.
- **C** — один ключ = один репозиторій; лише git по SSH, REST недоступний; що ключ read-only, сервер перевірити не може.
- **D** — read-only scope для приватного коду не існує. **E** — списування: питання доброчесності, не техніки.

## Чому App

1. Лише читання вмісту й лише обраного репозиторію — запис неможливий навіть після витоку.
2. На сервері нема жодного користувацького токена, лише ключ App. Замінюєш його сам за хвилину (до 25 ключів: новий → старий видалити), не просячи студентів. Витік ключа — постійний вхід від імені App, тож ключ поза git, права 600.
3. Токени — на годину, звужені до одного репозиторію.
4. Вебхук `push` — сервер знає про новий коміт одразу.
5. Студентові — чотири кліки, без копіювання ключів. Ціна — бекенд M: JWT, токен, Setup URL, вебхук; ≈150 рядків.

## Кроки

**Ти, один раз (≈15 хв)** — github.com → аватар → Settings → Developer settings → GitHub Apps → **New GitHub App**:
1. Name — стане адресою `github.com/apps/<slug>`; Homepage URL — сайт курсу.
2. Setup URL — `https://<сайт>/api/github/installed`, позначити **Redirect on update**.
3. Webhook: Active, URL `https://<сайт>/api/github/webhook`, Webhook secret — довгий випадковий рядок.
4. Permissions → Repository → **Contents: Read-only**, більше нічого. Subscribe to events → **Push**.
5. Where can this GitHub App be installed? → **Any account** → Create GitHub App.
6. **Generate a private key** → `.pem` на сервер; записати Client ID і App ID. Marketplace і верифікація не потрібні.

**Студент (≈1 хв):**
1. На сайті «Підключити GitHub» → `https://github.com/apps/<slug>/installations/new?state=<підписаний id студента>`.
2. **Install** → **Only select repositories** → репозиторій лаб → **Install**.
3. GitHub повертає на сайт: «Підключено: owner/repo».
4. Змінити репозиторій згодом: Settings → Applications → Installed GitHub Apps → Configure.

**Сервер — виклики API:**
- JWT: RS256, `exp` не далі 10 хв, `iss` — Client ID. Токен: `POST /app/installations/{id}/access_tokens` з `repository_ids: [id]` і `permissions: {contents: read}` → живе годину.
- Повернення на Setup URL (`?installation_id=…`): параметру не вірити. `GET /app/installations/{id}` → `account.login` має збігтися з GitHub-логіном студента на сайті; `GET /installation/repositories` → рівно один репозиторій; одна інсталяція — одному студентові. Строгіше — OAuth під час встановлення й `GET /user/installations` (+1 клік Authorize).
- Код на коміті: `GET /repos/{owner}/{repo}/tarball/{sha}` → 302 → адреса з `Location` живе 5 хв. Або `git fetch https://x-access-token:<token>@github.com/owner/repo.git <sha>` — токен не писати в `remote.origin.url`.
- Вебхук: `X-Hub-Signature-256` — HMAC-SHA256 сирого тіла, порівняння `hmac.compare_digest`. `push` → `repository.full_name`, `ref`, `after` → черга скану. `installation` (`deleted`, `suspend`) і `installation_repositories` (`added` / `removed`) → оновити звʼязку «студент ↔ інсталяція ↔ репозиторій».
- Ліміт — щонайменше 5 000 запитів на годину на інсталяцію (?) — для ≈110 студентів із запасом.

**Перший крок**: App на твоєму акаунті (власник App не дає йому доступу до самого акаунта) → встановити на свій тестовий приватний репозиторій → на сервері JWT → токен → tarball. Далі `/api/github/installed` і вебхук, пілот на 2–3 студентах, потім посилання всім; хто не підключився — лишається на F.

## Що це відкриває

- **Скан одразу після `push`**: вебхук → той самий `scan.run.scan()` на сервері ([T401](T401--code-claims/plan.md) §1) → панель «У твоєму коді» за секунди, а не до години; і кнопка «перечитати зараз» (задача T401).
- **Рецензії лаб на сервері** через ключ API ([T393](../../platform/.t/T393-C--anthropic-api-keys.md)) замість ноутбука й підписки: сервер сам бере код коміту зрізу й шле моделі; окремий рахунок, ліміти підписки не чіпає ([T402](T402-P--code-claims-design.md) §4).
- Щогодинний `auto` на ноутбуці лишається запасним — для тих, хто App не встановив.

## Джерела

- Акаунти й колаборатори: [ToS B.3](https://docs.github.com/en/site-policy/github-terms/github-terms-of-service) · [права в особистому репозиторії](https://docs.github.com/en/account-and-profile/reference/permission-levels-for-a-personal-account-repository) · [REST collaborators](https://docs.github.com/en/rest/collaborators/collaborators) · [invitations](https://docs.github.com/en/rest/collaborators/invitations) · [changelog 2020: запрошення на 7 днів](https://github.blog/changelog/2020-02-05-self-expiring-repository-and-organization-invitations/)
- Ключі й токени: [deploy keys](https://docs.github.com/en/authentication/connecting-to-github-with-ssh/managing-deploy-keys) · [PAT](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens) · [OAuth scopes](https://docs.github.com/en/apps/oauth-apps/building-oauth-apps/scopes-for-oauth-apps) · [відкликання токенів](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/token-expiration-and-revocation)
- GitHub App: [public / private](https://docs.github.com/en/apps/creating-github-apps/registering-a-github-app/making-a-github-app-public-or-private) · [реєстрація](https://docs.github.com/en/apps/creating-github-apps/registering-a-github-app/registering-a-github-app) · [Setup URL](https://docs.github.com/en/apps/creating-github-apps/registering-a-github-app/about-the-setup-url) · [`state` у посиланні](https://docs.github.com/en/apps/sharing-github-apps/sharing-your-github-app) · [JWT](https://docs.github.com/en/apps/creating-github-apps/authenticating-with-a-github-app/generating-a-json-web-token-jwt-for-a-github-app) · [токен інсталяції](https://docs.github.com/en/apps/creating-github-apps/authenticating-with-a-github-app/generating-an-installation-access-token-for-a-github-app) · [приватні ключі](https://docs.github.com/en/apps/creating-github-apps/authenticating-with-a-github-app/managing-private-keys-for-github-apps) · [встановлені App](https://docs.github.com/en/apps/using-github-apps/reviewing-and-modifying-installed-github-apps)
- API: [REST apps](https://docs.github.com/en/rest/apps/apps) · [installations](https://docs.github.com/en/rest/apps/installations) · [вхід як інсталяція](https://docs.github.com/en/apps/creating-github-apps/authenticating-with-a-github-app/authenticating-as-a-github-app-installation) · [user access token](https://docs.github.com/en/apps/creating-github-apps/authenticating-with-a-github-app/generating-a-user-access-token-for-a-github-app) · [contents / tarball](https://docs.github.com/en/rest/repos/contents) · [права App на маршрути](https://docs.github.com/en/rest/authentication/permissions-required-for-github-apps) · [ліміти REST](https://docs.github.com/en/rest/using-the-rest-api/rate-limits-for-the-rest-api)
- Вебхуки: [події й payload](https://docs.github.com/en/webhooks/webhook-events-and-payloads) · [перевірка підпису](https://docs.github.com/en/webhooks/using-webhooks/validating-webhook-deliveries)

## Не підтверджено (?)

- Чи передає GitHub `state` (і `setup_action`) на Setup URL — сторінка називає лише `installation_id`.
- Чи додається Metadata: Read-only сама — так кажуть лише старі доки; нові: «GitHub Apps don't have any permissions by default».
- Чи приходять `installation` / `installation_repositories` без окремої підписки; чи є поле `installation` у payload `push`.
- Чи приймає `tarball/{ref}` SHA коміту — `ref` у доках не описано.
- 5 000 запитів/год саме на кожну інсталяцію — випливає з формулювання, прямо не сказано; ліміти на `git clone` і архіви не названо.
- Для A: строк запрошення 7 днів (лише changelog 2020); яким токеном приймати запрошення через API; що fine-grained PAT не дає й читання — випливає з «resources owned by a single user or organization».

## Твої думки та питання

> 
