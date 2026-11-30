---
id: shared-neutral-piece
written: template
kind: new
name_ua: "Нейтральна фігура, доступна обом сторонам"
zone: entities/legality
games: 7
coin: wood
coin_seen: {"wood": 1}
---
# Нейтральна фігура, доступна обом сторонам

## Суть
Нейтральна фігура, доступна обом сторонам. Один описаний варіант — «нейтральний стос у центрі». Відокрем перевірку дозволеного ходу від зміни поля. Для забороненого ходу позиція перед спробою та після неї має збігатися.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Хто має право діяти цією фігурою | нейтральний стос у центрі · Спільна нейтральна фігура · Фігура без сторони, яку рухають обидва (пішка Trike, нейтрон) | `chess-abstract/tumbleweed` · `chess-abstract/neutron` · `chess-abstract/trike` |

Для чернетки можна взяти вісь «хто має право діяти цією фігурою».

## Приклади
1. **Tumbleweed** (`chess-abstract/tumbleweed`) — У центрі — нейтральний стос висоти 2; він не належить нікому, але блокує огляд. [Джерело](<https://www.boardspace.net/english/about_tumbleweed.html>)
2. **Neutron (Нейтрон)** (`chess-abstract/neutron`) — Спільна нейтральна фігура. [Джерело](<https://en.wikipedia.org/wiki/Neutron_(game)>)
3. **Trike** (`chess-abstract/trike`) — Фігура без сторони, яку рухають обидва (пішка Trike, нейтрон). [Джерело](<https://www.boardspace.net/english/about_trike.html>)
4. **Paper soccer (Футбол на папері)** (`chess-abstract/paper-soccer`) — Спільний мʼяч. [Джерело](<https://en.wikipedia.org/wiki/Paper_soccer>)
5. **Gyges** · **Для першого прототипу** (`chess-abstract/gyges`) — Є в сімʼї. [Джерело](<https://www.boardspace.net/english/about_gyges.html>)

## Ціна
Запропонована ціна — ☘️. У файлах ігор — ☘️ 1. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`piece-rotate-flip` — Ввід повертає, а за потреби й віддзеркалює фігуру чи плитку: разом з нею повертаються її клітини чи виходи.

## Непевне
—

## Чернетка картки
```yaml
- shared-neutral-piece: "☘️ Нейтральна фігура, доступна обом сторонам ✍️ — Є в сімʼї."
```
