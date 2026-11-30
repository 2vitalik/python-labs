---
id: hold-piece
written: template
kind: new
name_ua: "Відкласти фігуру"
zone: entities/state
games: 6
coin: tin
coin_seen: {"tin": 1}
---
# Відкласти фігуру

## Суть
Відкласти фігуру. Один описаний варіант — «⏳ підтверджую (Tetris): склад». Запиши початкове значення властивості й подію, після якої воно змінюється. Для перевірки порівняй стан сутності до і після цієї події.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Що може нести гравець і де залишити | Відкласти фігуру · Game-screen: склянка, next-queue, hold, ghost-piece, очки, множник з індикатором затримки, «Best… · Рука, скидання = безкоштовний крок, обмін раз за хід, соло-«hold» однієї плитки | `falling-match/tetris` · `hidden-deduction/tetrisweeper` · `board-digital/beacon-patrol` |

Для чернетки можна взяти вісь «що може нести гравець і де залишити».

## Приклади
1. **Tetris (Тетрис, Tetris Guideline)** (`falling-match/tetris`) — Активна в слот, з слота (або з черги) нова фігура згори», set_state(hold, used); знімається при наступному локу. [Джерело](<https://tetris.wiki/Tetris_Guideline>)
2. **Tetrisweeper** (`hidden-deduction/tetrisweeper`) — Game-screen: склянка, next-queue, hold, ghost-piece, очки, множник з індикатором затримки, «Best Today», опційно — індикатор lock delay і превʼю на 4 тайли. [Джерело](<https://kertisjones.itch.io/tetrisweeper>)
3. **Beacon Patrol** (`board-digital/beacon-patrol`) — Рука, скидання = безкоштовний крок, обмін раз за хід, соло-«hold» однієї плитки. [Джерело](<https://store.steampowered.com/app/2273850/Beacon_Patrol/>)
4. **Triple Town** (`falling-match/triple-town`) — Склад-обмін (hold) — ; бот-видалення. [Джерело](<https://en.wikipedia.org/wiki/Triple_Town>)
5. **Drop Duchy** · **Для першого прототипу** (`falling-match/drop-duchy`) — Видно три наступні фігури; є слот резерву (hold). [Джерело](<https://store.steampowered.com/app/2525310/>)

## Ціна
Запропонована ціна — 🌳. У файлах ігор — 🌳 1. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`stack-climb` — Підйом на інші фігури.

## Непевне
—

## Чернетка картки
```yaml
- hold-piece: "🌳 Відкласти фігуру ✍️ — Відкласти фігуру."
```
