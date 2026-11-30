---
id: match-3-swap
written: template
kind: new
name_ua: "Обмін сусідів зі збігом"
zone: entities/interact
games: 7
coin: tin
coin_seen: {"tin": 3}
---
# Обмін сусідів зі збігом

## Суть
Обмін сусідів зі збігом. Задай дві сутності на малому полі й перевір, що після їхньої взаємодії змінилися саме передбачені властивості.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Скільки клітин очищає одна дія | Обмін сусідів зі збігом · обмін двох сусідів · Механіка поля | `falling-match/bejeweled` · `falling-match/shariki` · `falling-match/candy-crush` |

Для чернетки можна взяти вісь «скільки клітин очищає одна дія».

## Приклади
1. **Bejeweled (1–3, Twist)** (`falling-match/bejeweled`) — Обмін сусідів зі збігом. [Джерело](<https://en.wikipedia.org/wiki/Bejeweled_3>)
2. **Shariki (Шарики)** (`falling-match/shariki`) — Поле кольорових кульок; хід — обмін двох сусідніх (по горизонталі чи вертикалі), і він дозволений лише тоді, коли дає збіг. [Джерело](<https://en.wikipedia.org/wiki/Shariki>)
3. **Candy Crush Saga** (`falling-match/candy-crush`) — Механіка поля — класичний match-3 (обмін двох сусідів лише зі збігом, каскади, поповнення згори), успадкований від Bejeweled. [Джерело](<https://en.wikipedia.org/wiki/Candy_Crush_Saga>)
4. **Zoo Keeper** (`falling-match/zoo-keeper`) — Спільна з Bejeweled. [Джерело](<https://en.wikipedia.org/wiki/Zoo_Keeper_(2003_video_game)>)
5. **Homescapes / Gardenscapes / Royal Match (мета-шар ремонту)** · **Для першого прототипу** (`falling-match/match3-meta-renovation`) — Поле match-3 довільної форми з шарами клітин і перешкодами; хід = обмін двох сусідів (або дотик до спецплитки в Royal Match). [Джерело](<https://en.wikipedia.org/wiki/Royal_Match>)

## Ціна
Запропонована ціна — 🌳. У файлах ігор — 🌳 3. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`swap-on-contact` — Сутність, що заходить на клітину іншої, не впирається, а міняється з нею місцями (SWAP у Baba Is You, скарабей у Khet).

## Непевне
—

## Чернетка картки
```yaml
- match-3-swap: "🌳 Обмін сусідів зі збігом ✍️ — Обмін сусідів зі збігом."
```
