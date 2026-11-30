---
id: level-password
written: template
kind: catalog
name_ua: "Вхід на рівень за паролем"
zone: interface/menus
games: 48
coin: wood
coin_seen: {"wood": 3}
---
# Вхід на рівень за паролем

## Суть
Вікно, де вводиш код рівня, — і гра починається з цього рівня; хибний код — повідомлення, а код наступного рівня видно після проходження (Bomberman, Chip's Challenge). Досить таблиці «код → рівень»; пароль, що несе ще й запас чи очки, — та сама картка, позиція посеред рівня рядком — «Стан гри як рядок-код».

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Які дані показано і що можна зробити з цього екрана | на кожен рівень (C64: таблиця на рейтинг) · Вхід на рівень за паролем · кодовий циліндр у хабі — 5 барабанів сигілів, тіні, майданчик вибору, портал | `dig-gravity/lemmings` · `connect-rotate/pipe-mania` · `thinky/reliquia-park` |

У каталозі слотів немає. Для обговорення можна взяти вісь «які дані показано і що можна зробити з цього екрана».

## Приклади
1. **Lemmings** (`dig-gravity/lemmings`) — Level-password на кожен рівень (C64: таблиця на рейтинг). [Джерело](<https://en.wikipedia.org/wiki/Lemmings_(video_game)>)
2. **Pipe Mania (Pipe Dream)** (`connect-rotate/pipe-mania`) — Level-password — ввести пароль із бонус-раунду, щоб почати з потрібного рівня. [Джерело](<https://en.wikipedia.org/wiki/Pipe_Mania>)
3. **Reliquia Park** (`thinky/reliquia-park`) — Level-password: кодовий циліндр у хабі — 5 барабанів сигілів, тіні, майданчик вибору, портал. [Джерело](<https://parachor.itch.io/reliquiapark>)
4. **Moai-kun** (`grid-platformer/moai-kun`) — Level-password — 6 символів (цифри й літери A–F), видається приблизно кожні 4 рівні. [Джерело](<https://en.wikipedia.org/wiki/Moai-kun>)
5. **Bombuzal** · **Для першого прототипу** (`thinky/bombuzal`) — Level-password: 4-літерне слово (BOMB — 1-й рівень, SINK — 128-й). [Джерело](<https://www.c64-wiki.com/wiki/Bombuzal>)

## Ціна
Каталог — ☘️. У файлах ігор — ☘️ 3. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`state-string` — Поточну позицію можна скопіювати рядком (Sokoban RLE, 36 символів Rush Hour) і вставити назад — гра відновлюється.

## Непевне
—
