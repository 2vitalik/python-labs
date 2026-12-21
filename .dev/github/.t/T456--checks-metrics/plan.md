# T456 · Перевірки — безплатні метрики звіту й коду, ризик-група (сесія R плану T453) — план

`2026-12-20` · ⚙️ задача

Бриф — [T453 sessions/R-checks.md](../../../.t/T453--students-tables-plan/sessions/R-checks.md); спільне — [sessions/README.md](../../../.t/T453--students-tables-plan/sessions/README.md).

## Що

- `bin/checks` — метрики звіту (`rep.text`, `rep.level`) і коду (`code.size`, `code.span`, `code.scan`, `match`) з клонів і бази цілі → колекція `checks` (документ на студента, дата й версія порогів, повтор нічого не дублює); ризик-група `risk`.
- Колонки `cat: check` своїм блоком у `app/vue/src/site.js`; рядок таблиці — з `checks`.
- Вид «Перевірки» в папці «Кінець семестру».
- Чернетка завдання для сесії L — `.dev/.drafts/T456/`.

## Не роблю

Виклики моделі, оцінки, висновки про конкретних студентів; `bin/repos`, `core/**`.
