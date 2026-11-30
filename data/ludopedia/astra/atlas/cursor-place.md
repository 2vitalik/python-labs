---
id: cursor-place
written: template
kind: catalog
name_ua: "Поставити обʼєкт курсором на вільну клітину"
zone: entities/legality
games: 120
coin: tin
coin_seen: {"wood": 2}
---
# Поставити обʼєкт курсором на вільну клітину

## Суть
Гравець обирає клітину — і туди ставиться обʼєкт, якщо клітина вільна й дозволена; на зайняту чи заборонену не ставиться (рослини в PvZ, щити в New Ball Game). Плата — «Валюта в раунді», заборона перекрити шлях — «Перевірка досяжності», екран розстановки — «Розстановка перед партією»; фігуру з кількох клітин чи з руки ставлять «Викладання поліоміно на сітку» й «Дроп узятої фігури на поле».

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Чим обмежено місце викладання | Хід виставленням · видих матерії під курсор · поставити ферзя | `chess-abstract/reversi` · `dig-gravity/from-dust` · `pencil-logic/n-queens-knights-tour` |

У каталозі слотів немає. Для обговорення можна взяти вісь «чим обмежено місце викладання».

## Приклади
1. **Reversi / Othello (Реверсі)** (`chess-abstract/reversi`) — У Microsoft Reversi команда меню Pass передає перший хід компʼютеру або пропускає хід без легального виставлення. [Джерело](<https://en.wikipedia.org/wiki/Reversi>)
2. **From Dust** (`dig-gravity/from-dust`) — Геймпад: RT — вдих матерії під курсором, LT — видих (Kotaku); курсор — стік. [Джерело](<https://en.wikipedia.org/wiki/From_Dust>)
3. **N-queens і Knight's tour (задача ферзів, хід коня)** (`pencil-logic/n-queens-knights-tour`) — Час статичний; хід = поставити/зняти ферзя або зробити наступний хід конем. [Джерело](<https://en.wikipedia.org/wiki/Eight_queens_puzzle>)
4. **SimEarth (сітковий шар і Daisyworld)** (`build-sim/simearth`) — Миша: панель інструментів Edit Window — Place Life, Trigger Event, Plant Biome (підменю з утриманням кнопки), Set Altitude (клік перемикає raise ↔ lower), Move (drag), Examine (утримання й ведення курсором оновлює дані). [Джерело](<https://archive.org/details/Mac_SimEarth_manual>)
5. **Gonnect** · **Для першого прототипу** (`chess-abstract/gonnect`) — Хід = поставити один камінь на порожній перетин; пасу нема. [Джерело](<https://en.wikipedia.org/wiki/Gonnect>)

## Ціна
Каталог — 🌳. У файлах ігор — ☘️ 2. У знайдених окремих оцінках цієї монетки немає.

## Сусіди
`polyomino-placement` — Гравець ставить на сітку фігуру з кількох клітин.

## Непевне
—
