---
id: pause-menu
written: template
kind: catalog
name_ua: "Пауза-меню"
zone: interface/menus
games: 45
coin: tin
coin_seen: {}
---
# Пауза-меню

## Суть
Поверх гри — меню щонайменше з двох пунктів, серед них «Продовжити» (а ще «Почати рівень заново», «Головне меню»); продовжив — усе з того самого місця. У покроковій грі меню по Esc поверх поля — теж ця картка, хоч «Пауза» там не заявляється. Саму зупинку часу рахує «Пауза», повернення рівня на старт — «Рестарт рівня з початку»: вікно платить за меню, вони — за дію.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Які дані показано і що можна зробити з цього екрана | іконки без тексту (коментар на itch), звідти — варпи на початки стадій · системне меню PICO-8 з двома перемикачами · меню PICO-8 з пунктами гри — level select | `grid-platformer/elechead` · `hidden-deduction/rock-paper-sweeper` · `thinky/droplets` |

У каталозі слотів немає. Для обговорення можна взяти вісь «які дані показано і що можна зробити з цього екрана».

## Приклади
1. **ElecHead** (`grid-platformer/elechead`) — Pause-menu — іконки без тексту (коментар на itch), звідти — варпи на початки стадій. [Джерело](<https://en.wikipedia.org/wiki/ElecHead>)
2. **Rock Paper Sweeper** (`hidden-deduction/rock-paper-sweeper`) — Pause-menu — системне меню PICO-8 з двома перемикачами. [Джерело](<https://puleo.itch.io/rps>)
3. **Droplets** (`thinky/droplets`) — Pause-menu: меню PICO-8 з пунктами гри — level select · dpad: — / lvl / spin · spin delay · delete save file. [Джерело](<https://juner.itch.io/droplets>)
4. **Demonschool** (`tactics/demonschool`) — Pause-menu: рестарт бою, налаштування; end-screen бою. [Джерело](<https://en.wikipedia.org/wiki/Demonschool>)
5. **Oxyd (+ Enigma)** · **Для першого прототипу** (`connect-rotate/oxyd`) — Pause-menu (Esc): продовжити, рестарт, до меню рівнів (Enigma). [Джерело](<https://en.wikipedia.org/wiki/Oxyd>)

## Ціна
Каталог — 🌳. Окремої оцінки, однозначно прив’язаної до цієї механіки, у вибірці не знайдено.

## Сусіди
`game-pause` — Клавіша (P, Esc) зупиняє гру: вороги, таймери й анімації стоять, ввід ігнорується, доки не продовжиш.

## Непевне
—
