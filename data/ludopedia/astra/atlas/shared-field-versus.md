---
id: shared-field-versus
written: template
kind: new
name_ua: "Суперники діють на спільному полі"
zone: game-logic/opponent
games: 18
coin: bronze
coin_seen: {"tin": 1, "bronze": 2}
---
# Суперники діють на спільному полі

## Суть
Суперники діють на спільному полі. Один описаний варіант — «Двоє на спільному полі, кожен зі своїми юнітами». Визнач, які дії може подати кожен учасник і в якій черзі їх застосовують до спільної позиції.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Як гравці передають або узгоджують свої ходи | Двоє на спільному полі, кожен зі своїми юнітами · 2P в одному лабіринті, переможець — останній живий · 2–5 гравців на одному полі | `dig-gravity/lemmings` · `maze-arcade/entombed` · `falling-match/devil-dice` |

Для чернетки можна взяти вісь «як гравці передають або узгоджують свої ходи».

## Приклади
1. **Lemmings** (`dig-gravity/lemmings`) — Двоє на спільному полі, кожен зі своїми юнітами. [Джерело](<https://en.wikipedia.org/wiki/Lemmings_(video_game)>)
2. **Entombed** (`maze-arcade/entombed`) — 2P в одному лабіринті, переможець — останній живий. [Джерело](<https://en.wikipedia.org/wiki/Entombed_(1983_video_game)>)
3. **Devil Dice (XI)** (`falling-match/devil-dice`) — Wars — до 5 гравців одночасно через мультитап на одному полі; Battle — 2 (людина або CPU); Exhibition — кооператив двох. [Джерело](<https://ja.wikipedia.org/wiki/XI_(ゲーム)>)
4. **One Step From Eden** (`tower-lanes/one-step-from-eden`) — Mode-coop і mode-versus — локальні (shared/split screen); у co-op двоє ділять одну колоду, у PvP — наперед задані колоди. [Джерело](<https://en.wikipedia.org/wiki/One_Step_From_Eden>)
5. **ChuChu Rocket!** · **Для першого прототипу** (`maze-arcade/chuchu-rocket`) — Усе поле видно всім; iPad-версія показує чотири поля гравців на одному екрані. [Джерело](<https://en.wikipedia.org/wiki/ChuChu_Rocket!>)

## Ціна
Запропонована ціна — 🥉. У файлах ігор — 🌳 1 · 🥉 2. Серед оцінок є така сама монетка. Для порівняння варто однаково зафіксувати параметр «як гравці передають або узгоджують свої ходи».

## Сусіди
`shared-field-coop` — Двоє гравців на одному ширшому полі.

## Непевне
—

## Чернетка картки
```yaml
- shared-field-versus: "🥉 Суперники діють на спільному полі ✍️ — Суперники діють на спільному полі."
```
