---
id: hidden-movement
written: template
kind: new
name_ua: "Прихований рух: відома лише частина ходу"
zone: entities/move
games: 9
coin: bronze
coin_seen: {"bronze": 2}
---
# Прихований рух: відома лише частина ходу

## Суть
Прихований рух: відома лише частина ходу. Один описаний варіант — «Прихований рух сутності з записом у журнал». Побудуй маленьке поле з краєм і перешкодою. Один виклик правила має повертати наступну позицію сутності для кожного з цих випадків.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Що бачить гравець про позицію та напрямок | Прихований рух сутності з записом у журнал · Прихований рух: відома лише частина ходу · Прихований рух на копії поля + відповіді на запити (камера/очі/колір) | `hidden-deduction/scotland-yard` · `hidden-deduction/captain-sonar` · `hidden-deduction/clue-the-great-museum-caper` |

Для чернетки можна взяти вісь «що бачить гравець про позицію та напрямок».

## Приклади
1. **Scotland Yard (Скотланд-Ярд)** (`hidden-deduction/scotland-yard`) — Прихований рух сутності з записом у журнал. [Джерело](<https://en.wikipedia.org/wiki/Scotland_Yard_(board_game)>)
2. **Captain Sonar** (`hidden-deduction/captain-sonar`) — Прихований рух: відома лише частина ходу. [Джерело](<https://en.wikipedia.org/wiki/Captain_Sonar>)
3. **Clue: The Great Museum Caper** (`hidden-deduction/clue-the-great-museum-caper`) — Прихований рух на копії поля + відповіді на запити (камера/очі/колір) — belief-set-tracking для детективів: множина можливих клітин злодія після кожного відгуку. [Джерело](<https://en.wikipedia.org/wiki/Clue:_The_Great_Museum_Caper>)
4. **Escape from the Aliens in Outer Space** (`hidden-deduction/escape-from-the-aliens-in-outer-space`) — Прихований рух + журнал + колода оголошень (правда / блеф / тиша) (модель «що бачать інші»). [Джерело](<https://www.eftaios.com/>)
5. **Specter Ops** · **Для першого прототипу** (`hidden-deduction/specter-ops`) — Прихований рух з листом і правило last seen (остання видима клітина на шляху) — треба трасувати весь шлях, а не лише кінець. [Джерело](<https://gamingtrend.com/reviews/one-mans-espionage-agent-anothers-freedom-fighter-specter-ops-review>)

## Ціна
Запропонована ціна — 🥉. У файлах ігор — 🥉 2. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`row-conveyor` — Ціла смуга поля щотіку зсувається на клітину в свій бік разом з усім, що на ній, а те, що виїхало за край, заїжджає з протилежного (машини й колоди у Frogger, стрічка конвеєра).

## Непевне
—

## Чернетка картки
```yaml
- hidden-movement: "🥉 Прихований рух: відома лише частина ходу ✍️ — Прихований рух: відома лише частина ходу."
```
