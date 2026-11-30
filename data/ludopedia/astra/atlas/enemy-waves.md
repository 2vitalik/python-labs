---
id: enemy-waves
written: template
kind: catalog
name_ua: "Хвилі ворогів"
zone: game-logic/waves
games: 75
coin: bronze
coin_seen: {}
---
# Хвилі ворогів

## Суть
Вороги йдуть хвилями за розкладом рівня: у кожної хвилі свій склад і пауза перед нею, остання — велика фінальна; номер хвилі видно на екрані. Перемога після останньої — «Протриматись усі хвилі», смужка — «Смужка прогресу хвиль», поява поодинці за годинником — «Спавн за розкладом».

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Умова або наслідок правила | Перемога: пережити всі хвилі рівня · Перемога: нема (нескінченні хвилі, рекорд) · набіги з босом | `tower-lanes/plants-vs-zombies` · `maze-arcade/space-invaders` · `build-sim/dragon-quest-builders-rooms` |

У картці вже є `waves` (Хвиль), `final_wave` (Фінальна хвиля).

## Приклади
1. **Plants vs. Zombies (Рослини проти зомбі)** (`tower-lanes/plants-vs-zombies`) — Перемога: пережити всі хвилі рівня. [Джерело](<https://en.wikipedia.org/wiki/Plants_vs._Zombies_(video_game)>)
2. **Space Invaders (Космічні загарбники)** (`maze-arcade/space-invaders`) — Перемога: нема (нескінченні хвилі, рекорд). Поразка: 0 життів або строй дійшов донизу. Рахунок: 10/20/30 за прибульця, 50–300 за НЛО. [Джерело](<https://www.computerarcheology.com/Arcade/SpaceInvaders/>)
3. **Dragon Quest Builders (rooms)** (`build-sim/dragon-quest-builders-rooms`) — Час — real-time з циклом день/ніч; уночі сильніші монстри; набіги з босом періодично. [Джерело](<https://dragon-quest.org/wiki/Room_Recipes_(Dragon_Quest_Builders)>)
4. **Puzzle & Dragons (PAD, Пазли і Дракони)** (`falling-match/puzzle-and-dragons`) — Поверхи. [Джерело](<https://en.wikipedia.org/wiki/Puzzle_%26_Dragons>)
5. **SteamWorld Build** · **Для першого прототипу** (`build-sim/steamworld-build`) — Гніздо монстрів — регулярно випускає атаки. [Джерело](<https://en.wikipedia.org/wiki/SteamWorld_Build>)

## Ціна
Каталог — 🥉. Окремої оцінки, однозначно прив’язаної до цієї механіки, у вибірці не знайдено.

## Сусіди
`spawn-schedule` — Нові вороги чи предмети зʼявляються кожні N тіків, доки на полі менше ліміту (ворожі танки в Battle City, кажани з гнізда).

## Непевне
—
