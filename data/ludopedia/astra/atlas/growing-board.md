---
id: growing-board
written: template
kind: new
name_ua: "Поле росте модулями"
zone: levels/generation
games: 5
coin: bronze
coin_seen: {"bronze": 1}
---
# Поле росте модулями

## Суть
Поле росте модулями. Відокрем побудову початкового поля від подальших ходів. Кожен створений приклад має пройти ту саму перевірку допустимості.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Що обирає генератор і які межі має цей вибір | У режимі Action нові ряди й стовпці печива підходять згори та справа і приєднуються до наявного… · трюм 5×5 → 8×8 · Поле росте модулями | `falling-match/yoshis-cookie` · `hidden-deduction/cargo-quest` · `board-digital/barenpark` |

Для чернетки можна взяти вісь «що обирає генератор і які межі має цей вибір».

## Приклади
1. **Yoshi's Cookie** (`falling-match/yoshis-cookie`) — У режимі Action нові ряди й стовпці печива підходять згори та справа і приєднуються до наявного блока. [Джерело](<https://www.mariowiki.com/Yoshi%27s_Cookie>)
2. **Cargo Quest** (`hidden-deduction/cargo-quest`) — Трюм 5×5 → 8×8. [Джерело](<https://kyuroguneiro.itch.io/cargo-quest>)
3. **Bärenpark** (`board-digital/barenpark`) — Поле росте модулями. [Джерело](<https://en.wikipedia.org/wiki/B%C3%A4renpark>)
4. **Watchword** (`word-number/watchword`) — Особлива механіка — Watchword забігу: якщо скласти це слово на дошці, дошка росте для наступних випробувань. [Джерело](<https://store.steampowered.com/app/2906730/Watchword/>)
5. **Dicevaders** · **Для першого прототипу** (`board-digital/dicevaders`) — Рідкість магазину зростає, решта ходів бою втрачена. [Джерело](<https://store.steampowered.com/app/3917700/Dicevaders/>)

## Ціна
Запропонована ціна — 🥉. У файлах ігор — 🥉 1. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`modular-board` — Мапа з випадкових секторів.

## Непевне
—

## Чернетка картки
```yaml
- growing-board: "🥉 Поле росте модулями ✍️ — Поле росте модулями."
```
