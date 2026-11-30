---
id: respawn
written: template
kind: catalog
name_ua: "Респавн"
zone: entities/death
games: 78
coin: tin
coin_seen: {}
---
# Респавн

## Суть
Після смерті сутність знову зʼявляється у своїй точці — гравець на старті, привид у будиночку, вартовий угорі екрана, можна із затримкою, — а рівень не починається заново: зібране й зруйноване лишається (зʼїдені точки в Pac-Man не повертаються). Рівень, що після смерті просто завантажується наново, — ще не ця картка; продовжити з середини рівня — «Checkpoint».

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Об’єкт і його поведінка | очі → дім · усіх ворогів — фарм Death Howls · збитий пожежник у швидкій | `maze-arcade/pac-man` · `tactics/death-howl` · `board-digital/flash-point-fire-rescue` |

У картці вже є `delay` (Затримка).

## Приклади
1. **Pac-Man (Пекмен) і Ms. Pac-Man** (`maze-arcade/pac-man`) — Очі → дім. [Джерело](<https://pacman.holenet.info/>)
2. **Death Howl** (`tactics/death-howl`) — Гаї: checkpoint + autosave-подібний сейв, повне лікування, телепорт між відкритими гаями, respawn усіх ворогів — фарм Death Howls. [Джерело](<https://www.screenhype.co.uk/how-to-play-death-howl-a-beginners-guide/>)
3. **Flash Point: Fire Rescue** (`board-digital/flash-point-fire-rescue`) — Швидка (Ambulance) — Drive 2 AP «по радіо»; сюди треба донести жертву; сюди потрапляє збитий пожежник. [Джерело](<https://store.steampowered.com/app/654220/Flash_Point_Fire_Rescue/>)
4. **Das magische Labyrinth (Чарівний лабіринт)** (`hidden-deduction/das-magische-labyrinth`) — Гравець кидає кубик і веде мага клітинами до символу-цілі; якщо під полем стіна — кулька відривається й падає, хід згорає, маг повертається на стартовий кут. [Джерело](<https://de.wikipedia.org/wiki/Das_magische_Labyrinth>)
5. **Лабіринт (паперова гра з ведучим; цифрова Labirinth)** · **Для першого прототипу** (`hidden-deduction/labyrinth-paper-and-pencil`) — Лікарня (цифрова) — старт усіх гравців і місце повернення. [Джерело](<https://en.wikipedia.org/wiki/Labyrinth_(paper-and-pencil_game)>)

## Ціна
Каталог — 🌳. Окремої оцінки, однозначно прив’язаної до цієї механіки, у вибірці не знайдено.

## Сусіди
`checkpoint` — Дійшов до прапорця — він стає активним, і після смерті гравець зʼявляється на ньому, а не на старті рівня.

## Непевне
—
