---
id: enemy-reached-base
written: template
kind: catalog
name_ua: "Ворог дійшов до краю/бази"
zone: game-logic/lose
games: 57
coin: wood
coin_seen: {}
---
# Ворог дійшов до краю/бази

## Суть
Гра закінчується поразкою, щойно ворог дістався краю поля чи бази, яку треба захищати (зомбі дійшов до будинку в PvZ, ворожий танк — до орла в Battle City).

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Наслідок | поразка · зникнення з поля | `maze-arcade/space-invaders` · `tower-lanes/plants-vs-zombies` |
| Умова або наслідок правила | зомбі в будинку · Перемога: нема (нескінченні хвилі, рекорд) · атака доїхала до героя | `tower-lanes/plants-vs-zombies` · `maze-arcade/space-invaders` · `falling-match/dungeon-hearts` |

У каталозі слотів немає. Для обговорення можна взяти вісь «наслідок».

## Приклади
1. **Plants vs. Zombies (Рослини проти зомбі)** (`tower-lanes/plants-vs-zombies`) — Газонокосарка — зомбі дійшов до будинку → їде вздовж ряду, знищує всіх зомбі в ряду, зникає. [Джерело](<https://en.wikipedia.org/wiki/Plants_vs._Zombies_(video_game)>)
2. **Space Invaders (Космічні загарбники)** (`maze-arcade/space-invaders`) — Перемога: нема (нескінченні хвилі, рекорд). Поразка: 0 життів або строй дійшов донизу. Рахунок: 10/20/30 за прибульця, 50–300 за НЛО. [Джерело](<https://www.computerarcheology.com/Arcade/SpaceInvaders/>)
3. **Dungeon Hearts** (`falling-match/dungeon-hearts`) — Ворожа атака (сірий Striker, череп) — їде ліворуч; доїхала до краю → шкода герою цієї смуги; знищується Striker-ом у тому ж рядку/стовпці. [Джерело](<https://store.steampowered.com/app/229520/Dungeon_Hearts/>)
4. **StarVaders (Star★Vaders)** (`tactics/starvaders`) — Спуск рядами + зона Doom у нижніх 3 рядах + ліміт ходів, після якого Doom дають усі. [Джерело](<https://store.steampowered.com/app/2097570/StarVaders/>)
5. **Legion TD / Legion TD 2** · **Для першого прототипу** (`tower-lanes/legion-td`) — Протікання: коли смуга впала, решта біжить до спільного короля. [Джерело](<https://en.wikipedia.org/wiki/Legion_TD>)

## Ціна
Каталог — ☘️. Окремої оцінки, однозначно прив’язаної до цієї механіки, у вибірці не знайдено.

## Сусіди
`enemy-waves` — Вороги йдуть хвилями за розкладом рівня: у кожної хвилі свій склад і пауза перед нею, остання — велика фінальна.

## Непевне
—
