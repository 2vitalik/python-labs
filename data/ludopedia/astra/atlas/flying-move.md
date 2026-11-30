---
id: flying-move
written: template
kind: new
name_ua: "Політ через фігури в межах дальності"
zone: entities/legality
games: 6
coin: wood
coin_seen: {"wood": 1}
---
# Політ через фігури в межах дальності

## Суть
Політ через фігури в межах дальності. Відокрем перевірку дозволеного ходу від зміни поля. Для забороненого ходу позиція перед спробою та після неї має збігатися.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Що дозволяє рух через клітину або над нею | Політ через фігури в межах дальності · BFS-розвʼязувач для кількох фігур і ліміту ходів · Стіни — на межах зон: Passage Blocked | `tactics/chaos-battle-of-wizards` · `push-slide/humbug` · `tactics/mage-wars` |

Для чернетки можна взяти вісь «що дозволяє рух через клітину або над нею».

## Приклади
1. **Chaos: The Battle of Wizards (+ Chaos Reborn)** (`tactics/chaos-battle-of-wizards`) — Літаюча істота (Eagle, Bat, Harpy, Gryphon, Dragon…) — перелітає через фігури в межах дальності. [Джерело](<https://en.wikipedia.org/wiki/Chaos:_The_Battle_of_Wizards>)
2. **Humbug** (`push-slide/humbug`) — BFS-розвʼязувач для кількох фігур і ліміту ходів. [Джерело](<https://www.pocketgamer.com/humbug/review/>)
3. **Mage Wars** (`tactics/mage-wars`) — Стіни — на межах зон: Passage Blocked (непрохідна без Climbing/Flying), Passage Attacks (прохід із атакою), Blocks LoS. [Джерело](<https://rulespal.com/mage-wars-arena/rulebook>)
4. **Heroes of Might and Magic III (Герої меча і магії III)** (`tactics/heroes-of-might-and-magic-3`) — Стрілець: набої, блокування сусідом, штраф дальності 10 гексів і муру. [Джерело](<https://en.wikipedia.org/wiki/Heroes_of_Might_and_Magic_III>)
5. **Master of Monsters** · **Для першого прототипу** (`tactics/master-of-monsters`) — Новий призов — лише в межах нового ліміту». [Джерело](<https://en.wikipedia.org/wiki/Master_of_Monsters>)

## Ціна
Запропонована ціна — ☘️. У файлах ігор — ☘️ 1. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`piece-move-patterns` — Кожна фігура ходить за своїм візерунком: кінь буквою Г через фігури, тура й слон по лінії до першої перешкоди, пішак уперед.

## Непевне
—

## Чернетка картки
```yaml
- flying-move: "☘️ Політ через фігури в межах дальності ✍️ — Політ через фігури в межах дальності."
```
