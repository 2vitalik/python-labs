---
id: capture-count-win
written: template
kind: new
name_ua: "Перемога за кількістю взятих"
zone: game-logic/win
games: 6
coin: wood
coin_seen: {"wood": 1}
---
# Перемога за кількістю взятих

## Суть
Перемога за кількістю взятих. Після дії, здатної завершити гру, перевір умову на оновленому полі. Для тесту візьми позицію за один хід до перемоги.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Який підсумок дає перемогу або наступну мету | є в сімʼї · Взяття без руху: фігура не стає на ворога, а лишається на місці й знімає його · Перемога за кількістю взятих | `chess-abstract/jungle` · `chess-abstract/rithmomachia` · `chess-abstract/abalone` |

Для чернетки можна взяти вісь «який підсумок дає перемогу або наступну мету».

## Приклади
1. **Jungle (Dou Shou Qi, «Джунглі», звірині шахи)** (`chess-abstract/jungle`) — Є в сімʼї. [Джерело](<https://en.wikipedia.org/wiki/Jungle_(board_game)>)
2. **Rithmomachia (Ритмомахія)** (`chess-abstract/rithmomachia`) — Взяття без руху: фігура не стає на ворога, а лишається на місці й знімає його (+card:capture-in-place). [Джерело](<https://en.wikipedia.org/wiki/Rithmomachia>)
3. **Abalone (Абалон)** (`chess-abstract/abalone`) — Перемога за кількістю взятих. [Джерело](<https://www.ultraboardgames.com/abalone/game-rules.php>)
4. **Pente (Пенте)** (`chess-abstract/pente`) — 10 / 15 взятих. [Джерело](<https://en.wikipedia.org/wiki/Pente>)
5. **Bagh-chal (Баґ-чал, «Тигри й кози»)** · **Для першого прототипу** (`chess-abstract/bagh-chal`) — Тут поріг 5. [Джерело](<https://en.wikipedia.org/wiki/Bagh-chal>)

## Ціна
Запропонована ціна — ☘️. У файлах ігор — ☘️ 1. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`king-capture-win` — Перемога взяттям короля (без шаху).

## Непевне
—

## Чернетка картки
```yaml
- capture-count-win: "☘️ Перемога за кількістю взятих ✍️ — Тут поріг 5."
```
