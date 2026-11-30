---
id: main-menu
written: template
kind: catalog
name_ua: "Головне меню"
zone: interface/menus
games: 234
coin: tin
coin_seen: {}
---
# Головне меню

## Суть
Перший екран гри з пунктами, щонайменше двома, і кожен веде туди, куди написано: грати, інші вікна (рівні, налаштування, рекорди), вихід. Після партії гра вертається в це меню, а не закривається. У консолі досить вибору номером; стрілки чи мишка — «Меню клавішами», «Меню мишкою».

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Які дані показано і що можна зробити з цього екрана | Play, (у сучасній версії) вибір розділу · Грати проти AI / проти людини / онлайн · титул (назва + графіка, що погойдується), кнопки «New game» і «Continue» (неактивна, якщо… | `program-robots/lightbot` · `chess-abstract/checkers` · `thinky/stamp-collecting-on-planet-q` |

У каталозі слотів немає. Для обговорення можна взяти вісь «які дані показано і що можна зробити з цього екрана».

## Приклади
1. **Lightbot (Light-Bot)** (`program-robots/lightbot`) — Splash-screen → main-menu: Play, (у сучасній версії) вибір розділу. [Джерело](<https://en.wikipedia.org/wiki/Lightbot>)
2. **Draughts / Checkers (Шашки)** (`chess-abstract/checkers`) — Main-menu: Грати проти AI / проти людини / онлайн → variant-select (English, Russian, International, …) → settings-window (рівень AI, колір, годинник). [Джерело](<https://en.wikipedia.org/wiki/Draughts>)
3. **Stamp Collecting on Planet Q** (`thinky/stamp-collecting-on-planet-q`) — Main-menu: титул (назва + графіка, що погойдується), кнопки «New game» і «Continue» (неактивна, якщо збережено 1-й рівень). [Джерело](<https://cassowary.itch.io/stamp-collecting-on-planet-q>)
4. **Dupery: A Game of Solo Deduction** (`hidden-deduction/dupery`) — Main-menu: новий забіг, режими (Daily Challenges, Endless — за прес-кітом), статистика, налаштування. [Джерело](<https://store.steampowered.com/app/3845070/Dupery_A_Game_of_Solo_Deduction/>)
5. **WordTactics** · **Для першого прототипу** (`word-number/wordtactics`) — Main-menu: вибір режиму (Short / Medium / Long / Infinite / Survival). [Джерело](<https://store.steampowered.com/app/1463350/WordTactics/>)

## Ціна
Каталог — 🌳. Окремої оцінки, однозначно прив’язаної до цієї механіки, у вибірці не знайдено.

## Сусіди
`pause-menu` — Поверх гри — меню щонайменше з двох пунктів, серед них «Продовжити» (а ще «Почати рівень заново», «Головне меню»).

## Непевне
—
