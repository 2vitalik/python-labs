---
id: field-size-picker
written: template
kind: catalog
name_ua: "Розмір поля"
zone: interface/settings
games: 112
coin: tin
coin_seen: {}
---
# Розмір поля

## Суть
Гравець сам задає ширину й висоту поля (де треба — кількість мін) перед грою, і поле справді будується під обране. Готові набори «легко / важко», що міняють і розмір, — «Рівні складності», розмір ключем запуску — прийом «Аргументи запуску гри».

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Що можна змінити в налаштуваннях | Діалог W/H/кількість мін; +window:record-name-dialog — ввести імʼя після рекорду · Breakthrough на 5×5, 6×6, 7×7 (малі розвʼязані: 6×6 — перемога першого · рівень = розмір посольства | `hidden-deduction/minesweeper` · `chess-abstract/breakthrough-loa` · `maze-arcade/spy-vs-spy` |

У каталозі слотів немає. Для обговорення можна взяти вісь «що можна змінити в налаштуваннях».

## Приклади
1. **Minesweeper (Сапер)** (`hidden-deduction/minesweeper`) — Діалог W/H/кількість мін; +window:record-name-dialog — ввести імʼя після рекорду. [Джерело](<https://en.wikipedia.org/wiki/Minesweeper_(video_game)>)
2. **Breakthrough і Lines of Action (Прорив і Лінії дії)** (`chess-abstract/breakthrough-loa`) — Custom-difficulty / field-size-picker — Breakthrough на 5×5, 6×6, 7×7 (малі розвʼязані: 6×6 — перемога першого; 6×5, 5×5, 3×7 — другого). [Джерело](<https://en.wikipedia.org/wiki/Breakthrough_(board_game)>)
3. **Spy vs. Spy** (`maze-arcade/spy-vs-spy`) — Match-setup (екран опцій): кількість гравців (1 проти компʼютера / 2), рівень (розмір посольства). [Джерело](<https://www.c64-wiki.com/wiki/Spy_vs._Spy>)
4. **Beneath Apple Manor** (`roguelike/beneath-apple-manor`) — Налаштування генерації: кімнат на поверх (field-size-picker) і складність 1–10 (difficulty-levels). [Джерело](<https://en.wikipedia.org/wiki/Beneath_Apple_Manor>)
5. **Kōnane (Конане)** · **Для першого прототипу** (`chess-abstract/konane`) — Custom-difficulty / field-size-picker — розмір дошки як основний параметр. [Джерело](<https://en.wikipedia.org/wiki/Konane>)

## Ціна
Каталог — 🌳. Окремої оцінки, однозначно прив’язаної до цієї механіки, у вибірці не знайдено.

## Сусіди
`settings-elements` — Сімʼя елементів налаштувань: гучність, музика, розмір поля, мова, аватар, клавіші.

## Непевне
—
