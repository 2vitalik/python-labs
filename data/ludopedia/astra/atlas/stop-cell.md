---
id: stop-cell
written: template
kind: catalog
name_ua: "Клітина-гальмо"
zone: entities/interact
games: 5
coin: wood
coin_seen: {"wood": 1}
---
# Клітина-гальмо

## Суть
Клітина, на якій ковзання зупиняється, з якого боку на неї не заїхав: аватар стоїть на ній, хоча далі вільно (Inertia).

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Де сутність змінює напрямок або зупиняється | кущ зупиняє ковзання · пісок · промінь | `push-slide/headlong-hunt` · `thinky/croquet-conundrum` · `push-slide/spacekoban` |

У каталозі слотів немає. Для обговорення можна взяти вісь «де сутність змінює напрямок або зупиняється».

## Приклади
1. **Headlong Hunt** (`push-slide/headlong-hunt`) — Зупинити рух сутності, що ковзає (кущ, пастка); block описує відмову ходу, а не зупинку посеред ковзання. [Джерело](<https://toombler.itch.io/headlong-hunt>)
2. **Croquet Conundrum** (`thinky/croquet-conundrum`) — Пісок. [Джерело](<https://lummie-thief.itch.io/croquet-conundrum>)
3. **Spacekoban** (`push-slide/spacekoban`) — Промінь. [Джерело](<https://crabscout.com/app/discovery-spacekoban/>)
4. **Ice-sliding puzzles (Inertia і жанр «ковзай до упору»)** (`push-slide/ice-sliding-puzzles`) — Клітина-гальмо. [Джерело](<https://www.chiark.greenend.org.uk/~sgtatham/puzzles/doc/inertia.html>)
5. **Pokémon overworld puzzles (Gen I–II, лід, валуни Strength, спінери, телепорти)** · **Для першого прототипу** (`push-slide/pokemon-overworld-puzzles`) — Спінери + стоп-клітини: BFS по графу «клітина зупинки → клітина зупинки». [Джерело](<https://www.ludo.guide/guide/pokemon-gold-and-silver/rising-badge-route-44-and-ice-path>)

## Ціна
Каталог — ☘️. У файлах ігор — ☘️ 1. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`cell-transform` — Подія міняє тип сутності, і далі вона поводиться за правилами нового типу, а не лише виглядає інакше: заморожений ворог стає крижаним блоком, який можна штовхати (Kickle Cubicle).

## Непевне
—
