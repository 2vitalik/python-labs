---
id: hand-of-tiles
written: template
kind: new
name_ua: "Запас плиток у руці гравця"
zone: game-logic/economy
games: 32
coin: tin
coin_seen: {"wood": 1, "tin": 4}
---
# Запас плиток у руці гравця

## Суть
Кожен учасник має власний набір доступних плиток. Хід забирає вибрану плитку з руки, а окреме правило визначає момент поповнення.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Звідки беруть наступну плитку | Tile-bag-window: які плитки ще не вийшли (мішок + рука суперника) · Прихована рука з N плиток з добором · Рука плиток із добиранням | `word-number/scrabble` · `board-digital/qwirkle-ingenious` · `connect-rotate/tsuro` |

Для чернетки можна взяти вісь «звідки беруть наступну плитку».

## Приклади
1. **Scrabble (цифрові версії; Words With Friends)** (`word-number/scrabble`) — Tile-bag-window: які плитки ще не вийшли (мішок + рука суперника) — класичний «трекінг плиток» вбудовано. [Джерело](<https://en.wikipedia.org/wiki/Scrabble>)
2. **Qwirkle + Ingenious (Квіркл, Genial)** (`board-digital/qwirkle-ingenious`) — Прихована рука з N плиток з добором. [Джерело](<https://en.wikipedia.org/wiki/Qwirkle>)
3. **Tsuro (+ Indigo)** (`connect-rotate/tsuro`) — Рука плиток із добиранням. [Джерело](<https://en.wikipedia.org/wiki/Tsuro>)
4. **Hero Academy** (`tactics/hero-academy`) — Рука — випадкові плитки з колоди команди (юніти, закляття, зілля, спорядження) і добирається після ходу. [Джерело](<https://en.wikipedia.org/wiki/Hero_Academy>)
5. **Escape from Atlantis** · **Для першого прототипу** (`board-digital/escape-from-atlantis`) — Приховане: цінність кожної людини (навіть власник не показує), спід знятих плиток у руці. [Джерело](<https://www.ultraboardgames.com/survive-escape-from-atlantis/game-rules.php>)

## Ціна
Запропонована ціна — 🌳. У файлах ігор — ☘️ 1 · 🌳 4. Серед оцінок є така сама монетка. Для порівняння варто однаково зафіксувати параметр «звідки беруть наступну плитку».

## Сусіди
`tile-bag-draw` — Зберігай запас плиток як мішок.

## Непевне
—

## Чернетка картки
```yaml
- hand-of-tiles: "🌳 Запас плиток у руці гравця ✍️ — Кожен учасник має власний набір доступних плиток."
```
