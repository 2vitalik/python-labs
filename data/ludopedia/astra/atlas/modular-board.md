---
id: modular-board
written: template
kind: new
name_ua: "Мапа з випадкових секторів"
zone: levels/generation
games: 12
coin: tin
coin_seen: {"tin": 1}
---
# Мапа з випадкових секторів

## Суть
Мапа з випадкових секторів. Відокрем побудову початкового поля від подальших ходів. Кожен створений приклад має пройти ту саму перевірку допустимості.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Що обирає генератор і які межі має цей вибір | Мапа з випадкових секторів · геоморфні мапи · Модульне поле (32 розкладки) як custom-rules; опційні просунуті сили амулетів | `board-digital/kingdom-builder` · `tactics/squad-leader` · `hidden-deduction/tobago` |

Для чернетки можна взяти вісь «що обирає генератор і які межі має цей вибір».

## Приклади
1. **Kingdom Builder** (`board-digital/kingdom-builder`) — Мапа = 4 з 8 двобічних секторів по 100 гексів, складені прямокутником 2×2 у випадковому порядку → модульна підготовка. [Джерело](<https://en.wikipedia.org/wiki/Kingdom_Builder>)
2. **Squad Leader** (`tactics/squad-leader`) — Геоморфні мапи. [Джерело](<https://en.wikipedia.org/wiki/Squad_Leader>)
3. **Tobago** (`hidden-deduction/tobago`) — Модульне поле (32 розкладки) як custom-rules; опційні просунуті сили амулетів. [Джерело](<https://how-to-play.s3.us-east-2.amazonaws.com/42215/rules/42215_rules.pdf>)
4. **Spirit Island** (`tower-lanes/spirit-island`) — Острів з модульних дошок, по одній на гравця; на кожній 8 пронумерованих земель — по 2 Mountain, Jungle, Sands, Wetland. [Джерело](<https://en.wikipedia.org/wiki/Spirit_Island_(board_game)>)
5. **Zombicide** · **Для першого прототипу** (`tactics/zombicide`) — Поле — модульне: великі квадратні тайли складаються за мапою місії; на них намальовані вулиці, будинки, двері, цілі. [Джерело](<https://en.wikipedia.org/wiki/Zombicide>)

## Ціна
Запропонована ціна — 🌳. У файлах ігор — 🌳 1. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`random-soup` — Випадковий початковий стан клітинного автомата.

## Непевне
—

## Чернетка картки
```yaml
- modular-board: "🌳 Мапа з випадкових секторів ✍️ — Мапа з випадкових секторів."
```
