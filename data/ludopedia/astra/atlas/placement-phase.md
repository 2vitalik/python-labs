---
id: placement-phase
written: template
kind: new
name_ua: "Окрема фаза розстановки фігур"
zone: game-logic/opponent
games: 6
coin: wood
coin_seen: {"wood": 2}
---
# Окрема фаза розстановки фігур

## Суть
Окрема фаза розстановки фігур. Один описаний варіант — «опція вільної розстановки годинників». Визнач, які дії може подати кожен учасник і в якій черзі їх застосовують до спільної позиції.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Чим обмежено місце викладання | опція вільної розстановки годинників · Окрема фаза розстановки фігур · Фаза розстановки на полі перед рухом | `chess-abstract/tamsk` · `board-digital/hey-thats-my-fish` · `chess-abstract/dvonn` |

Для чернетки можна взяти вісь «чим обмежено місце викладання».

## Приклади
1. **TAMSK** (`chess-abstract/tamsk`) — Опція вільної розстановки годинників. [Джерело](<https://www.gipf.com/tamsk/rules/rules.html>)
2. **Hey, That's My Fish! (Packeis am Pol)** (`board-digital/hey-thats-my-fish`) — Фаза розстановки (лише клітини з 1 рибою) окремо від фази ходів. [Джерело](<https://www.ultraboardgames.com/hey-thats-my-fish/game-rules.php>)
3. **DVONN** (`chess-abstract/dvonn`) — Фаза розстановки на полі перед рухом. [Джерело](<https://www.gipf.com/dvonn/rules/rules.html>)
4. **Battle Sheep** (`board-digital/battle-sheep`) — Фаза збору поля — drag плитки з поворотом з кроком 60° і перевіркою дотику; фаза розстановки — клік по крайовому гексу. [Джерело](<https://www.ultraboardgames.com/battle-sheep/game-rules.php>)
5. **TZAAR** · **Для першого прототипу** (`chess-abstract/tzaar`) — Випадкова розстановка 60 фішок і фіксована схема кільцями. [Джерело](<https://www.gipf.com/tzaar/rules/rules.html>)

## Ціна
Запропонована ціна — ☘️. У файлах ігор — ☘️ 2. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`deployment-phase` — Розстановка загону перед боєм.

## Непевне
—

## Чернетка картки
```yaml
- placement-phase: "☘️ Окрема фаза розстановки фігур ✍️ — Окрема фаза розстановки фігур."
```
