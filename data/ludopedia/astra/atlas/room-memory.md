---
id: room-memory
written: template
kind: new
name_ua: "Непідкорена кімната скидається при виході"
zone: levels/progression
games: 5
coin: bronze
coin_seen: {"bronze": 2}
---
# Непідкорена кімната скидається при виході

## Суть
Непідкорена кімната скидається при виході. Збережи умову переходу та дані, що переходять у наступний етап. Перевір стан на останньому ході одного етапу й першому ході наступного.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Що зберігається після зміни рівня або сезону | Непідкорена кімната скидається при виході · Кімната як окремий міні-рівень з власним набором правил + скидання при виході (+room-memory) · Програш бою → повернення в Pokémon Center | `thinky/drod` · `push-slide/rpg-dungeon-puzzle-rooms` · `push-slide/pokemon-overworld-puzzles` |

Для чернетки можна взяти вісь «що зберігається після зміни рівня або сезону».

## Приклади
1. **Deadly Rooms of Death (DROD: King Dugan's Dungeon)** (`thinky/drod`) — Restore (save-slots-подібний): повернення до початку будь-якої відвіданої кімнати або чекпойнта. [Джерело](<https://en.wikipedia.org/wiki/Deadly_Rooms_of_Death>)
2. **RPG dungeon puzzle rooms (Pokémon, Zelda, Golden Sun, Lufia II)** (`push-slide/rpg-dungeon-puzzle-rooms`) — Кімната як окремий міні-рівень з власним набором правил + скидання при виході (+room-memory). [Джерело](<https://en.wikipedia.org/wiki/Lufia_II:_Rise_of_the_Sinistrals>)
3. **Pokémon overworld puzzles (Gen I–II, лід, валуни Strength, спінери, телепорти)** (`push-slide/pokemon-overworld-puzzles`) — Програш бою → повернення в Pokémon Center. [Джерело](<https://www.ludo.guide/guide/pokemon-gold-and-silver/rising-badge-route-44-and-ice-path>)
4. **DROD: Journey to Rooted Hold** (`thinky/drod-journey-to-rooted-hold`) — Game-screen: кімната + бічна панель як у DROD; нове — threat-clock (кишеньковий годинник, що відлічує до подій за лічильником), повідомлення «Secret Room!». [Джерело](<https://store.steampowered.com/app/422181/>)
5. **DROD: The Second Sky** · **Для першого прототипу** (`thinky/drod-the-second-sky`) — Room-help-link — кнопка «?» відкриває обговорення саме цієї кімнати. [Джерело](<https://store.steampowered.com/app/351320/>)

## Ціна
Запропонована ціна — 🥉. У файлах ігор — 🥉 2. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`checkpoint` — Дійшов до прапорця — він стає активним, і після смерті гравець зʼявляється на ньому, а не на старті рівня.

## Непевне
—

## Чернетка картки
```yaml
- room-memory: "🥉 Непідкорена кімната скидається при виході ✍️ — Непідкорена кімната скидається при виході."
```
