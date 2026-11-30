---
id: handicap-setup
written: template
kind: new
name_ua: "Гандикап прибиранням фігур/каменів"
zone: game-logic/difficulty
games: 7
coin: wood
coin_seen: {"wood": 1}
---
# Гандикап прибиранням фігур/каменів

## Суть
Гандикап прибиранням фігур/каменів. Для першої реалізації відтвори дію з останнього прикладу й перевір результат на одному ході.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Яку умову або правило змінює режим | Гандикап прибиранням фігур/каменів · тут камені на хоші · Match-setup: 2–4 гравці (Peloton: до 6), кольори, боти Peloton/Muscle, гандикап, вибір етапу | `chess-abstract/shogi` · `chess-abstract/go` · `board-digital/flamme-rouge` |

Для чернетки можна взяти вісь «яку умову або правило змінює режим».

## Приклади
1. **Shogi (Сьоґі, японські шахи)** (`chess-abstract/shogi`) — Гандикап прибиранням фігур/каменів. [Джерело](<https://en.wikipedia.org/wiki/Shogi>)
2. **Go (Ґо, вейці, бадук)** (`chess-abstract/go`) — КОЛИ game_start → ЯКЩО handicap = N ≥ 2 → ТО чорні ставлять N каменів (фіксовано на хоші — яп., AGA; вільно — кит., NZ), першими ходять білі, komi = 0.5. Одна аматорська ступінь ≈ один камінь. [Джерело](<https://en.wikipedia.org/wiki/Go_(game)>)
3. **Flamme Rouge** (`board-digital/flamme-rouge`) — Match-setup: 2–4 гравці (Peloton: до 6), кольори, боти Peloton/Muscle, гандикап, вибір етапу. [Джерело](<https://www.ultraboardgames.com/flamme-rouge/game-rules.php>)
4. **Phantom Go** (`hidden-deduction/phantom-go`) — Синхронізація після взяття: прибрати зняті камені з обох проєкцій. [Джерело](<https://www.chessprogramming.org/Phantom_Go>)
5. **Великі шогі — Chu shogi і Tenjiku shogi (Чу-шогі, Тендзіку-шогі)** · **Для першого прототипу** (`chess-abstract/large-shogi-variants`) — Handicap — кілька систем гандикапу в Middle Shogi Manual і градуйована система Колін Адамс. [Джерело](<https://en.wikipedia.org/wiki/Chu_shogi>)

## Ціна
Запропонована ціна — ☘️. У файлах ігор — ☘️ 1. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`pawn-promotion` — Пішак, що дійшов до останнього ряду, перетворюється на сильнішу фігуру — у шахах гравець обирає яку (дамка в шашках, зона перетворення в сьоґі).

## Непевне
—

## Чернетка картки
```yaml
- handicap-setup: "☘️ Гандикап прибиранням фігур/каменів ✍️ — Гандикап прибиранням фігур/каменів."
```
