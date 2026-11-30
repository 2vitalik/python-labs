---
id: keyboard-state
written: template
kind: new
name_ua: "Клавіатура зі станами літер"
zone: interface/hud
games: 9
coin: wood
coin_seen: {"wood": 2}
---
# Клавіатура зі станами літер

## Суть
Клавіатура зі станами літер. Один описаний варіант — «Клавіатура з кольорами спроб». Виведи значення з поточного стану гри. Після ходу оновлюй його з того самого джерела, з якого правила читають позицію.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Які дії або факти лишаються видимими | Клавіатура зі станами літер · Клавіатура з кольорами спроб · Під полем — екранна клавіатура зі станами літер | `word-number/wordle` · `word-number/lexilotl` · `word-number/absurdle` |

Для чернетки можна взяти вісь «які дії або факти лишаються видимими».

## Приклади
1. **Wordle** (`word-number/wordle`) — Під полем — екранна клавіатура QWERTY, що теж є «полем стану» (кольори літер). [Джерело](<https://en.wikipedia.org/wiki/Wordle>)
2. **Lexilotl: Crossword Puzzle Run** (`word-number/lexilotl`) — Стан клавіатури з кольорами (як у Wordle). [Джерело](<https://store.steampowered.com/app/4735750/Lexilotl_Crossword_Puzzle_Run/>)
3. **Absurdle** (`word-number/absurdle`) — Під полем — екранна клавіатура зі станами літер. [Джерело](<https://en.wikipedia.org/wiki/Absurdle>)
4. **Quordle / Octordle** (`word-number/quordle`) — Клавіатура з секторами по полях — похідний стан на N полів, рендер поділеної клавіші. [Джерело](<https://en.wikipedia.org/wiki/Quordle>)
5. **Mathler** · **Для першого прототипу** (`word-number/mathler`) — Game-screen: ціль-число, поле, on-screen-keyboard зі станами. [Джерело](<https://www.mathler.com/>)

## Ціна
Запропонована ціна — ☘️. У файлах ігор — ☘️ 2. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`keyboard-controls` — Рух, дії, перепризначення клавіш.

## Непевне
—

## Чернетка картки
```yaml
- keyboard-state: "☘️ Клавіатура зі станами літер ✍️ — Клавіатура зі станами літер."
```
