---
id: leaderboard
written: template
kind: catalog
name_ua: "Таблиця рекордів"
zone: interface/results
games: 256
coin: tin
coin_seen: {}
---
# Таблиця рекордів

## Суть
Вікно з таблицею кращих результатів — місце, імʼя, очки чи час: новий результат стає на своє місце, лишаються N кращих. Імʼя — «Введення імені для рекорду», таблиця між запусками — «Збереження рекордів і прогресу», один найкращий результат на ігровому екрані — «Рекорд», таблиця на сервері — картки лаби 5.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Які дані спроби доступні після завершення | таблиця рекордів з ініціалами · для Marathon/Sprint/Ultra · 120 глобальних таблиць (комбінації сітка × розмір × складність × режим, 3·5·4·2 = 120 | `maze-arcade/qbert` · `falling-match/tetris` · `hidden-deduction/globesweeper` |

У каталозі слотів немає. Для обговорення можна взяти вісь «які дані спроби доступні після завершення». Серед тегів є кандидати у слоти: «Період скидання таблиці» (2). [Повний перелік і частоти](../01-tail.md).

## Приклади
1. **Q*bert** (`maze-arcade/qbert`) — Leaderboard — таблиця рекордів з ініціалами. [Джерело](<https://en.wikipedia.org/wiki/Q*bert>)
2. **Tetris (Тетрис, Tetris Guideline)** (`falling-match/tetris`) — End-screen: Game Over / результат (очки, ряди, час, к-сть Tetris/T-spin, PPS у сучасних); leaderboard для Marathon/Sprint/Ultra. [Джерело](<https://tetris.wiki/Tetris_Guideline>)
3. **Globesweeper** (`hidden-deduction/globesweeper`) — Leaderboard: 120 глобальних таблиць (комбінації сітка × розмір × складність × режим, 3·5·4·2 = 120 — збіг виведено). [Джерело](<https://store.steampowered.com/app/982220/>)
4. **Pac-Man Capture the Flag (UC Berkeley CS188)** (`program-robots/pacman-capture-the-flag`) — Leaderboard: HTML-сторінка турніру (скрипт ssardina) — таблиця команд, перемоги/нічиї/поразки, посилання на реплеї й логи. [Джерело](<https://github.com/aig-upf/pacman-contest>)
5. **Centipede (Багатоніжка)** · **Для першого прототипу** (`maze-arcade/centipede`) — Leaderboard — таблиця рекордів з ініціалами (введення трьох літер після GAME OVER). [Джерело](<https://en.wikipedia.org/wiki/Centipede_(video_game)>)

## Ціна
Каталог — 🌳. Окремої оцінки, однозначно прив’язаної до цієї механіки, у вибірці не знайдено.

## Сусіди
`save-progress` — Рекорди, відкриті й пройдені рівні, зірки, налаштування лишаються після перезапуску (файл): викладач закриває гру, відкриває знову — усе на місці.

## Непевне
—
