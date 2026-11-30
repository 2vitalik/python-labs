---
id: editor-playtest
written: template
kind: catalog
name_ua: "Плейтест"
zone: levels/editor
games: 42
coin: tin
coin_seen: {}
---
# Плейтест

## Суть
Кнопка «Грати» в редакторі запускає рівень, який зараз на полі, без збереження у файл; вийшов із гри — повернувся в редактор із тим самим рівнем.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Що користувач може змінити або перевірити в редакторі | Editor-window · обовʼязковий (self-test) · редактор і тест-режим | `program-robots/karel` · `roguelike/castle-doctrine` · `thinky/forever-wonder-colour` |

У каталозі слотів немає. Для обговорення можна взяти вісь «що користувач може змінити або перевірити в редакторі».

## Приклади
1. **Karel the Robot (Reeborg's World)** (`program-robots/karel`) — Editor-window — палітра: орієнтація робота (N/E/S/W/випадкова), обʼєкти, плитки, заливка, тверді обʼєкти (паркан, міст), декор, фон-картинка; меню Set dimensions · Robot · World · Goal (robot/wall/objects). [Джерело](<https://reeborg.ca/reeborg.html>)
2. **The Castle Doctrine** (`roguelike/castle-doctrine`) — Self-test: опублікувати рівень можна лише після власного проходження без інструментів (доказ розвʼязності). [Джерело](<https://en.wikipedia.org/wiki/The_Castle_Doctrine>)
3. **Forever Wonder Colour** (`thinky/forever-wonder-colour`) — Editor-window — палітра плиток із підказкою-описом кожної, метадані рівня (назва, автор, глибини дверей), тест-режим записує реплей. [Джерело](<https://patashu.itch.io/forever-wonder-colour>)
4. **Banana** (`dig-gravity/banana`) — Level-editor: усі обʼєкти, регульований розмір мапи; збереження на касету Famicom Data Recorder; editor-playtest — грати відразу. [Джерело](<https://en.wikipedia.org/wiki/Banana_(1986_video_game)>)
5. **Railbound** · **Для першого прототипу** (`connect-rotate/railbound`) — Editor-window (PC): палітра елементів, тест рівня, публікація у Steam Workshop. [Джерело](<https://en.wikipedia.org/wiki/Railbound>)

## Ціна
Каталог — 🌳. Окремої оцінки, однозначно прив’язаної до цієї механіки, у вибірці не знайдено.

## Сусіди
`editor-undo` — Скасування й повернення дій у редакторі рівнів: поставив не те, стер чи залив — Ctrl+Z, повернути — Ctrl+Y.

## Непевне
—
