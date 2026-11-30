---
id: ammo-limit
written: template
kind: new
name_ua: "Обмежений боєзапас"
zone: entities/combat
games: 8
coin: wood
coin_seen: {"wood": 3}
---
# Обмежений боєзапас

## Суть
Обмежений боєзапас. Один описаний варіант — «Обмежені постріли, 0 = поразка». Спершу задай позиції учасників і відтвори один удар. Перевір його наслідок окремо для цілі в зоні дії та поза нею.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Що витрачається при пострілі й коли запас відновлюється | є пропозиція · Патрони — обмежені, «рахуй патрони» · Стрілець: набої, блокування сусідом, штраф дальності 10 гексів і муру | `maze-arcade/marvins-maze` · `roguelike/quasimorph` · `tactics/heroes-of-might-and-magic-3` |

Для чернетки можна взяти вісь «що витрачається при пострілі й коли запас відновлюється».

## Приклади
1. **Marvin's Maze** (`maze-arcade/marvins-maze`) — Запас пострілів із підбирань (лічильник ammo). [Джерело](<https://en.wikipedia.org/wiki/Marvin%27s_Maze>)
2. **Quasimorph** (`roguelike/quasimorph`) — Патрони — обмежені, «рахуй патрони». [Джерело](<https://store.steampowered.com/app/2059170/Quasimorph/>)
3. **Heroes of Might and Magic III (Герої меча і магії III)** (`tactics/heroes-of-might-and-magic-3`) — Стрілець: набої, блокування сусідом, штраф дальності 10 гексів і муру. [Джерело](<https://en.wikipedia.org/wiki/Heroes_of_Might_and_Magic_III>)
4. **The Bazaar** (`tower-lanes/the-bazaar`) — Предмет з набоями — спрацьовує, доки є набої; інші предмети перезаряджають. [Джерело](<https://loadlastsave.substack.com/p/the-bazaar-review>)
5. **Hunt the Wumpus («Полювання на Вампуса»)** · **Для першого прототипу** (`hidden-deduction/hunt-the-wumpus`) — Обмежені постріли, 0 = поразка. [Джерело](<https://en.wikipedia.org/wiki/Hunt_the_Wumpus>)

## Ціна
Запропонована ціна — ☘️. У файлах ігор — ☘️ 3. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`shoot-modes` — Сімʼя: черга / дріб.

## Непевне
—

## Чернетка картки
```yaml
- ammo-limit: "☘️ Обмежений боєзапас ✍️ — Обмежені постріли, 0 = поразка."
```
