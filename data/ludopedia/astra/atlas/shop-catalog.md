---
id: shop-catalog
written: template
kind: catalog
name_ua: "Вітрина товарів"
zone: game-logic/economy
games: 147
coin: wood
coin_seen: {}
---
# Вітрина товарів

## Суть
Список із цінами й описами. Виконай одну операцію на відомому балансі. Перевір її ціну, новий залишок і випадок, коли ресурсів бракує.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Які операції доступні в крамниці | Shop-window Crazy Dave's Twiddydinkies (відкривається після 3-4) · вітрини offer · маски й апгрейди | `tower-lanes/plants-vs-zombies` · `tactics/mage-knight` · `push-slide/tomb-of-the-mask` |

У каталозі слотів немає. Для обговорення можна взяти вісь «які операції доступні в крамниці». Серед тегів є кандидати у слоти: «Ціна росте з кожною покупкою» (2). [Повний перелік і частоти](../01-tail.md).

## Приклади
1. **Plants vs. Zombies (Рослини проти зомбі)** (`tower-lanes/plants-vs-zombies`) — Shop-window Crazy Dave's Twiddydinkies (відкривається після 3-4) — слоти насіння, апгрейд-рослини, граблі, косарки для басейну/даху, Imitater, товари для саду. [Джерело](<https://en.wikipedia.org/wiki/Plants_vs._Zombies_(video_game)>)
2. **Mage Knight Board Game** (`tactics/mage-knight`) — У цифровій версії custom-window «вітрини» — offer Advanced Actions, Spells, Units: щораунду найнижча карта йде, решта зсуваються, зверху нова. [Джерело](<https://www.ultraboardgames.com/mage-knight/game-rules.php>)
3. **Tomb of the Mask** (`push-slide/tomb-of-the-mask`) — Shop-window: маски (16+ у Wikipedia, з v1.17 — зі здібностями), апгрейди power-up-ів (довша дія), пакети валюти за гроші. [Джерело](<https://en.wikipedia.org/wiki/Tomb_of_the_Mask>)
4. **Minami Lane** (`build-sim/minami-lane`) — Список будівель з ціною й умовами відкриття (shop-catalog). [Джерело](<https://en.wikipedia.org/wiki/Minami_Lane>)
5. **Acquire** · **Для першого прототипу** (`board-digital/acquire`) — AI, що оцінює злиття й купівлю акцій (жадібна оцінка мажоритету). [Джерело](<https://www.ultraboardgames.com/acquire/game-rules.php>)

## Ціна
Каталог — ☘️. Окремої оцінки, однозначно прив’язаної до цієї механіки, у вибірці не знайдено.

## Сусіди
`shop-between-levels` — Між рівнями гравець витрачає зароблене на постійні покращення — щонайменше два різні (швидкість, броня, нова зброя), — і вони діють на всіх наступних рівнях, а невитрачене переходить далі.

## Непевне
Каталог позначає цю картку як архівну.
