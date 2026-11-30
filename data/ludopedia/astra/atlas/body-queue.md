---
id: body-queue
written: template
kind: catalog
name_ua: "Тіло-черга"
zone: entities/move
games: 45
coin: bronze
coin_seen: {"wood": 1, "tin": 3, "bronze": 3}
---
# Тіло-черга

## Суть
Хвіст повторює шлях голови: кожен сегмент переходить туди, де щойно був попередній (черга, deque); так само переслідувач, що повзе точно слідом гравця (Жук у Mined-Out). Тип сегмента — «Хвіст / сегмент», ріст від їжі — «Ріст від їжі».

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Чи продовжують частини рухатися разом | Тіло як deque: push голови, pop хвоста, без pop при рості · зсув на 1 до хвоста й ріст із хвоста —  (обробляти з хвоста, щоб не затерти) · деталі з власним тілом і повторними клітинами) | `maze-arcade/snake` · `thinky/walking-dots` · `tactics/spybot-nightfall` |

У каталозі слотів немає. Для обговорення можна взяти вісь «чи продовжують частини рухатися разом».

## Приклади
1. **Snake (Змійка) / Nibbles / Nokia Snake** (`maze-arcade/snake`) — Тіло як deque: push голови, pop хвоста, без pop при рості — класичне завдання на структуру даних, картка body-queue + std-collections. [Джерело](<https://en.wikipedia.org/wiki/Snake_(video_game_genre)>)
2. **Walking Dots (てんてん虫)** (`thinky/walking-dots`) — Перетравлення: стани «порожня/повна» вздовж body-queue, зсув на 1 до хвоста й ріст із хвоста (обробляти з хвоста, щоб не затерти). [Джерело](<https://nebu-soku.itch.io/walking-dots>)
3. **Spybot: The Nightfall Incident (Lego Spybotics)** (`tactics/spybot-nightfall`) — Тіло-черга з max size, що росте при русі й ріжеться з хвоста атакою (поверх body-queue, деталі з власним тілом і повторними клітинами). [Джерело](<https://en.wikipedia.org/wiki/Lego_Spybotics>)
4. **Wriggle (clickmazes)** (`push-slide/wriggle`) — Вригл не може зсунутись убік чи стрибнути: він повзе тільки вздовж себе — потягнеш за голову, повзе вперед, за хвіст — назад, а тіло повторює шлях. [Джерело](<https://clickmazes.itch.io/wriggle>)
5. **Snafu (Intellivision)** · **Для першого прототипу** (`maze-arcade/snafu`) — Bite: тіло змійки — рухома черга ланок (10 на старті, максимум 20). [Джерело](<https://en.wikipedia.org/wiki/Snafu_(video_game)>)

## Ціна
Каталог — 🥉. У файлах ігор — ☘️ 1 · 🌳 3 · 🥉 3. Серед оцінок є така сама монетка.

## Сусіди
`grow-on-eat` — Зʼїв — став довшим: змійка додає сегмент у хвіст, і на полі це видно одразу.

## Непевне
—
