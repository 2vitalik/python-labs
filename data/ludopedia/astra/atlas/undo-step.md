---
id: undo-step
written: template
kind: catalog
name_ua: "Один крок назад"
zone: game-logic/history
games: 66
coin: tin
coin_seen: {}
---
# Один крок назад

## Суть
Клавіша (Z, Backspace) скасовує останній хід — поле, рахунок і лічильник ходів повертаються на крок назад; ще раз — уже ні.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| До якого стану можна повернутися | відкат до reveal · стерти щабель · Undo в Clear | `tactics/mage-knight` · `word-number/weaver` · `falling-match/puzzle-link` |

У каталозі слотів немає. Для обговорення можна взяти вісь «до якого стану можна повернутися». Серед тегів є кандидати у слоти: «Одиниця скасування — останній поштовх» (1), «Глибина історії скасування» (1). [Повний перелік і частоти](../01-tail.md).

## Приклади
1. **Mage Knight Board Game** (`tactics/mage-knight`) — Відкат: будь-яку дію можна забрати назад, доки не відкрито нову інформацію (тайл, карта, жетон, кидок) — вбудований undo до точки reveal. [Джерело](<https://www.ultraboardgames.com/mage-knight/game-rules.php>)
2. **Weaver (word ladder)** (`word-number/weaver`) — Клавіатура (фізична чи екранна): набрати слово, Enter — додати щабель, Backspace — стерти. [Джерело](<https://en.wikipedia.org/wiki/Word_ladder>)
3. **Puzzle Link (Renketsu Puzzle Tsunagete Pon!)** (`falling-match/puzzle-link`) — Undo на 1 зчищення (Clear All); Clear: фіксовані пазли з рекомендованою кількістю ходів і випадкові майже повні поля. [Джерело](<https://en.wikipedia.org/wiki/Puzzle_Link>)
4. **Shōbu (Шобу)** (`chess-abstract/shobu`) — Скасування пасивного до завершення ходу; повний undo-step — у грі з AI. [Джерело](<https://www.ultraboardgames.com/shobu/game-rules.php>)
5. **Inkshade** · **Для першого прототипу** (`tactics/inkshade`) — Undo руху до атаки: стан фігури «рушила, ще не атакувала» і відкат. [Джерело](<https://store.steampowered.com/app/3141310/Inkshade/>)

## Ціна
Каталог — 🌳. Окремої оцінки, однозначно прив’язаної до цієї механіки, у вибірці не знайдено.

## Сусіди
`undo-redo` — Скасування ходів: «Один крок назад» або «Скасування ходів без ліміту», поверх них — «Повернути скасоване» чи «Безперервне перемотування часу».

## Непевне
—
