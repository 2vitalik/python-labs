---
id: map-window
written: template
kind: catalog
name_ua: "Повна карта рівня"
zone: interface/menus
games: 120
coin: tin
coin_seen: {}
---
# Повна карта рівня

## Суть
Лише в грі, де ігровий екран показує не весь рівень («Камера за гравцем», скрол екранами, «Туман війни»): окреме вікно з усією мапою рівня (з туманом — лише дослідженим), гравець позначений, вихід — назад у гру. Мінімапа в кутку — «Мінімапа/радар», мапа вибору рівнів — «Мапа світу з вузлами-рівнями».

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Які дані показано і що можна зробити з цього екрана | / оверлеї мапи · Sky Palace над мапою світу: перелетіти до землі, «Fight Monsters» · сонячні системи, кожна | `tactics/civilization` · `build-sim/actraiser-sim` · `connect-rotate/rytmos` |

У каталозі слотів немає. Для обговорення можна взяти вісь «які дані показано і що можна зробити з цього екрана».

## Приклади
1. **Civilization (бойовий шар юнітів, I–VI)** (`tactics/civilization`) — Map-window / оверлеї мапи; log-window (журнал подій), stats-window (демографія, рейтинги), дипломатичний екран з лідером. [Джерело](<https://en.wikipedia.org/wiki/Civilization_V>)
2. **ActRaiser (режим симуляції)** (`build-sim/actraiser-sim`) — Map-window — Sky Palace над мапою світу: перелетіти до землі, «Fight Monsters» (Action Mode), «Observe the People» (симуляція), Select Magic, Status of Master, Other. [Джерело](<https://archive.org/details/act-raiser-usa>)
3. **Rytmos** (`connect-rotate/rytmos`) — Map-window: сонячні системи, кожна — музичний жанр (мбіра Зімбабве, ефіопський джаз, гамелан, японська ambient-музика…); планетоїди — вузли. [Джерело](<https://store.steampowered.com/app/1634220/Rytmos/>)
4. **Drop Duchy** (`falling-match/drop-duchy`) — Map-window — розгалужена мапа акту: ворожі, мирні й бонусні локації (Guild, Depot, Trading Fair, University, Expedition Port, Fortune Teller…), бос у кінці. [Джерело](<https://store.steampowered.com/app/2525310/>)
5. **Minato** · **Для першого прототипу** (`hidden-deduction/minato`) — Map-window: мапа поверху з вузлами стадій (звичайні, магазин, челенджі, вівтар, секрет, гардіан). [Джерело](<https://noshuio.itch.io/minato>)

## Ціна
Каталог — 🌳. Окремої оцінки, однозначно прив’язаної до цієї механіки, у вибірці не знайдено.

## Сусіди
`world-map` — Рівні складаються в граф (світи, гілки): пройдений відкриває сусідні, порядок можна обирати.

## Непевне
—
