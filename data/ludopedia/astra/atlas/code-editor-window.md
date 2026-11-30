---
id: code-editor-window
written: template
kind: catalog
name_ua: "Редактор програми"
zone: interface/menus
games: 45
coin: bronze
coin_seen: {"bronze": 5}
---
# Редактор програми

## Суть
Екран програми: палітра команд (вперед, поворот, повтор), список-програма, куди їх додаєш, вставляєш і прибираєш, кнопки «Пуск» і «Скинути» (Lightbot, Karel). Як сутність виконує програму — властивість поля «Пишу програму команд», виконання по кроку — «Покрокове виконання з підсвіткою команди».

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Що показано | число · текст | `hidden-deduction/bombe` · `program-robots/mindustry-logic` |
| Що бачить або робить гравець | Вікно редактора програми · тут — палітра й слоти · конструктор правил | `program-robots/karel` · `program-robots/lightbot` · `hidden-deduction/bombe` |

У каталозі слотів немає. Для обговорення можна взяти вісь «що показано».

## Приклади
1. **Karel the Robot (Reeborg's World)** (`program-robots/karel`) — Редактор коду як частина ігрового екрана або окреме вікно. [Джерело](<https://reeborg.ca/reeborg.html>)
2. **Lightbot (Light-Bot)** (`program-robots/lightbot`) — Drag & drop іконок з палітри у слоти main/P1/P2 (Flash: «Mouse to drag light-Bot controls into the slots»); клік по слоту — видалити команду; вибір активної програми — клік по її рамці. [Джерело](<https://en.wikipedia.org/wiki/Lightbot>)
3. **Bombe** (`hidden-deduction/bombe`) — Code-editor-window (конструктор правил): venn-diagram вхідних регіонів, лічильники клітин у секторах, дії, кнопка перевірки. [Джерело](<https://store.steampowered.com/app/2262930/>)
4. **Firing squad synchronization problem (задача про синхронізацію стрільців)** (`build-sim/firing-squad-synchronization`) — Code-editor-window (цифрова версія): таблиця переходів, лічильник станів, check-button «перевірити на всіх n». [Джерело](<https://en.wikipedia.org/wiki/Firing_squad_synchronization_problem>)
5. **Mindustry — logic (mlog)** · **Для першого прототипу** (`program-robots/mindustry-logic`) — Code-editor-window для текстового імпорту/експорту (через буфер обміну). [Джерело](<https://mindustrygame.github.io/wiki/logic/0-introduction/>)

## Ціна
Каталог — 🥉. У файлах ігор — 🥉 5. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`step-execution` — Програму можна виконувати по кроку, ставити на паузу й міняти швидкість.

## Непевне
—
