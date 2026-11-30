---
id: cascade-gravity
written: template
kind: new
name_ua: "Кожна клітина падає окремо"
zone: entities/move
games: 17
coin: tin
coin_seen: {"tin": 3}
---
# Кожна клітина падає окремо

## Суть
Після звільнення клітин перемісти елементи в доступні місця під ними. Повторюй перевірку до стабільного стану й лише тоді приймай наступний хід.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| На що впливає | позиція · швидкість | `falling-match/puyo-puyo` · `falling-match/bombliss` |
| Об’єкт і його поведінка | Кожна клітина падає окремо · Квадратна сітка земляних блоків, вид збоку · ⏳ підтверджую (Puyo, Dr. Mario) | `falling-match/puyo-puyo` · `dig-gravity/subterrarium` · `falling-match/puzznic` |

Для чернетки можна взяти вісь «на що впливає».

## Приклади
1. **Puyo Puyo (Пуйо Пуйо)** (`falling-match/puyo-puyo`) — Зверху падає пара пуйо (дві кольорові кульки); гравець зсуває й обертає її, а після приземлення кожна кулька падає окремо. 4+ звʼязаних по сторонах однакових кольорів лопаються, усе вище осідає — і якщо утворились нові групи, лопається знову: це ланцюг. [Джерело](<https://en.wikipedia.org/wiki/Puyo_Puyo>)
2. **Subterrarium** (`dig-gravity/subterrarium`) — Квадратна сітка земляних блоків, вид збоку; гравітація вниз діє на героїню й землю. [Джерело](<https://slimefriend.itch.io/subterrarium>)
3. **Puzznic** (`falling-match/puzznic`) — ⏳ підтверджую (Puyo, Dr. Mario). [Джерело](<https://en.wikipedia.org/wiki/Puzznic>)
4. **Tetris Worlds (режими-варіанти)** (`falling-match/tetris-worlds`) — Тетроміно — як у Tetris; у Cascade/Hot-Line після зчищення кожна фігура осідає окремо. [Джерело](<https://tetris.wiki/Tetris_Worlds>)
5. **BomBliss (Tetris 2 + BomBliss, Tetris Blast)** · **Для першого прототипу** (`falling-match/bombliss`) — Real-time падіння; у Contest гравітація прискорюється кожні три етапи. [Джерело](<https://tetris.wiki/Tetris_2_%2B_Bombliss>)

## Ціна
Запропонована ціна — 🌳. У файлах ігор — 🌳 3. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`gravity-fall` — Падіння без опори.

## Непевне
—

## Чернетка картки
```yaml
- cascade-gravity: "🌳 Кожна клітина падає окремо ✍️ — Після звільнення клітин перемісти елементи в доступні місця під ними."
```
