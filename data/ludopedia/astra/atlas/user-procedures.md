---
id: user-procedures
written: template
kind: catalog
name_ua: "Власні процедури/функції"
zone: game-logic/program
games: 24
coin: silver
coin_seen: {"silver": 2}
---
# Власні процедури/функції

## Суть
Гравець оголошує власну процедуру з команд і викликає її з головної програми (P1/P2 у Lightbot, F1–F5 у RoboZZle). Мінімум — справжній виклик: процедура викликає іншу й саму себе (рекурсія), а нескінченну рекурсію гра зупиняє лімітом кроків; підстановка команд замість імені — ще не ця картка.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Як записана програма і що можна повторно викликати | Власні процедури/функції в мові робота · Процедури P1/P2 · власні функції Lua | `program-robots/karel` · `program-robots/lightbot` · `program-robots/replicube` |

У каталозі слотів немає. Для обговорення можна взяти вісь «як записана програма і що можна повторно викликати».

## Приклади
1. **Karel the Robot (Reeborg's World)** (`program-robots/karel`) — Власні процедури/функції в мові робота. [Джерело](<https://reeborg.ca/reeborg.html>)
2. **Lightbot (Light-Bot)** (`program-robots/lightbot`) — Процедури P1/P2. [Джерело](<https://en.wikipedia.org/wiki/Lightbot>)
3. **Replicube** (`program-robots/replicube`) — Текстовий редактор коду (Lua): пишеш тіло функції, запускаєш, дивишся результат поруч з еталоном. [Джерело](<https://store.steampowered.com/app/3401490/Replicube/>)
4. **ComPressure** (`program-robots/compressure`) — Tool-palette (build-меню): інжектор, клапан і всі пройдені дизайни з їхніми очками на іконці. [Джерело](<https://store.steampowered.com/app/1528120/ComPressure/>)
5. **RoboZZle** · **Для першого прототипу** (`program-robots/robozzle`) — Виклик посеред функції будує стек і дає «зворотний хід» (повернення відкладених команд). [Джерело](<https://github.com/lostmsu/RoboZZle-Droid>)

## Ціна
Каталог — 🥈. У файлах ігор — 🥈 2. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`step-execution` — Програму можна виконувати по кроку, ставити на паузу й міняти швидкість.

## Непевне
—
