---
id: carrier-platform
written: template
kind: catalog
name_ua: "Платформа везе того, хто стоїть"
zone: entities/move
games: 61
coin: tin
coin_seen: {"tin": 2, "bronze": 2}
---
# Платформа везе того, хто стоїть

## Суть
Хто стоїть на рухомій платформі, щотіку зсувається разом з нею (колоди й черепахи у Frogger, плоти в A Monster's Expedition).

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Як опора або потік змінює позицію об’єкта | Платформа, що везе · Платформа везе гравця · ⏳ підтверджую (Frogger): ліфт, що везе блоки | `maze-arcade/frogger` · `thinky/a-monsters-expedition` · `falling-match/puzznic` |

У каталозі слотів немає. Для обговорення можна взяти вісь «як опора або потік змінює позицію об’єкта».

## Приклади
1. **Frogger (Жабка) / Crossy Road** (`maze-arcade/frogger`) — Платформа, що везе гравця, і смерть від виносу за край — двошарова клітина «вода + колода». [Джерело](<https://en.wikipedia.org/wiki/Frogger>)
2. **A Monster's Expedition** (`thinky/a-monsters-expedition`) — Платформа везе гравця. [Джерело](<https://en.wikipedia.org/wiki/A_Monster%27s_Expedition>)
3. **Puzznic** (`falling-match/puzznic`) — ⏳ підтверджую (Frogger): ліфт, що везе блоки. [Джерело](<https://en.wikipedia.org/wiki/Puzznic>)
4. **Camel Up** (`board-digital/camel-up`) — Божевільний верблюд (2-ге вид.) — рухається назад за сірим кубиком, везе тих, хто над ним; не враховується в рейтингу. [Джерело](<https://www.ultraboardgames.com/camel-up/game-rules.php>)
5. **Slider** · **Для першого прототипу** (`push-slide/slider`) — Гравець — ходить шматками мапи; їде разом зі шматком, на якому стоїть. [Джерело](<https://randomerz.itch.io/slider>)

## Ціна
Каталог — 🌳. У файлах ігор — 🌳 2 · 🥉 2. Серед оцінок є така сама монетка.

## Сусіди
`turn-when-blocked` — Сутність, що сама їде вперед, біля перешкоди обирає новий бік: ліворуч чи праворуч, назад або випадковий вільний.

## Непевне
—
