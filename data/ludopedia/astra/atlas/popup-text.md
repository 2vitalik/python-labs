---
id: popup-text
written: template
kind: catalog
name_ua: "Спливний текст над клітиною"
zone: interface/hud
games: 23
coin: wood
coin_seen: {"wood": 1, "tin": 1}
---
# Спливний текст над клітиною

## Суть
Над клітиною події на мить спливає текст — «+100», «Combo ×3», шкода — і зникає. Виведи значення з поточного стану гри. Після ходу оновлюй його з того самого джерела, з якого правила читають позицію.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Які дії або факти лишаються видимими | шкоди, анімація атак · за кроки ланцюга · ) прямо на полі | `tower-lanes/hearthstone-battlegrounds` · `falling-match/x2-blocks` · `push-slide/mr-swop` |

У каталозі слотів немає. Для обговорення можна взяти вісь «які дії або факти лишаються видимими».

## Приклади
1. **Hearthstone Battlegrounds** (`tower-lanes/hearthstone-battlegrounds`) — Game-screen бою: два ряди, popup-text шкоди, анімація атак; після бою — шкода герою. [Джерело](<https://hearthstone.blizzard.com/en-us/news/23156373/introducing-hearthstone-battlegrounds>)
2. **X2 Blocks** (`falling-match/x2-blocks`) — Ланцюг із наростаючими +10/+20/+30 через popup-text. [Джерело](<https://www.bluestacks.com/apps/puzzle/x2-blocks-on-pc.html>)
3. **Mr. Swop** (`push-slide/mr-swop`) — Game-screen: зона 7×7, без HUD; тексти NPC і вигуки (popup-text) прямо на полі. [Джерело](<https://werxzy.itch.io/mr-swop>)
4. **Tiny Islands** (`board-digital/tiny-islands`) — Підрахунок: по черзі підсвічуються клітини кожного типу з числом очок на клітині (popup-text), хрестики на помилках (conflict-highlight), score-by-type — стовпчик очок за типами й сума. [Джерело](<https://dr-d-king.itch.io/tiny-islands>)
5. **Yushino** · **Для першого прототипу** (`word-number/yushino`) — Бульбашка очок над останньою плиткою, лише для валідного ходу. [Джерело](<https://www.148apps.com/words-with-friends/yushino-review/>)

## Ціна
Каталог — ☘️. У файлах ігор — ☘️ 1 · 🌳 1. Серед оцінок є така сама монетка.

## Сусіди
`objective-text` — Рядок на ігровому екрані каже словами, що зараз треба зробити («Збери 12 алмазів», «Дійди до виходу»), і сам міняється, коли ціль змінилась: за гру щонайменше дві різні цілі.

## Непевне
—
