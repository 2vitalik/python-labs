---
id: replay
written: template
kind: catalog
name_ua: "Запис партії й повтор"
zone: interface/results
games: 124
coin: silver
coin_seen: {"silver": 3}
---
# Запис партії й повтор

## Суть
Гра записує партію — ходи чи ввід по тіках — і може програти її знову, навіть після перезапуску: сутності повторюють усе, як було. Вікно з кнопками перегляду — «Перегляд повтору / історії ходів», ходи текстом у нотації — «Запис ходів у нотації».

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Які дані спроби доступні після завершення | (неоднозначність Nbd2, суфікси +/#) · програвання LURD · кожна партія записується, перегляд з будь-якої миті (official: «recording and replay») | `chess-abstract/chess` · `push-slide/sokoban` · `roguelike/brogue` |

У каталозі слотів немає. Для обговорення можна взяти вісь «які дані спроби доступні після завершення».

## Приклади
1. **Chess (Шахи) — цифрова гра** (`chess-abstract/chess`) — Нотація SAN/FEN/PGN як імпорт-експорт і replay (неоднозначність Nbd2, суфікси +/#). [Джерело](<https://en.wikipedia.org/wiki/Rules_of_chess>)
2. **Sokoban (Сокобан)** (`push-slide/sokoban`) — Розвʼязок записується LURD-нотацією: u d l r — кроки, великі U D L R — кроки з поштовхом (DDrdrruLruLLDllU); з неї працюють replay, експорт і перевірка рекордів. [Джерело](<https://en.wikipedia.org/wiki/Sokoban>)
3. **Brogue** (`roguelike/brogue`) — Replay — кожна партія записується, перегляд з будь-якої миті (official: «recording and replay»). [Джерело](<https://sites.google.com/site/broguegame/>)
4. **Fibble** (`word-number/fibble`) — Spectator + replay: Live / Replays — дивитися чужі розвʼязки наживо або записом після власного; твій розвʼязок іде в спільний пул. [Джерело](<https://fibble.xyz>)
5. **Squabble** · **Для першого прототипу** (`word-number/squabble`) — Spectator після вибування, replay будь-якого матчу з програвачем. [Джерело](<https://en.wikipedia.org/wiki/Squabble_(video_game)>)

## Ціна
Каталог — 🥈. У файлах ігор — 🥈 3. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`move-notation` — Ходи записуються в стандартній нотації гри з усіма її позначками.

## Непевне
—
