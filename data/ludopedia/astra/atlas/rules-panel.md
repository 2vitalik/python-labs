---
id: rules-panel
written: template
kind: new
name_ua: "Панель правил поруч з полем"
zone: interface/hud
games: 6
coin: wood
coin_seen: {"wood": 1}
---
# Панель правил поруч з полем

## Суть
Панель правил поруч з полем. Виведи значення з поточного стану гри. Після ходу оновлюй його з того самого джерела, з якого правила читають позицію.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Які дії або факти лишаються видимими | Панель правил поруч з полем · Значок активного класу · Номери вузлів у тексті підказок | `pencil-logic/sudokuvania` · `pencil-logic/sudoku-mansion` · `pencil-logic/sudoku-topology` |

Для чернетки можна взяти вісь «які дії або факти лишаються видимими».

## Приклади
1. **Sudokuvania: Digits of Despair** (`pencil-logic/sudokuvania`) — Правила як здібності: панель Learned Rules і «мертві» підказки до вивчення (стан відкритих правил + рендер/перевірка лише активних). [Джерело](<https://logic-masters.de/Raetselportal/Raetsel/zeigen.php?id=000MQQ>)
2. **Sudoku Mansion** (`pencil-logic/sudoku-mansion`) — Значок активного класу; +ui:guiding-marker — стрілка до наступного вартісного місця; +ui:rules-panel — повтор. [Джерело](<https://steamdb.info/patchnotes/26494405/>)
3. **Sudoku Topology** (`pencil-logic/sudoku-topology`) — Номери вузлів у тексті підказок. [Джерело](<https://store.steampowered.com/app/3051910/Sudoku_Topology/>)
4. **Super Sudokoid: Dark Inversion** (`pencil-logic/super-sudokoid`) — Незалежні сектори + правила, що перетинають сектори, (кожне правило знає свої клітинки). [Джерело](<https://logic-masters.de/Raetselportal/Raetsel/zeigen.php?id=000SQ0>)
5. **Stencil Revamped** · **Для першого прототипу** (`pencil-logic/stencil-revamped`) — Смужка правила справджується для кожної зафарбованої клітини набору. [Джерело](<https://hutt3.itch.io/stencil-revamped>)

## Ціна
Запропонована ціна — ☘️. У файлах ігор — ☘️ 1. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`status-panel` — Смуга чи бічна панель на ігровому екрані показує разом щонайменше два показники — життя, очки, час, рівень, запас бомб — і оновлюється, щойно вони змінились.

## Непевне
—

## Чернетка картки
```yaml
- rules-panel: "☘️ Панель правил поруч з полем ✍️ — Панель правил поруч з полем."
```
