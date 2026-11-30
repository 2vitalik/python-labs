---
id: reveal-letter
written: template
kind: new
name_ua: "Підказка: відкрити одну літеру"
zone: levels/format
games: 7
coin: wood
coin_seen: {"wood": 1}
---
# Підказка: відкрити одну літеру

## Суть
Підказка: відкрити одну літеру. Для першої реалізації відтвори дію з останнього прикладу й перевір результат на одному ході.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Як відкривається частина відповіді | Підказка: відкрити одну літеру · Check / reveal по літері, слову, сітці · Кнопки Hint (одна літера) і Reveal row (усе слово); налаштування Auto-reorder | `word-number/codeword` · `word-number/cryptic-crossword` · `word-number/linkedin-crossclimb` |

Для чернетки можна взяти вісь «як відкривається частина відповіді».

## Приклади
1. **Codeword** (`word-number/codeword`) — Підказка: відкрити одну літеру. [Джерело](<https://simplydailypuzzles.com/daily-codeword/how-to-play.html>)
2. **Cryptic crossword (Криптичний кросворд)** (`word-number/cryptic-crossword`) — Check / reveal по літері, слову, сітці. [Джерело](<https://en.wikipedia.org/wiki/Cryptic_crossword>)
3. **LinkedIn Crossclimb** (`word-number/linkedin-crossclimb`) — Кнопки Hint (одна літера) і Reveal row (усе слово); налаштування Auto-reorder. [Джерело](<https://www.lilachbullock.com/linkedin-crossclimb/>)
4. **Wordscapes** (`word-number/wordscapes`) — Сітка — квадратна решітка з перетинами; знайдене слово відкриває літери й у перетинах інших слів. [Джерело](<https://en.wikipedia.org/wiki/Wordscapes>)
5. **Arrowword (Сканворд)** · **Для першого прототипу** (`word-number/arrowword`) — Сітка, у якій клітини двох видів: клітини-питання з коротким означенням (слово, абревіатура, картинка) і білі клітини для літер. [Джерело](<https://en.wiktionary.org/wiki/arrowword>)

## Ціна
Запропонована ціна — ☘️. У файлах ігор — ☘️ 1. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`import-open-formats` — Гра відкриває рівні в чужому відкритому форматі, як вони лежать в інтернеті, — колекції Sokoban у .xsb, судоку рядком із 81 цифри, шахові позиції у FEN — і грає їх без ручної переробки.

## Непевне
—

## Чернетка картки
```yaml
- reveal-letter: "☘️ Підказка: відкрити одну літеру ✍️ — Підказка: відкрити одну літеру."
```
