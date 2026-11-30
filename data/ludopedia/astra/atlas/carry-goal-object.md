---
id: carry-goal-object
written: template
kind: new
name_ua: "Донести обʼєкт до цілі"
zone: game-logic/win
games: 6
coin: wood
coin_seen: {"wood": 1, "tin": 1}
---
# Донести обʼєкт до цілі

## Суть
Донести обʼєкт до цілі. Один описаний варіант — «тут вантаж котиться й падає сам». Після дії, здатної завершити гру, перевір умову на оновленому полі. Для тесту візьми позицію за один хід до перемоги.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Що може нести гравець і де залишити | тут вантаж котиться й падає сам · золота стрілка на своїй цілі · Донести предмет до цілі | `dig-gravity/doki-doki-penguin-land` · `push-slide/golden-arrow` · `tactics/persona-5-tactica` |

Для чернетки можна взяти вісь «що може нести гравець і де залишити».

## Приклади
1. **Doki Doki Penguin Land (ドキドキペンギンランド)** (`dig-gravity/doki-doki-penguin-land`) — Яйце — пасивний вантаж: воно котиться від поштовху й падає, але розбивається, якщо пролетить надто далеко (нижче лінії за три поверхи) або торкнеться ворога. [Джерело](<https://en.wikipedia.org/wiki/Doki_Doki_Penguin_Land>)
2. **Golden Arrow** (`push-slide/golden-arrow`) — Перемога: кожна кольорова стрілка на контурі свого кольору (або золота — на своїй цілі). [Джерело](<https://store.steampowered.com/app/3633540/Golden_Arrow/>)
3. **Persona 5 Tactica** (`tactics/persona-5-tactica`) — Trial Gear — квестовий предмет: донести до цілі. [Джерело](<https://samurai-gamers.com/persona-5-tactica/p5t-battle-system-guide/>)
4. **Levelhead** (`grid-platformer/levelhead`) — Донести обʼєкт до цілі. [Джерело](<https://store.steampowered.com/app/792710/Levelhead/>)
5. **Stick to the Plan** · **Для першого прототипу** (`push-slide/stick-to-the-plan`) — Покрокова 3D-головоломка на клітинах від Dead Pixel Tales (2023): пес Роберто тримає в зубах довгу палицю — тростину, жердину, трубу — і має донести її до клітини з лапкою. [Джерело](<https://deadpixeltales.itch.io/stick-to-the-plan-jam>)

## Ціна
Запропонована ціна — ☘️. У файлах ігор — ☘️ 1 · 🌳 1. Серед оцінок є така сама монетка. Для порівняння варто однаково зафіксувати параметр «що може нести гравець і де залишити».

## Сусіди
`goal-state-check` — Кінцевий стан проти цілі.

## Непевне
—

## Чернетка картки
```yaml
- carry-goal-object: "☘️ Донести обʼєкт до цілі ✍️ — Донести обʼєкт до цілі."
```
