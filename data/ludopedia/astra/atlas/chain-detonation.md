---
id: chain-detonation
written: template
kind: catalog
name_ua: "Ланцюгова детонація"
zone: entities/combat
games: 44
coin: tin
coin_seen: {"bronze": 1}
---
# Ланцюгова детонація

## Суть
Вогонь вибуху, що дістав іншу бомбу чи міну, підриває її одразу, не чекаючи запалу, — і вибухи біжать ланцюгом (Bomberman, міни в танчиках). Сам вибух — «Вибух заданої форми», запал — «Бомба із запалом».

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Об’єкт і його поведінка | вибух підриває ворогів у зоні · Ланцюгова детонація з чергою подій в одному тіку · спецкукерка підриває іншу | `dig-gravity/boulder-dash` · `maze-arcade/bomberman` · `falling-match/candy-crush` |

У картці вже є `delay` (Затримка).

## Приклади
1. **Boulder Dash** (`dig-gravity/boulder-dash`) — Вибух 3×3 з типом результату (порожнеча/алмази) і ланцюгом через інших ворогів. [Джерело](<https://en.wikipedia.org/wiki/Boulder_Dash_(video_game)>)
2. **Bomberman** (`maze-arcade/bomberman`) — Ланцюгова детонація з чергою подій в одному тіку — черга/BFS по бомбах, щоб уникнути рекурсії й подвійного вибуху. [Джерело](<https://en.wikipedia.org/wiki/Super_Bomberman>)
3. **Candy Crush Saga** (`falling-match/candy-crush`) — Спецкукерка, зачеплена ефектом, спрацьовує (chain-detonation). [Джерело](<https://en.wikipedia.org/wiki/Candy_Crush_Saga>)
4. **Void Stranger** (`thinky/void-stranger`) — Бомба → вибухова мережа, що детонує звʼязною компонентою (flood fill). [Джерело](<https://store.steampowered.com/app/2121980/Void_Stranger/>)
5. **Kiki the Nano Bot** · **Для першого прототипу** (`grid-platformer/kiki-the-nano-bot`) — Куля — летить від стрільця; перемикає перемикачі, підриває бомби. [Джерело](<https://transmutrix.itch.io/kiki-the-nanobot>)

## Ціна
Каталог — 🌳. У файлах ігор — 🥉 1. У знайдених окремих оцінках цієї монетки немає.

## Сусіди
`blast-wave` — Вибух накриває клітини хрестом, квадратом чи радіусом, гасне на непробивному й лишає продукт (вогонь, алмази, порожнечу).

## Непевне
—
