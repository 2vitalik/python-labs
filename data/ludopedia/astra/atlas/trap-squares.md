---
id: trap-squares
written: template
kind: new
name_ua: "Клітини-пастки з охороною"
zone: entities/interact
games: 6
coin: tin
coin_seen: {"tin": 1}
---
# Клітини-пастки з охороною

## Суть
Клітини-пастки з охороною. Один описаний варіант — «пастка-клітка, яку можна переставити». Задай дві сутності на малому полі й перевір, що після їхньої взаємодії змінилися саме передбачені властивості.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Які дії запускають пастку | пастка-клітка, яку можна переставити · Клітини-пастки з охороною · Прихована пастка на підлозі (яма, тривога, пастка монстрів); зараз — hazard | `push-slide/paquerette-down-the-bunburrows` · `chess-abstract/arimaa` · `roguelike/fatal-labyrinth` |

Для чернетки можна взяти вісь «які дії запускають пастку».

## Приклади
1. **Pâquerette Down the Bunburrows** (`push-slide/paquerette-down-the-bunburrows`) — Пастка-клітка, яку можна переставити. [Джерело](<https://store.steampowered.com/app/1628610/>)
2. **Arimaa** (`chess-abstract/arimaa`) — Пастки з перевіркою «охоронця» після кожного кроку, включно з тим, що охоронець пішов. [Джерело](<https://arimaa.com/arimaa/learn/rulesIntro.html>)
3. **Fatal Labyrinth (死の迷宮)** (`roguelike/fatal-labyrinth`) — Прихована пастка на підлозі (яма, тривога, пастка монстрів); зараз — hazard. [Джерело](<https://en.wikipedia.org/wiki/Fatal_Labyrinth>)
4. **Bahamut Lagoon** (`tactics/bahamut-lagoon`) — Ріка з таймером 3 ходи і пастка-яма з миттєвою загибеллю, імунітет летючих. [Джерело](<https://en.wikipedia.org/wiki/Bahamut_Lagoon>)
5. **Dungeon Twister** · **Для першого прототипу** (`tactics/dungeon-twister`) — Яма-пастка — непрохідна; Thief стоїть, Rope дозволяє, Wizard левітує, картка Jump перестрибує. [Джерело](<https://en.wikipedia.org/wiki/Dungeon_Twister>)

## Ціна
Запропонована ціна — 🌳. У файлах ігор — 🌳 1. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`search-hidden` — Пошук прихованого (двері, пастки) з імовірністю.

## Непевне
—

## Чернетка картки
```yaml
- trap-squares: "🌳 Клітини-пастки з охороною ✍️ — Клітини-пастки з охороною."
```
