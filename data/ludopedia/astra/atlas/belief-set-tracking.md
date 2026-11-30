---
id: belief-set-tracking
written: template
kind: new
name_ua: "Множина можливих позицій прихованої сутності"
zone: entities/state
games: 12
coin: silver
coin_seen: {"silver": 1}
---
# Множина можливих позицій прихованої сутності

## Суть
Множина можливих позицій прихованої сутності. Запиши початкове значення властивості й подію, після якої воно змінюється. Для перевірки порівняй стан сутності до і після цієї події.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Яке значення змінюється та що запускає перехід | Множина можливих позицій прихованої сутності · Прихований рух на копії поля + відповіді на запити (камера/очі/колір) · Розкриття схованки при відвідуванні мисливцем + множина можливих позицій Дракули з відкритих карт… | `hidden-deduction/scotland-yard` · `hidden-deduction/clue-the-great-museum-caper` · `hidden-deduction/fury-of-dracula` |

Для чернетки можна взяти вісь «яке значення змінюється та що запускає перехід».

## Приклади
1. **Scotland Yard (Скотланд-Ярд)** (`hidden-deduction/scotland-yard`) — Множина можливих позицій Mr. [Джерело](<https://en.wikipedia.org/wiki/Scotland_Yard_(board_game)>)
2. **Clue: The Great Museum Caper** (`hidden-deduction/clue-the-great-museum-caper`) — Прихований рух на копії поля + відповіді на запити (камера/очі/колір) — belief-set-tracking для детективів: множина можливих клітин злодія після кожного відгуку. [Джерело](<https://en.wikipedia.org/wiki/Clue:_The_Great_Museum_Caper>)
3. **The Fury of Dracula** (`hidden-deduction/fury-of-dracula`) — Розкриття схованки при відвідуванні мисливцем + множина можливих позицій Дракули з відкритих карт і сорочок. [Джерело](<https://en.wikipedia.org/wiki/The_Fury_of_Dracula>)
4. **Specter Ops** (`hidden-deduction/specter-ops`) — Множина можливих позицій агента з урахуванням «clear» від кожного мисливця. [Джерело](<https://gamingtrend.com/reviews/one-mans-espionage-agent-anothers-freedom-fighter-specter-ops-review>)
5. **Nuns on the Run** · **Для першого прототипу** (`hidden-deduction/nuns-on-the-run`) — AI-варта, що веде множину можливих позицій послушниць. [Джерело](<https://mind-maze.uk/nuns-on-the-run/rules/notr-rules.pdf>)

## Ціна
Запропонована ціна — 🥈. У файлах ігор — 🥈 1. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`coverage-area` — Сутність щотіку чи щоходу діє на всіх у зоні довкола себе — радіус, квадрат, хрест: вежа бʼє будь-кого в радіусі, спринклер поливає, опудало відганяє.

## Непевне
—

## Чернетка картки
```yaml
- belief-set-tracking: "🥈 Множина можливих позицій прихованої сутності ✍️ — Множина можливих позицій прихованої сутності."
```
