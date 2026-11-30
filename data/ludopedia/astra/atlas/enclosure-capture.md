---
id: enclosure-capture
written: template
kind: new
name_ua: "Замкнена сутність без виходу гине/перетворюється"
zone: entities/interact
games: 5
coin: bronze
coin_seen: {"bronze": 1}
---
# Замкнена сутність без виходу гине/перетворюється

## Суть
Замкнена сутність без виходу гине/перетворюється. Один описаний варіант — «замкнений ворог перетворюється». Задай дві сутності на малому полі й перевір, що після їхньої взаємодії змінилися саме передбачені властивості.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Яка конфігурація замикає територію | замкнений ворог перетворюється · облога · Замкнена сутність без виходу гине/перетворюється | `push-slide/rodents-revenge` · `chess-abstract/rithmomachia` · `falling-match/triple-town` |

Для чернетки можна взяти вісь «яка конфігурація замикає територію».

## Приклади
1. **Rodent's Revenge** (`push-slide/rodents-revenge`) — Замкнений кіт — не може зробити жодного кроку; разом з іншими перетворюється на сир. [Джерело](<https://en.wikipedia.org/wiki/Rodent%27s_Revenge>)
2. **Rithmomachia (Ритмомахія)** (`chess-abstract/rithmomachia`) — Облога. [Джерело](<https://en.wikipedia.org/wiki/Rithmomachia>)
3. **Triple Town** (`falling-match/triple-town`) — Замкнена сутність без виходу гине/перетворюється. [Джерело](<https://en.wikipedia.org/wiki/Triple_Town>)
4. **Libble Rabble** (`maze-arcade/libble-rabble`) — Замкнений ворог гине. [Джерело](<https://en.wikipedia.org/wiki/Libble_Rabble>)
5. **Cathedral (Собор)** · **Для першого прототипу** (`chess-abstract/cathedral`) — Тут зі слотом {limit: 1}. [Джерело](<https://en.wikipedia.org/wiki/Cathedral_(board_game)>)

## Ціна
Запропонована ціна — 🥉. У файлах ігор — 🥉 1. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`side-swap-match` — Матч з обміном сторін.

## Непевне
—

## Чернетка картки
```yaml
- enclosure-capture: "🥉 Замкнена сутність без виходу гине/перетворюється ✍️ — Тут зі слотом {limit: 1}."
```
