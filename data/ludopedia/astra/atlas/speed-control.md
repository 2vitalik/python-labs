---
id: speed-control
written: template
kind: new
name_ua: "Зміна швидкості симуляції"
zone: interface/input
games: 20
coin: wood
coin_seen: {"wood": 4, "tin": 1}
---
# Зміна швидкості симуляції

## Суть
Змінюй частоту виконання однакового кроку симуляції. Звір результат після однакової кількості кроків на звичайній і підвищеній швидкості.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Як гравець змінює темп | Кнопка Start/Stop · Швидкість симуляції від паузи до 200× · Speed-control (0.5–3.0×) + тимчасовий fast-forward утриманням | `connect-rotate/trainyard` · `program-robots/robot-odyssey` · `hidden-deduction/minesweeper-sonar` |

Для чернетки можна взяти вісь «як гравець змінює темп».

## Приклади
1. **Trainyard** (`connect-rotate/trainyard`) — Кнопка Start/Stop; слайдер швидкості симуляції (змінювати можна на ходу, щоб побачити, де ламається). [Джерело](<https://trainyard.ca/>)
2. **Robot Odyssey** (`program-robots/robot-odyssey`) — Швидкість симуляції від паузи до 200×. [Джерело](<https://robotodyssey.online/>)
3. **Minesweeper Sonar** (`hidden-deduction/minesweeper-sonar`) — Speed-control (0.5–3.0×) + тимчасовий fast-forward утриманням. [Джерело](<https://store.steampowered.com/app/3133120/Minesweeper_Sonar/>)
4. **Bomb Club Deluxe** (`thinky/bomb-club-deluxe`) — Speed-control ланцюга; high-contrast; Steam: «Color Alternatives», «Camera Comfort». [Джерело](<https://store.steampowered.com/app/1771440/Bomb_Club_Deluxe/>)
5. **Defender's Quest: Valley of the Forgotten** · **Для першого прототипу** (`tower-lanes/defenders-quest`) — Кнопки швидкості й паузи; «Send NEXT» — наступна хвиля раніше. [Джерело](<https://store.steampowered.com/app/218410/Defenders_Quest_Valley_of_the_Forgotten_DX_edition/>)

## Ціна
Запропонована ціна — ☘️. У файлах ігор — ☘️ 4 · 🌳 1. Серед оцінок є така сама монетка. Для порівняння варто однаково зафіксувати параметр «як гравець змінює темп».

## Сусіди
`game-pause` — Клавіша (P, Esc) зупиняє гру: вороги, таймери й анімації стоять, ввід ігнорується, доки не продовжиш.

## Непевне
—

## Чернетка картки
```yaml
- speed-control: "☘️ Зміна швидкості симуляції ✍️ — Змінюй частоту виконання однакового кроку симуляції."
```
