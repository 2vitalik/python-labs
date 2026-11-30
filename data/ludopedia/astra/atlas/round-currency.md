---
id: round-currency
written: template
kind: catalog
name_ua: "Валюта в раунді"
zone: game-logic/economy
games: 307
coin: bronze
coin_seen: {}
---
# Валюта в раунді

## Суть
Під час раунду гравець заробляє валюту (сонця падають з неба й від соняшників, монети за ворогів) і тут-таки витрачає на нових юнітів; запас видно на екрані, і без нього посадити не можна. Панель покупок на ігровому екрані, що сіріє без запасу, входить сюди; окремий екран-вітрина — «Вікно магазину», покупки між рівнями — «Магазин між рівнями».

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Що визначає надходження або витрату ресурсу | сонце · золото · подібна валюта (gold bars) поза раундом: життя, ходи, бустери, відкриття епізоду | `tower-lanes/plants-vs-zombies` · `tactics/civilization` · `falling-match/candy-crush` |

У каталозі слотів немає. Для обговорення можна взяти вісь «що визначає надходження або витрату ресурсу».

## Приклади
1. **Plants vs. Zombies (Рослини проти зомбі)** (`tower-lanes/plants-vs-zombies`) — Сонце. [Джерело](<https://en.wikipedia.org/wiki/Plants_vs._Zombies_(video_game)>)
2. **Civilization (бойовий шар юнітів, I–VI)** (`tactics/civilization`) — Золото. [Джерело](<https://en.wikipedia.org/wiki/Civilization_V>)
3. **Candy Crush Saga** (`falling-match/candy-crush`) — Shop-window + round-currency-подібна валюта (gold bars) поза раундом: життя, ходи, бустери, відкриття епізоду. [Джерело](<https://en.wikipedia.org/wiki/Candy_Crush_Saga>)
4. **Empire Builder (crayon rails)** (`connect-rotate/empire-builder`) — Гроші за доставки → витрати на колію й апгрейд. [Джерело](<https://en.wikipedia.org/wiki/Empire_Builder_(board_game)>)
5. **Cacao (Какао)** · **Для першого прототипу** (`board-digital/cacao`) — End-screen: розклад — храми (6/3), сонце, вода, золото; тай-брейк какао. [Джерело](<https://www.ultraboardgames.com/cacao/game-rules.php>)

## Ціна
Каталог — 🥉. Окремої оцінки, однозначно прив’язаної до цієї механіки, у вибірці не знайдено.

## Сусіди
`shop-between-levels` — Між рівнями гравець витрачає зароблене на постійні покращення — щонайменше два різні (швидкість, броня, нова зброя), — і вони діють на всіх наступних рівнях, а невитрачене переходить далі.

## Непевне
—
