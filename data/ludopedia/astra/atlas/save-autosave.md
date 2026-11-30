---
id: save-autosave
written: template
kind: catalog
name_ua: "Автосейв"
zone: game-logic/save
games: 92
coin: tin
coin_seen: {}
---
# Автосейв

## Суть
Поверх «Збереження в один слот»: гра зберігається сама, без кнопки, — при виході, після рівня чи кожні N ходів — і на старті пропонує продовжити; закрив вікно хрестиком — нічого не втратив.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Який стан зберігають і коли його завантажують | стан у localStorage · продовжити · сейв при вході на поверх, призупинення в підземеллі | `falling-match/2048` · `pencil-logic/sudoku` · `roguelike/mystery-dungeon` |

У каталозі слотів немає. Для обговорення можна взяти вісь «який стан зберігають і коли його завантажують».

## Приклади
1. **2048 (+ Threes як предок)** (`falling-match/2048`) — Autosave — стан поля в localStorage, вкладку можна закрити (оригінал серіалізує поле, score, won, keepPlaying). [Джерело](<https://play2048.co>)
2. **Sudoku (Судоку, Number Place)** (`pencil-logic/sudoku`) — Продовжити. [Джерело](<https://sudoku.com/>)
3. **Mystery Dungeon (Shiren the Wanderer, Pokémon Mystery Dungeon)** (`roguelike/mystery-dungeon`) — Save-autosave (сейв при вході на поверх, призупинення в підземеллі). [Джерело](<https://en.wikipedia.org/wiki/Mystery_Dungeon>)
4. **Enigmash** (`thinky/enigmash`) — Undo ∞, restart-level до чекпойнта, save-autosave (прогрес у браузері; за коментарем гравця, автосейв може «зламати» гру після невдалого чекпойнта). [Джерело](<https://www.bontegames.com/2019/11/enigmash-browser.html>)
5. **Droplets** · **Для першого прототипу** (`thinky/droplets`) — Autosave пройдених рівнів (cartdata PICO-8), delete save. [Джерело](<https://juner.itch.io/droplets>)

## Ціна
Каталог — 🌳. Окремої оцінки, однозначно прив’язаної до цієї механіки, у вибірці не знайдено.

## Сусіди
`save-game` — Вийшов посеред рівня — потім продовжуєш з того самого місця.

## Непевне
—
