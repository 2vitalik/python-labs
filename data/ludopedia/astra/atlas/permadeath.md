---
id: permadeath
written: template
kind: catalog
name_ua: "Смерть стирає збереження"
zone: game-logic/lose
games: 109
coin: wood
coin_seen: {"wood": 2}
---
# Смерть стирає збереження

## Суть
Загинув — забіг закінчено назавжди: сейв видаляється, і переграти з нього не можна (роглайки, hardcore-режим). Саме збереження — «Збереження в один слот».

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Який стан завершує участь у грі | Permadeath + save-and-quit (один сейв, видаляється при завантаженні · ), смерть головного героя — кінець гри · героїв | `roguelike/nethack` · `tactics/langrisser` · `tower-lanes/darkest-dungeon` |

У каталозі слотів немає. Для обговорення можна взяти вісь «який стан завершує участь у грі».

## Приклади
1. **NetHack** (`roguelike/nethack`) — Permadeath + save-and-quit (один сейв, видаляється при завантаженні; save scumming — чітерство за звичаєм). [Джерело](<https://en.wikipedia.org/wiki/NetHack>)
2. **Langrisser** (`tactics/langrisser`) — Перманентна смерть героїв (permadeath), смерть головного героя — кінець гри. [Джерело](<https://en.wikipedia.org/wiki/Langrisser>)
3. **Darkest Dungeon** (`tower-lanes/darkest-dungeon`) — Permadeath героїв; прогресія класів і вмінь у місті; вибір 4 з 7 вмінь — підготовка до позицій. [Джерело](<https://en.wikipedia.org/wiki/Darkest_Dungeon>)
4. **CiniCross** (`pencil-logic/cinicross`) — Mode-hardcore-подібний забіг (permadeath) із continue — збереження наприкінці кожного поверху, Steam Cloud. [Джерело](<https://store.steampowered.com/app/3933120/CiniCross/>)
5. **Harmless7DRL** · **Для першого прототипу** (`roguelike/harmless-7drl`) — Permadeath: сейв лише при виході, стирається при завантаженні. [Джерело](<https://www.roguetemple.com/7drl/2010/>)

## Ціна
Каталог — ☘️. У файлах ігор — ☘️ 2. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`save-single-slot` — Стан гри — поле, сутності з їхніми станами, рахунок, життя, рівень, таймери — пишеться у файл, і після перезапуску гра продовжується з того самого місця.

## Непевне
—
