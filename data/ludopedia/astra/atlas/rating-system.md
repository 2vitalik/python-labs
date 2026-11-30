---
id: rating-system
written: template
kind: catalog
name_ua: "Рейтинг гравців"
zone: interface/results
games: 56
coin: bronze
coin_seen: {"silver": 2}
---
# Рейтинг гравців

## Суть
У кожного гравця (і в кожного рівня AI) є рейтинг Elo чи Glicko: після партії переможець забирає очки в переможеного — більше, якщо суперник сильніший; рейтинги видно таблицею. Потрібні кілька профілів на одному компʼютері, AI-суперник з рівнями чи «Онлайн-партія».

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Алгоритм · слот `algo` | elo／glicko2 | `chess-abstract/chess` |
| Що бачить або робить гравець | Рейтинг гравців · End-screen: «B+3.5» або «W+R» (resign) / «W+T» (time), зміна рейтингу · зірки ладдера | `chess-abstract/chess` · `chess-abstract/go` · `tactics/generals-io` |

У картці вже є `algo` (Алгоритм).

## Приклади
1. **Chess (Шахи) — цифрова гра** (`chess-abstract/chess`) — Рейтинг гравців. [Джерело](<https://en.wikipedia.org/wiki/Rules_of_chess>)
2. **Go (Ґо, вейці, бадук)** (`chess-abstract/go`) — End-screen: «B+3.5» або «W+R» (resign) / «W+T» (time), зміна рейтингу. [Джерело](<https://en.wikipedia.org/wiki/Go_(game)>)
3. **generals.io** (`tactics/generals-io`) — Рейтинг — зірки ладдера, у FFA враховуються місця. [Джерело](<https://arxiv.org/html/2507.06825v2>)
4. **Kotoba no Puzzle: Mojipittan (ことばのパズル もじぴったん)** (`word-number/mojipittan`) — Ранги Encore. [Джерело](<https://en.wikipedia.org/wiki/Kotoba_no_Puzzle:_Mojipittan>)
5. **Pokémon Duel (Pokémon Comaster)** · **Для першого прототипу** (`chess-abstract/pokemon-duel`) — League Match з Elo. [Джерело](<https://en.wikipedia.org/wiki/Pok%C3%A9mon_Duel>)

## Ціна
Каталог — 🥉. У файлах ігор — 🥈 2. У знайдених окремих оцінках цієї монетки немає.

## Сусіди
`online-multiplayer` — Двоє грають одну партію з різних компʼютерів: ходи йдуть через сервер чи сокет, стан в обох однаковий — живо або заочно, коли партія лежить на сервері й суперник ходить, щойно зайде.

## Непевне
—
