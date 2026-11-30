---
id: inventory-duration
written: template
kind: catalog
name_ua: "Час дії"
zone: entities/state
games: 5
coin: bronze
coin_seen: {}
---
# Час дії

## Суть
Час дії. Запиши початкове значення властивості й подію, після якої воно змінюється. Для перевірки порівняй стан сутності до і після цієї події.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Об’єкт і його поведінка | Підібраний орб дає запас зарядів · факел, амулет · power-up-и | `roguelike/hyperrogue` · `grid-platformer/montezumas-revenge` · `maze-arcade/pac-man-256` |

У картці вже є `duration` (Час дії).

## Приклади
1. **HyperRogue** (`roguelike/hyperrogue`) — Підібраний орб дає запас зарядів. Наприкінці кожного ходу запас зменшується на одиницю. [Джерело](<https://roguetemple.com/z/hyper/>)
2. **Montezuma's Revenge** (`grid-platformer/montezumas-revenge`) — Темні кімнати й факел, що діє до кінця рівня. [Джерело](<https://en.wikipedia.org/wiki/Montezuma%27s_Revenge_(video_game)>)
3. **Pac-Man 256** (`maze-arcade/pac-man-256`) — Power-up плитка — активує свою дію на час (рівень апгрейда → тривалість і очки). [Джерело](<https://en.wikipedia.org/wiki/Pac-Man_256>)
4. **Oxyd (+ Enigma)** (`connect-rotate/oxyd`) — Парасолька. [Джерело](<https://en.wikipedia.org/wiki/Oxyd>)
5. **Snake Rattle 'n' Roll** · **Для першого прототипу** (`maze-arcade/snake-rattle-n-roll`) — Невидимість, швидкість. [Джерело](<https://en.wikipedia.org/wiki/Snake_Rattle_%27n%27_Roll>)

## Ціна
Каталог — 🥉. Окремої оцінки, однозначно прив’язаної до цієї механіки, у вибірці не знайдено.

## Сусіди
`inventory` — Сутність носить підібрані предмети щонайменше двох видів: вони зберігаються, видно, скільки чого є (досить рядка на панелі стану), і витрачаються.

## Непевне
Каталог позначає цю картку як архівну.
