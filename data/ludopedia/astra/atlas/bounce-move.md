---
id: bounce-move
written: template
kind: new
name_ua: "Відбиття рухомого об’єкта від перешкоди"
zone: entities/legality
games: 5
coin: tin
coin_seen: {}
---
# Відбиття рухомого об’єкта від перешкоди

## Суть
Відбиття рухомого об’єкта від перешкоди. Один описаний варіант — «є пропозиція з Chip's Challenge». Відокрем перевірку дозволеного ходу від зміни поля. Для забороненого ходу позиція перед спробою та після неї має збігатися.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Що дозволяє рух через клітину або над нею | Ковзна фігура з рівно одним відскоком (відбиття вектора на куті чи краї дірки) · є пропозиція з Chip's Challenge · Від верху стіни високого відскоку нема | `chess-abstract/rollerball-chess` · `maze-arcade/jezzball` · `grid-platformer/bumpy` |

Для чернетки можна взяти вісь «що дозволяє рух через клітину або над нею».

## Приклади
1. **Rollerball (шаховий варіант)** (`chess-abstract/rollerball-chess`) — Ковзна фігура з рівно одним відскоком (відбиття вектора на куті чи краї дірки). [Джерело](<https://en.wikipedia.org/wiki/Rollerball_(chess_variant)>)
2. **JezzBall** (`maze-arcade/jezzball`) — Є пропозиція з Chip's Challenge. [Джерело](<https://en.wikipedia.org/wiki/JezzBall>)
3. **Bumpy** (`grid-platformer/bumpy`) — Від верху стіни високого відскоку нема. [Джерело](<https://en.wikipedia.org/wiki/Bumpy%27s_Arcade_Fantasy>)
4. **Xonix (Ксонікс) / Qix / Volfied** (`maze-arcade/xonix`) — Мʼячі по діагоналі з відбиттям від межі двох типів клітин — відбиття окремо по x і y. [Джерело](<https://uk.wikipedia.org/wiki/Xonix>)
5. **Chip's Challenge** · **Для першого прототипу** (`maze-arcade/chips-challenge`) — Тонка стіна (panel) — блокує рух лише через ребро клітини. [Джерело](<https://store.steampowered.com/app/346850/Chips_Challenge_1/>)

## Ціна
Запропонована ціна — 🌳. Окремої оцінки, однозначно прив’язаної до цієї механіки, у вибірці не знайдено.

## Сусіди
`pull-object` — Гравець, відходячи від обʼєкта, тягне його за собою на клітину, яку щойно звільнив (PULL у Baba Is You, Pushmo).

## Непевне
—

## Чернетка картки
```yaml
- bounce-move: "🌳 Відбиття рухомого об’єкта від перешкоди ✍️ — Відбиття рухомого об’єкта від перешкоди."
```
