---
id: team-vs-one
written: template
kind: new
name_ua: "Команда проти одного, асиметрія інформації"
zone: entities/interact
games: 5
coin: tin
coin_seen: {"tin": 1}
---
# Команда проти одного, асиметрія інформації

## Суть
Команда проти одного, асиметрія інформації. Задай дві сутності на малому полі й перевір, що після їхньої взаємодії змінилися саме передбачені властивості.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Що визначає доступну дію кожного учасника | Команда проти одного, асиметрія інформації · Детективи — команда: радяться, розходяться по музею, «стягують сітку» · Один гравець — Дракула, решта (до 4) — мисливці | `hidden-deduction/scotland-yard` · `hidden-deduction/clue-the-great-museum-caper` · `hidden-deduction/fury-of-dracula` |

Для чернетки можна взяти вісь «що визначає доступну дію кожного учасника».

## Приклади
1. **Scotland Yard (Скотланд-Ярд)** (`hidden-deduction/scotland-yard`) — AI за детективів: оточити множину можливих позицій (вибір ходів команди) — ; дослідницька межа. [Джерело](<https://en.wikipedia.org/wiki/Scotland_Yard_(board_game)>)
2. **Clue: The Great Museum Caper** (`hidden-deduction/clue-the-great-museum-caper`) — Детективи — команда: радяться, розходяться по музею, «стягують сітку». [Джерело](<https://en.wikipedia.org/wiki/Clue:_The_Great_Museum_Caper>)
3. **The Fury of Dracula** (`hidden-deduction/fury-of-dracula`) — Один гравець — Дракула, решта (до 4) — мисливці. [Джерело](<https://en.wikipedia.org/wiki/The_Fury_of_Dracula>)
4. **Nuns on the Run** (`hidden-deduction/nuns-on-the-run`) — Один гравець веде двох наглядачок (абатису й пріоресу), що ходять маршрутами з карт, бачать дугою попереду й чують шум. [Джерело](<https://mind-maze.uk/nuns-on-the-run/rules/notr-rules.pdf>)
5. **Specter Ops** · **Для першого прототипу** (`hidden-deduction/specter-ops`) — Один гравець — агент A.R.K., який записує свій маршрут на секретному листі; решта — мисливці корпорації Raxxon. [Джерело](<https://gamingtrend.com/reviews/one-mans-espionage-agent-anothers-freedom-fighter-specter-ops-review>)

## Ціна
Запропонована ціна — 🌳. У файлах ігор — 🌳 1. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`teleport-one-way` — Портал переносить лише в один бік — із входу на вихід на тому самому полі, а з виходу назад не веде (змії й драбини в однойменній настільній грі, люк, що скидає в інший кінець лабіринту).

## Непевне
—

## Чернетка картки
```yaml
- team-vs-one: "🌳 Команда проти одного, асиметрія інформації ✍️ — Команда проти одного, асиметрія інформації."
```
