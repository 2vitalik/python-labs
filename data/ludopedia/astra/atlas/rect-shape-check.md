---
id: rect-shape-check
written: template
kind: new
name_ua: "Область має бути прямокутником"
zone: game-logic/constraints
games: 6
coin: wood
coin_seen: {"wood": 1}
---
# Область має бути прямокутником

## Суть
Область має бути прямокутником. Запиши перевірку як функцію від стану поля. Підготуй дві схожі позиції, в одній з яких порушено рівно одну умову.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Яка властивість об’єднує групу клітин | Область має бути прямокутником · Біла область — має бути прямокутником: прямим або повернутим на 45° · Перевірка puzz.link «внутрішня порожня область не прямокутник» | `pencil-logic/shikaku` · `pencil-logic/shakashaka` · `pencil-logic/scrin` |

Для чернетки можна взяти вісь «яка властивість об’єднує групу клітин».

## Приклади
1. **Shikaku (Шікаку, Rectangles, Divide by Box)** (`pencil-logic/shikaku`) — Область має бути прямокутником. [Джерело](<https://www.nikoli.co.jp/en/puzzles/shikaku/>)
2. **Shakashaka (シャカシャカ)** (`pencil-logic/shakashaka`) — Біла область — має бути прямокутником: прямим або повернутим на 45°. [Джерело](<https://www.nikoli.co.jp/en/puzzles/shakashaka/>)
3. **Scrin (スクリン, «Екран»)** (`pencil-logic/scrin`) — Перевірка puzz.link «внутрішня порожня область не прямокутник». [Джерело](<https://www.janko.at/Raetsel/Scrin/index.htm>)
4. **The Artisan of Glimmith** (`pencil-logic/the-artisan-of-glimmith`) — Канонічна форма поліоміно з поворотами й віддзеркаленнями; Gemini, Delta, Mismatch, Shape Bank, Polyomino — порівняння ключів. [Джерело](<https://store.steampowered.com/app/4160210/The_Artisan_of_Glimmith/>)
5. **Rectangle-Slider** · **Для першого прототипу** (`pencil-logic/rectangle-slider`) — Перевірка «кожна компонента — суцільний прямокутник» (bbox = площа). [Джерело](<https://shyeheya.wixsite.com/shyesstuff/post/93gappcollectionii>)

## Ціна
Запропонована ціна — ☘️. У файлах ігор — ☘️ 1. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`shape-identity-check` — Звʼязна група = форма з набору з точністю до поворотів/дзеркал.

## Непевне
—

## Чернетка картки
```yaml
- rect-shape-check: "☘️ Область має бути прямокутником ✍️ — Область має бути прямокутником."
```
