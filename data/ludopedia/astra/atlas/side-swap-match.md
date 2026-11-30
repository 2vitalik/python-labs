---
id: side-swap-match
written: template
kind: new
name_ua: "Матч з обміном сторін"
zone: entities/interact
games: 6
coin: wood
coin_seen: {"wood": 1}
---
# Матч з обміном сторін

## Суть
Матч з обміном сторін. Один описаний варіант — «серія з двох ігор зі зміною ролей». Задай дві сутності на малому полі й перевір, що після їхньої взаємодії змінилися саме передбачені властивості.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Скільки клітин очищає одна дія | серія з двох ігор зі зміною ролей · дві партії зі зміною ролей · Матч з обміном сторін | `chess-abstract/cathedral` · `chess-abstract/guerrilla-checkers` · `chess-abstract/hnefatafl` |

Для чернетки можна взяти вісь «скільки клітин очищає одна дія».

## Приклади
1. **Cathedral (Собор)** (`chess-abstract/cathedral`) — Серія з двох ігор зі зміною ролей і сумою очок (кандидат +feature:side-swap-match, як у hnefatafl); турнір — кожна пара грає дві гри. [Джерело](<https://en.wikipedia.org/wiki/Cathedral_(board_game)>)
2. **Guerrilla Checkers** (`chess-abstract/guerrilla-checkers`) — Варіант: дві партії зі зміною ролей. [Джерело](<https://jpneto.github.io/world_abstract_games/guerrilla.htm>)
3. **Hnefatafl (Тафл, «королівська дошка»)** (`chess-abstract/hnefatafl`) — Side-swap-match — дві партії зі зміною сторін або «торг» за сторону (хто пообіцяє виграти за менше ходів, бере короля). [Джерело](<https://en.wikipedia.org/wiki/Hnefatafl>)
4. **Entropy (Ентропія)** (`chess-abstract/entropy`) — Матч з обміном сторін. [Джерело](<https://en.wikipedia.org/wiki/Entropy_(board_game)>)
5. **Three Musketeers (Три мушкетери)** · **Для першого прототипу** (`chess-abstract/three-musketeers`) — Матч із двох партій зі зміною сторін. [Джерело](<https://en.wikipedia.org/wiki/Three_Musketeers_(game)>)

## Ціна
Запропонована ціна — ☘️. У файлах ігор — ☘️ 1. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`match-3-swap` — Обмін сусідів зі збігом.

## Непевне
—

## Чернетка картки
```yaml
- side-swap-match: "☘️ Матч з обміном сторін ✍️ — Матч з обміном сторін."
```
