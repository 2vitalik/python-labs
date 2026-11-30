---
id: piece-rotate-flip
written: template
kind: catalog
name_ua: "Поворот фігури чи плитки"
zone: entities/legality
games: 73
coin: tin
coin_seen: {"tin": 1}
---
# Поворот фігури чи плитки

## Суть
Ввід повертає, а за потреби й віддзеркалює фігуру чи плитку: разом з нею повертаються її клітини чи виходи; поворот — окремий хід або підготовка перед тим, як поставити.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Як фігура може змінити орієнтацію | Ввід не впливає на time line: гравець лише кладе фігури · форма з точністю до поворотів/відбиттів · поворот і дзеркало перед застосуванням | `falling-match/lumines` · `pencil-logic/pentominous` · `thinky/droplets` |

У каталозі слотів немає. Для обговорення можна взяти вісь «як фігура може змінити орієнтацію».

## Приклади
1. **Lumines (Люмінес)** (`falling-match/lumines`) — Ввід не впливає на time line: гравець лише кладе фігури; керування темпом — тільки через вибір скіна (Single Skin / Skin Edit). [Джерело](<https://en.wikipedia.org/wiki/Lumines:_Puzzle_Fusion>)
2. **Pentominous («Пентамінус»)** (`pencil-logic/pentominous`) — Однакова форма з точністю до поворотів і відбиттів (Pentominous, LITS, Double Choco). [Джерело](<https://www.gmpuzzles.com/blog/pentominous-rules-info/>)
3. **Droplets** (`thinky/droplets`) — Коліщатко — поворот на 90°; X, середня кнопка або екранна кнопка flip — дзеркало. [Джерело](<https://juner.itch.io/droplets>)
4. **Patchwork (Печворк)** (`board-digital/patchwork`) — Підказка/AI «яка латка вигідніша»: оцінка ґудзики/час/площа + перевірка, чи взагалі вміщається (перебір орієнтацій і позицій). [Джерело](<https://www.ultraboardgames.com/patchwork/game-rules.php>)
5. **L game (L-гра)** · **Для першого прототипу** (`chess-abstract/l-game`) — 8 орієнтацій L через поворот і віддзеркалення, перевірка накладання на 4×4. [Джерело](<https://en.wikipedia.org/wiki/L_game>)

## Ціна
Каталог — 🌳. У файлах ігор — 🌳 1. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`shared-neutral-piece` — Нейтральна фігура, доступна обом сторонам.

## Непевне
—
