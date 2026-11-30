---
id: ghost-piece
written: template
kind: new
name_ua: "Тінь падіння"
zone: interface/hud
games: 5
coin: wood
coin_seen: {"wood": 1}
---
# Тінь падіння

## Суть
Тінь падіння. Один описаний варіант — «тут — лише до рівня 100». Виведи значення з поточного стану гри. Після ходу оновлюй його з того самого джерела, з якого правила читають позицію.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Геометрія | ряд або стовпець · контур | `falling-match/magical-tetris-challenge` · `falling-match/tetromino-slide` |
| Що бачить або робить гравець | Тінь падіння · Game-screen: склянка, next-queue, hold, ghost-piece, очки, множник з… · тут — лише до рівня 100 | `falling-match/tetris` · `hidden-deduction/tetrisweeper` · `falling-match/tetris-the-grand-master` |

Для чернетки можна взяти вісь «геометрія».

## Приклади
1. **Tetris (Тетрис, Tetris Guideline)** (`falling-match/tetris`) — Тінь падіння. [Джерело](<https://tetris.wiki/Tetris_Guideline>)
2. **Tetrisweeper** (`hidden-deduction/tetrisweeper`) — Game-screen: склянка, next-queue, hold, ghost-piece, очки, множник з індикатором затримки, «Best Today», опційно — індикатор lock delay і превʼю на 4 тайли. [Джерело](<https://kertisjones.itch.io/tetrisweeper>)
3. **Tetris The Grand Master (TGM)** (`falling-match/tetris-the-grand-master`) — Шари: стек + активна фігура + TLS-тінь (лише до рівня 100) + 1 next. [Джерело](<https://tetris.wiki/Tetris_The_Grand_Master>)
4. **Magical Tetris Challenge** (`falling-match/magical-tetris-challenge`) — Колодязь 10×18; next — 2 фігури (аркада, N64, PS1), 1 (GBC); hold нема; є hard drop і ghost; допоміжна сітка стовпців. [Джерело](<https://en.wikipedia.org/wiki/Magical_Tetris_Challenge>)
5. **Tetromino Slide / Tetromino-Rutsch** · **Для першого прототипу** (`falling-match/tetromino-slide`) — Тінь-контур, де ляже фігура, через повторну перевірку fits вниз. [Джерело](<https://www.increpare.com/game/tetromino-slide-tetromino-rutsch.html>)

## Ціна
Запропонована ціна — ☘️. У файлах ігор — ☘️ 1. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`next-queue` — Поруч з полем видно одну чи кілька наступних фігур або кольорів, що зʼявляться (next у Tetris, превʼю кульок у Lines).

## Непевне
—

## Чернетка картки
```yaml
- ghost-piece: "☘️ Тінь падіння ✍️ — Тінь падіння."
```
