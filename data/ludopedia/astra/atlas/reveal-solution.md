---
id: reveal-solution
written: template
kind: new
name_ua: "Показати розвʼязок ціною балу"
zone: game-logic/difficulty
games: 6
coin: tin
coin_seen: {"tin": 1}
---
# Показати розвʼязок ціною балу

## Суть
Показати розвʼязок ціною балу. Для першої реалізації відтвори дію з останнього прикладу й перевір результат на одному ході.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Що можна побачити або зробити після паузи | Показати розвʼязок ціною балу · Show-solution: окремий PDF розвʼязків, який і є книгою правил · Show-solution (Reveal All Words) з reveal-penalty: до Expert — без статистики й серії | `word-number/nyt-digits` · `pencil-logic/overblock` · `word-number/quartiles` |

Для чернетки можна взяти вісь «що можна побачити або зробити після паузи».

## Приклади
1. **Digits (The New York Times)** (`word-number/nyt-digits`) — Показати розвʼязок ціною балу. [Джерело](<https://alexanderell.is/posts/digits/>)
2. **Overblock** (`pencil-logic/overblock`) — Show-solution: окремий PDF розвʼязків, який і є книгою правил. [Джерело](<https://xxuurruuii.itch.io/overblock>)
3. **Apple News+ Quartiles** (`word-number/quartiles`) — Show-solution (Reveal All Words) з reveal-penalty: до Expert — без статистики й серії. [Джерело](<https://www.cultofmac.com/how-to/quartiles>)
4. **Türen (Doors, Seethrough)** (`pencil-logic/tueren`) — F3 — підказка, F4 — розвʼязок, F6 — перевірка, PgUp / PgDn — undo / redo, Ctrl+S / Ctrl+L — зберегти / завантажити. [Джерело](<https://www.janko.at/Raetsel/Tueren/index.htm>)
5. **One to Three** · **Для першого прототипу** (`pencil-logic/one-to-three`) — «Сховане правило»: генератор пазлів, що вчать правило без тексту (кожен пазл має єдиний розвʼязок лише за правильного правила). [Джерело](<https://parasectw.itch.io/one-to-three>)

## Ціна
Запропонована ціна — 🌳. У файлах ігор — 🌳 1. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`picture-reveal` — Розвʼязок дає картинку.

## Непевне
—

## Чернетка картки
```yaml
- reveal-solution: "🌳 Показати розвʼязок ціною балу ✍️ — Показати розвʼязок ціною балу."
```
