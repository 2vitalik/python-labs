---
id: game-pause
written: template
kind: catalog
name_ua: "Пауза"
zone: game-logic/difficulty
games: 199
coin: wood
coin_seen: {}
---
# Пауза

## Суть
Клавіша (P, Esc) зупиняє гру: вороги, таймери й анімації стоять, ввід ігнорується, доки не продовжиш; на екрані видно, що гра на паузі. Лише для гри, де час іде сам (вороги, таймер, секундомір): у покроковій грі без таймерів зупиняти нічого. Меню паузи з пунктами — тип вікна «Пауза-меню».

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Що можна побачити або зробити після паузи | Клавіатура (Guideline): ←/→ · Час: Classic/Zen — покроково (хід = обмін), анімації каскаду не вимагають вводу · пауза-заморожування | `falling-match/tetris` · `falling-match/bejeweled` · `maze-arcade/splix-io` |

У каталозі слотів немає. Для обговорення можна взяти вісь «що можна побачити або зробити після паузи».

## Приклади
1. **Tetris (Тетрис, Tetris Guideline)** (`falling-match/tetris`) — Клавіатура (Guideline): ←/→ — зсув (DAS/ARR), ↑ — поворот за годинниковою, Z/Ctrl — проти, ↓ — soft drop, Space — hard drop, C/Shift — hold, Esc/F1 — пауза. [Джерело](<https://tetris.wiki/Tetris_Guideline>)
2. **Bejeweled (1–3, Twist)** (`falling-match/bejeweled`) — Час: Classic/Zen — покроково (хід = обмін), анімації каскаду не вимагають вводу; Action/Lightning/Blitz — real-time таймер поверх покрокового поля. [Джерело](<https://en.wikipedia.org/wiki/Bejeweled_3>)
3. **Splix.io** (`maze-arcade/splix-io`) — P — пауза-заморожування; O — сховати лідерборд; M — сховати інших глядачів. [Джерело](<https://splix.io>)
4. **Elevator Saga** (`program-robots/elevator-saga`) — Game-screen: заголовок «Challenge #N: умова», кнопка старт / пауза, speed-slider (−, ×k, +). [Джерело](<https://play.elevatorsaga.com/>)
5. **Puyo Puyo (Пуйо Пуйо)** · **Для першого прототипу** (`falling-match/puyo-puyo`) — Під час фази ланцюга ввід ігнорується — гравець дивиться на каскад. [Джерело](<https://en.wikipedia.org/wiki/Puyo_Puyo>)

## Ціна
Каталог — ☘️. Окремої оцінки, однозначно прив’язаної до цієї механіки, у вибірці не знайдено.

## Сусіди
`pause-menu` — Поверх гри — меню щонайменше з двох пунктів, серед них «Продовжити» (а ще «Почати рівень заново», «Головне меню»).

## Непевне
—
