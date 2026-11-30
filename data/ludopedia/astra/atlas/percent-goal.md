---
id: percent-goal
written: template
kind: new
name_ua: "Ціль — % поля"
zone: game-logic/win
games: 6
coin: wood
coin_seen: {"wood": 1}
---
# Ціль — % поля

## Суть
Ціль — % поля. Після дії, здатної завершити гру, перевір умову на оновленому полі. Для тесту візьми позицію за один хід до перемоги.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Який підсумок дає перемогу або наступну мету | Ціль — % поля · Відсоток і дуга прогресу навколо мініатюри зразка · Частка захопленого (є пропозиція з Xonix; підтверджую) | `maze-arcade/xonix` · `connect-rotate/shareflakes` · `maze-arcade/jezzball` |

Для чернетки можна взяти вісь «який підсумок дає перемогу або наступну мету».

## Приклади
1. **Xonix (Ксонікс) / Qix / Volfied** (`maze-arcade/xonix`) — Частка захопленого / ціль (Qix, Xonix, Paper.io). [Джерело](<https://uk.wikipedia.org/wiki/Xonix>)
2. **Shareflakes** (`connect-rotate/shareflakes`) — Відсоток і дуга прогресу навколо мініатюри зразка. [Джерело](<https://irregularhex.itch.io/shareflakes>)
3. **JezzBall** (`maze-arcade/jezzball`) — Частка захопленого (є пропозиція з Xonix; підтверджую). [Джерело](<https://en.wikipedia.org/wiki/JezzBall>)
4. **Gals Panic** (`maze-arcade/gals-panic`) — Ціль раунду — не % усього поля, а 80 % силуету — затемненої фігури на тлі. [Джерело](<https://en.wikipedia.org/wiki/Gals_Panic>)
5. **Paper.io (Пейпер-іо) і Paper.io 2** · **Для першого прототипу** (`maze-arcade/paper-io`) — Завдання (objectives) — ціль на сесію (захопити %, вбити N). [Джерело](<https://www.crazygames.com/game/paper-io-2>)

## Ціна
Запропонована ціна — ☘️. У файлах ігор — ☘️ 1. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`territory-capture` — Після замикання межі визнач, які клітини потрапили всередину, й онови їхнього власника.

## Непевне
—

## Чернетка картки
```yaml
- percent-goal: "☘️ Ціль — % поля ✍️ — Ціль — % поля."
```
