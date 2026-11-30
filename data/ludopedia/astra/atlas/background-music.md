---
id: background-music
written: template
kind: catalog
name_ua: "Фонова музика"
zone: interface/sound
games: 107
coin: wood
coin_seen: {}
---
# Фонова музика

## Суть
Музика грає фоном у циклі; вимикач у налаштуваннях — «Перемикач музики». Для першої реалізації відтвори дію з останнього прикладу й перевір результат на одному ході.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Яка подія змінює звук | Темп лінії = BPM треку, синхронізація логіки з музикою · Settings-window: музика, звук, вікно/повний екран · музика розділів | `falling-match/lumines` · `falling-match/bejeweled` · `push-slide/club-soko` |

У каталозі слотів немає. Для обговорення можна взяти вісь «яка подія змінює звук».

## Приклади
1. **Lumines (Люмінес)** (`falling-match/lumines`) — Темп лінії = BPM треку, синхронізація логіки з музикою. [Джерело](<https://en.wikipedia.org/wiki/Lumines:_Puzzle_Fusion>)
2. **Bejeweled (1–3, Twist)** (`falling-match/bejeweled`) — Settings-window: музика, звук, вікно/повний екран; Zen — налаштування дихання, мантри, звуків природи. [Джерело](<https://en.wikipedia.org/wiki/Bejeweled_3>)
3. **Club Soko** (`push-slide/club-soko`) — Levels-sequential: 100+ пазлів у 6 розділах, кожен зі своєю музикою; level-select. [Джерело](<https://store.steampowered.com/app/3346410/Club_Soko/>)
4. **Inner Tao** (`thinky/inner-tao`) — Наголос на саундтреку (background-music). [Джерело](<https://store.steampowered.com/app/1115870/Inner_Tao/>)
5. **Sleeper Cells** · **Для першого прототипу** (`build-sim/sleeper-cells`) — Restart-level (Space), remap-controls, tutorial, фонова музика. [Джерело](<https://thesquaregroot.itch.io/sleeper-cells>)

## Ціна
Каталог — ☘️. Окремої оцінки, однозначно прив’язаної до цієї механіки, у вибірці не знайдено.

## Сусіди
`music-toggle` — Перемикач у налаштуваннях чи клавіша вимикає фонову музику й вмикає знову — вона справді замовкає й вертається.

## Непевне
—
