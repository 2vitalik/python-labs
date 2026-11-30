---
id: sensor-predicates
written: template
kind: catalog
name_ua: "Сенсори-умови"
zone: game-logic/program
games: 32
coin: bronze
coin_seen: {"tin": 2}
---
# Сенсори-умови

## Суть
У програмі гравця є умови-сенсори — «попереду стіна», «на клітині фішка», колір під ногами — і розгалуження за ними: та сама програма проходить різні поля (Karel, RoboZZle).

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Як записана програма і що можна повторно викликати | Сенсори робота · умови if/while · Scan & Fire: умовна команда «стріляй у першого, хто зайде в сектор ближче за N» | `program-robots/karel` · `board-digital/code-master` · `tactics/robosport` |

У каталозі слотів немає. Для обговорення можна взяти вісь «як записана програма і що можна повторно викликати».

## Приклади
1. **Karel the Robot (Reeborg's World)** (`program-robots/karel`) — Сенсори робота. [Джерело](<https://reeborg.ca/reeborg.html>)
2. **Code Master (ThinkFun)** (`board-digital/code-master`) — Умови if/while. [Джерело](<https://www.norweld.org/sites/default/files/2024-08/codemaster-instructions.pdf>)
3. **RoboSport** (`tactics/robosport`) — Scan & Fire: умовна команда «стріляй у першого, хто зайде в сектор ближче за N» (перша «реакція» в програмі). [Джерело](<https://en.wikipedia.org/wiki/RoboSport>)
4. **Blockly Games Maze і Code.org Classic Maze** (`program-robots/block-maze-games`) — Гравець складає програму з блоків Blockly — «вперед», «ліворуч/праворуч», «повторювати, доки не фініш», «якщо шлях попереду/ліворуч/праворуч», «якщо-інакше» — і запускає її. [Джерело](<https://blockly.games/maze>)
5. **ChipWits** · **Для першого прототипу** (`program-robots/chipwits`) — ЧіпВіт — виконує програму; 4 сенсори, руки, плазмовий промінь. [Джерело](<https://github.com/chipwits/chipwits-forth>)

## Ціна
Каталог — 🥉. У файлах ігор — 🌳 2. У знайдених окремих оцінках цієї монетки немає.

## Сусіди
`user-procedures` — Гравець оголошує власну процедуру з команд і викликає її з головної програми (P1/P2 у Lightbot, F1–F5 у RoboZZle).

## Непевне
—
