---
id: cross-word-scoring
written: template
kind: new
name_ua: "Рахунок усіх утворених слів"
zone: game-logic/score
games: 9
coin: silver
coin_seen: {"silver": 1}
---
# Рахунок усіх утворених слів

## Суть
Рахунок усіх утворених слів. Зафіксуй подію, за яку нараховуються очки, та запиши рахунок до і після неї. Повторний показ того самого поля має зберігати суму.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| За яку подію і скільки очок нараховують | Рахунок усіх утворених слів · Збір усіх утворених слів (головне + перпендикулярні) і рахунок 2/1 з бонусами · Генератор усіх легальних ходів і вибір top (anchor squares + cross-checks, trie / DAWG) —  | `word-number/scrabble` · `word-number/upwords` · `word-number/duplicate-scrabble` |

Для чернетки можна взяти вісь «за яку подію і скільки очок нараховують».

## Приклади
1. **Scrabble (цифрові версії; Words With Friends)** (`word-number/scrabble`) — Очки — сума вартостей літер усіх утворених слів з урахуванням премійних клітин (×2/×3 літери чи слова); використати всі 7 плиток — бонус. [Джерело](<https://en.wikipedia.org/wiki/Scrabble>)
2. **Upwords** (`word-number/upwords`) — Збір усіх утворених слів (головне + перпендикулярні) і рахунок 2/1 з бонусами. [Джерело](<https://en.wikipedia.org/wiki/Upwords>)
3. **Duplicate Scrabble (Scrabble duplicate)** (`word-number/duplicate-scrabble`) — Генератор усіх легальних ходів і вибір top (anchor squares + cross-checks, trie / DAWG) — ; тай-брейк «найбільше відкриває поле» (метрика відкритості). [Джерело](<https://fr.wikipedia.org/wiki/Scrabble_duplicate>)
4. **Sumoku** (`word-number/sumoku`) — Утворено або завершено лінію з усіх 6 кольорів. [Джерело](<https://www.ultraboardgames.com/sumoku/game-rules.php>)
5. **Equate** · **Для першого прототипу** (`word-number/equate`) — Рахунок з преміями за плитку й за рівність, що діють лише на нові плитки. [Джерело](<https://en.wikipedia.org/wiki/Equate_(game)>)

## Ціна
Запропонована ціна — 🥈. У файлах ігор — 🥈 1. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`word-length-scoring` — Рахунок слова: Σ вартостей × довжина.

## Непевне
—

## Чернетка картки
```yaml
- cross-word-scoring: "🥈 Рахунок усіх утворених слів ✍️ — Рахунок усіх утворених слів."
```
