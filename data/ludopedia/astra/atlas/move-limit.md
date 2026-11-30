---
id: move-limit
written: template
kind: catalog
name_ua: "Ліміт ходів на рівень"
zone: game-logic/lose
games: 62
coin: wood
coin_seen: {"wood": 6, "tin": 1}
---
# Ліміт ходів на рівень

## Суть
На рівень дано N ходів; скінчились — рівень провалено (XOR, Helltaker). Лічильник на екрані — «Лічильник ходів» (може йти й униз), обмеження за часом — «Вичерпано час».

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Умова або наслідок правила | 15 бітів / пул Force · ліміт фігур Contest · бюджет кроків раунду | `tactics/battlecon` · `falling-match/bombliss` · `push-slide/shrink-rooms` |

У картці вже є `limit` (Ходів на рівень). Серед тегів є кандидати у слоти: «Яку ціль треба виконати до останнього ходу» (10), «Окремий бюджет ходів поверху» (2). [Повний перелік і частоти](../01-tail.md).

## Приклади
1. **BattleCON** (`tactics/battlecon`) — Годинник: War of Indines — 15 бітів; v4 — пул 45 Force, що вичерпується щобіта, потім один фінальний бит. [Джерело](<https://rulespal.com/battlecon-war-of-indines/rulebook>)
2. **BomBliss (Tetris 2 + BomBliss, Tetris Blast)** (`falling-match/bombliss`) — Contest: ліміт фігур із бонусами за великі вибухи + прогресія набору поліоміно. [Джерело](<https://tetris.wiki/Tetris_2_%2B_Bombliss>)
3. **Shrink Rooms** (`push-slide/shrink-rooms`) — Хід = крок гравця; раунд = кілька кроків (бюджет позначено рожевими стрілками), після раунду — стискання. [Джерело](<https://store.steampowered.com/app/3409430/Shrink_Rooms/>)
4. **Stomp!** (`grid-platformer/stomp`) — Ліміт 300 ходів + рекорд у збереженні + бонус за непрямі руйнування. [Джерело](<https://st33d.itch.io/stomp>)
5. **Counterfill** · **Для першого прототипу** (`pencil-logic/counterfill`) — Лічильник ходів (тут — рівно n, не «до нуля»). [Джерело](<https://permatemp.itch.io/counterfill>)

## Ціна
Каталог — ☘️. У файлах ігор — ☘️ 6 · 🌳 1. Серед оцінок є така сама монетка.

## Сусіди
`time-out` — Час рівня вийшов (лічильник «час» дійшов до 0) — мінус життя чи поразка (Frogger, Boulder Dash).

## Непевне
—
