---
id: rotate-2x2
written: template
kind: new
name_ua: "Обертання блоку 2×2"
zone: interface/input
games: 5
coin: tin
coin_seen: {"tin": 2}
---
# Обертання блоку 2×2

## Суть
Обертання блоку 2×2. Один описаний варіант — «Обертання блоку 2×2 плиток». Перетвори дію гравця на команду з потрібними параметрами. Перевір результат на конкретній позиції, зокрема біля краю поля.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Які клітини займає дія при обертанні | Обертання блоку 2×2 · Обертання блоку 2×2 плиток · Обертання блоку 2×2 і перевірка ліній після нього | `falling-match/bejeweled` · `push-slide/slider` · `falling-match/gyromancer` |

Для чернетки можна взяти вісь «які клітини займає дія при обертанні».

## Приклади
1. **Bejeweled (1–3, Twist)** (`falling-match/bejeweled`) — Locked Gem (Twist) — блокує обертання свого блоку, знімається збігом. [Джерело](<https://en.wikipedia.org/wiki/Bejeweled_3>)
2. **Slider** (`push-slide/slider`) — Обертання блоку 2×2 плиток. [Джерело](<https://randomerz.itch.io/slider>)
3. **Gyromancer** (`falling-match/gyromancer`) — Обертання блоку 2×2 і перевірка ліній після нього. [Джерело](<https://en.wikipedia.org/wiki/Gyromancer>)
4. **Sliding-tile permutation puzzles (пʼятнашки й родичі)** (`push-slide/sliding-tile-permutation`) — Блок обертання Twiddle — вікно n×n; клік ЛКМ — проти год. стрілки, ПКМ — за. [Джерело](<https://en.wikipedia.org/wiki/15_puzzle>)
5. **Takoron (Octomania)** · **Для першого прототипу** (`falling-match/takoron`) — Bejeweled-родина. [Джерело](<https://ja.wikipedia.org/wiki/たころん>)

## Ціна
Запропонована ціна — 🌳. У файлах ігор — 🌳 2. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`keyboard-controls` — Рух, дії, перепризначення клавіш.

## Непевне
—

## Чернетка картки
```yaml
- rotate-2x2: "🌳 Обертання блоку 2×2 ✍️ — Bejeweled-родина."
```
