---
id: ring-board
written: template
kind: new
name_ua: "Кільцева дошка: кола × сектори"
zone: entities/move
games: 8
coin: tin
coin_seen: {"tin": 1}
---
# Кільцева дошка: кола × сектори

## Суть
Кільцева дошка: кола × сектори. Один описаний варіант — «слоти {rings: 4, sectors: 12}». Побудуй маленьке поле з краєм і перешкодою. Один виклик правила має повертати наступну позицію сутності для кожного з цих випадків.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Де сутність змінює напрямок або зупиняється | Дошка-маска 7×7 з діркою 3×3 і два кільця · Кільцевий трек · слоти {rings: 4, sectors: 12} | `chess-abstract/rollerball-chess` · `hidden-deduction/zicke-zacke-huehnerkacke` · `push-slide/paper-mario-the-origami-king` |

Для чернетки можна взяти вісь «де сутність змінює напрямок або зупиняється».

## Приклади
1. **Rollerball (шаховий варіант)** (`chess-abstract/rollerball-chess`) — Дошка-маска 7×7 з діркою 3×3 і два кільця. [Джерело](<https://en.wikipedia.org/wiki/Rollerball_(chess_variant)>)
2. **Zicke Zacke Hühnerkacke** (`hidden-deduction/zicke-zacke-huehnerkacke`) — Кільцевий трек з індексом (i + 1) % 24 і пошуком першого вільного яйця за чергою курок. [Джерело](<https://de.wikipedia.org/wiki/Zicke_Zacke_H%C3%BChnerkacke>)
3. **Paper Mario: The Origami King — бойова кільцева сітка** (`push-slide/paper-mario-the-origami-king`) — Слоти {rings: 4, sectors: 12}. [Джерело](<https://www.mariowiki.com/Paper_Mario:_The_Origami_King>)
4. **Culdcept** (`board-digital/culdcept`) — Поле — граф клітин-доріжки (field: graph): найчастіше кільце; клітини-землі зі стихією (вогонь, вода, земля, вітер, нейтральна) + спеціальні клітини: замок (старт і фініш кола), форти-чекпойнти (до 4: N/S/W/E), святилища, телепорт-кола. [Джерело](<https://ja.wikipedia.org/wiki/カルドセプト>)
5. **Шахи без країв — циліндричні (Cylinder) і кругові (Circular / Byzantine)** · **Для першого прототипу** (`chess-abstract/wraparound-chess`) — Кільцева дошка: кола × сектори. [Джерело](<https://en.wikipedia.org/wiki/Circular_chess>)

## Ціна
Запропонована ціна — 🌳. У файлах ігор — 🌳 1. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`sliding-tile-board` — Плитки зсуваються в дірку.

## Непевне
—

## Чернетка картки
```yaml
- ring-board: "🌳 Кільцева дошка: кола × сектори ✍️ — Кільцева дошка: кола × сектори."
```
