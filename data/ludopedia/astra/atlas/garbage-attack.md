---
id: garbage-attack
written: template
kind: catalog
name_ua: "Сміття на поле суперника"
zone: game-logic/opponent
games: 47
coin: bronze
coin_seen: {"bronze": 4}
---
# Сміття на поле суперника

## Суть
У грі на двох полях успіх одного шкодить другому: прибрав кілька рядів чи ланцюг — у суперника знизу виростають рядки сміття з дірою (Tetris, Puyo Puyo); власним успіхом можна погасити сміття, що летить до тебе. Самі два поля — «Два поля одночасно».

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Як надіслана перешкода змінює поле суперника | Сміття супернику · Sun puyo (Sun) — лопання додає сміття суперникові без очок · є, Tetris | `falling-match/tetris` · `falling-match/puyo-puyo` · `tower-lanes/random-dice` |

У каталозі слотів немає. Для обговорення можна взяти вісь «як надіслана перешкода змінює поле суперника».

## Приклади
1. **Tetris (Тетрис, Tetris Guideline)** (`falling-match/tetris`) — Спершу гасить чергу вхідного сміття, залишок летить супернику». [Джерело](<https://tetris.wiki/Tetris_Guideline>)
2. **Puyo Puyo (Пуйо Пуйо)** (`falling-match/puyo-puyo`) — Sun puyo (Sun) — лопання додає сміття суперникові без очок. [Джерело](<https://en.wikipedia.org/wiki/Puyo_Puyo>)
3. **Random Dice (+ Rush Royale)** (`tower-lanes/random-dice`) — У PvP убиті тобою монстри переходять на доріжку суперника (garbage-attack). [Джерело](<https://en.wikipedia.org/wiki/Rush_Royale>)
4. **Shovel Knight Pocket Dungeon** (`roguelike/shovel-knight-pocket-dungeon`) — Versus із «прискоренням» поля суперника за вбивства. [Джерело](<https://en.wikipedia.org/wiki/Shovel_Knight_Pocket_Dungeon>)
5. **Bomberman: Panic Bomber (ぱにっくボンバー)** · **Для першого прототипу** (`falling-match/panic-bomber`) — Знищує бомби, голови, сміття й камені; send_garbage(scorched, many). [Джерело](<https://en.wikipedia.org/wiki/Bomberman:_Panic_Bomber>)

## Ціна
Каталог — 🥉. У файлах ігор — 🥉 4. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`simultaneous-versus` — Двоє грають одночасно, кожен на своєму полі на одному екрані з однаковими умовами (той самий seed).

## Непевне
—
