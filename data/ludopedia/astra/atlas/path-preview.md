---
id: path-preview
written: template
kind: catalog
name_ua: "Превʼю шляху до цілі"
zone: interface/hud
games: 43
coin: tin
coin_seen: {"tin": 1}
---
# Превʼю шляху до цілі

## Суть
Перед рухом на полі намальовано шлях, яким сутність піде до обраної клітини (клік у Lines, підказка в лабіринті); змінив ціль — шлях перемалювався. Сам пошук шляху — «Пошук шляху BFS / A*», ліміт підказок — «Підказка з лімітом»; тут — лише малюнок.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Що показано | число · підсвітка | `push-slide/punt-mazes` · `board-digital/karuba` |
| Спосіб перевірки | пошук у ширину · лічильник | `board-digital/karuba` · `push-slide/punt-mazes` |

У каталозі слотів немає. Для обговорення можна взяти вісь «що показано».

## Приклади
1. **Civilization (бойовий шар юнітів, I–VI)** (`tactics/civilization`) — HP-смуги над юнітами, межі культури. [Джерело](<https://en.wikipedia.org/wiki/Civilization_V>)
2. **Phutball (Philosopher's Football, Хутбол)** (`chess-abstract/phutball`) — Path-preview: усе дерево досяжних серій (до воріт — окремим кольором), щоб людина бачила «виграш в один хід». [Джерело](<https://en.wikipedia.org/wiki/Phutball>)
3. **Punt mazes** (`push-slide/punt-mazes`) — Game-screen: поле без лічильників; HUD — path-preview (напрямні: хрестики там, де зупиниться штовхач, ромби там, де впаде шайба) і спалах недопустимого приземлення. [Джерело](<https://chz.itch.io/punt-mazes>)
4. **Karuba (Каруба)** (`board-digital/karuba`) — Рух: клік по досліднику → підсвітка досяжних за очками тайлів (path-preview, BFS по стежках з урахуванням зайнятих тайлів) → клік по цілі. [Джерело](<https://www.ultraboardgames.com/karuba/game-rules.php>)
5. **Paper Mario: The Origami King — бойова кільцева сітка** · **Для першого прототипу** (`push-slide/paper-mario-the-origami-king`) — Підсвічений шлях стрілок (після Cheer у бос-бою). [Джерело](<https://www.mariowiki.com/Paper_Mario:_The_Origami_King>)

## Ціна
Каталог — 🌳. У файлах ігор — 🌳 1. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`highlights` — Сімʼя підсвіток на полі: виділена клітина, легальні ходи, конфлікти, останній хід, досяжні клітини, зона ураження, намір ворога, шлях.

## Непевне
—
