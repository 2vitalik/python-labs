---
id: chain-reaction
written: template
kind: catalog
name_ua: "Каскад і ланцюг"
zone: game-logic/score
games: 111
coin: bronze
coin_seen: {"bronze": 6, "silver": 1}
---
# Каскад і ланцюг

## Суть
Після того як поле осіло, нові збіги зникають самі, без ходу гравця, і так доки є що прибрати; кожен крок каскаду множить очки (Puyo Puyo, match-3); слот — множник.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Умова або наслідок правила | Каскад збігів · Ланцюгова реакція збігів · тварини й колоди, що світять | `falling-match/bejeweled` · `falling-match/puyo-puyo` · `push-slide/mistified` |

У картці вже є `multiplier` (Множник за крок).

## Приклади
1. **Bejeweled (1–3, Twist)** (`falling-match/bejeweled`) — Рахунок: базові очки за камінь у збігу × рівень (Classic) + бонус за спецкамені й каскад. [Джерело](<https://en.wikipedia.org/wiki/Bejeweled_3>)
2. **Puyo Puyo (Пуйо Пуйо)** (`falling-match/puyo-puyo`) — Ланцюгова реакція збігів. [Джерело](<https://en.wikipedia.org/wiki/Puyo_Puyo>)
3. **Mistified** (`push-slide/mistified`) — Колоди штовхають як у Sokoban, і рухома колода теж світить, тож лякає тварин; а тварини світять самі — звідси ланцюгові реакції. [Джерело](<https://store.steampowered.com/app/2338020/>)
4. **Trails of Tucana** (`board-digital/trails-of-tucana`) — Ланцюг бонусних відрізків (2-га памʼятка → відрізок → ще одна 2-га → …). [Джерело](<https://www.ultraboardgames.com/trails-of-tucana/game-rules.php>)
5. **Rompers** · **Для першого прототипу** (`maze-arcade/rompers`) — Ланцюгова червона плита (доміно) — каскад падінь з перевіркою кожного кроку. [Джерело](<https://en.wikipedia.org/wiki/Rompers_(video_game)>)

## Ціна
Каталог — 🥉. У файлах ігор — 🥉 6 · 🥈 1. Серед оцінок є така сама монетка.

## Сусіди
`tiebreak-chain` — Коли основний рахунок однаковий, порівняй наступний показник.

## Непевне
—
