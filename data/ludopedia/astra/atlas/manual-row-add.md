---
id: manual-row-add
written: template
kind: new
name_ua: "Гравець сам прискорює подачу"
zone: game-logic/waves
games: 6
coin: wood
coin_seen: {"wood": 2}
---
# Гравець сам прискорює подачу

## Суть
Гравець сам прискорює подачу. Один описаний варіант — «⏳ підтверджую (Magical Drop)». Для першої реалізації відтвори дію з останнього прикладу й перевір результат на одному ході.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Що запускає чергову хвилю або зміну темпу | ⏳ підтверджую (Magical Drop) · Гравець сам прискорює подачу · кнопка A | `falling-match/money-puzzle-exchanger` · `falling-match/magical-drop` · `falling-match/megapanel` |

Для чернетки можна взяти вісь «що запускає чергову хвилю або зміну темпу».

## Приклади
1. **Money Puzzle Exchanger** (`falling-match/money-puzzle-exchanger`) — Клон-гібрид Magical Drop і Fujitsu-гри Moujiya: поле монет-номіналів єни звисає зі стелі й опускається, персонаж унизу витягує нижні однакові монети стовпця і кидає їх в інший стовпець. [Джерело](<https://en.wikipedia.org/wiki/Money_Puzzle_Exchanger>)
2. **Magical Drop (Chain Reaction)** (`falling-match/magical-drop`) — Гравець сам прискорює подачу. [Джерело](<https://en.wikipedia.org/wiki/Magical_Drop_III>)
3. **Megapanel (メガパネル)** (`falling-match/megapanel`) — Кнопка A. [Джерело](<https://ja.wikipedia.org/wiki/メガパネル>)
4. **Panel de Pon (Tetris Attack, Puzzle League)** (`falling-match/panel-de-pon`) — Стек вгору на темп рівня»; КОЛИ новий ряд вийшов повністю → ТО він стає активним, spawn_at(new_row_preview, bottom). [Джерело](<https://en.wikipedia.org/wiki/Panel_de_Pon>)
5. **Poker Smash** · **Для першого прототипу** (`falling-match/poker-smash`) — Карта — бере участь у руці в ряду/стовпці; падає в порожнечу. [Джерело](<https://en.wikipedia.org/wiki/Poker_Smash>)

## Ціна
Запропонована ціна — ☘️. У файлах ігор — ☘️ 2. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`rising-stack` — Стек росте знизу.

## Непевне
—

## Чернетка картки
```yaml
- manual-row-add: "☘️ Гравець сам прискорює подачу ✍️ — Гравець сам прискорює подачу."
```
