---
id: hold-all-switches
written: template
kind: new
name_ua: "Усі перемикачі одночасно"
zone: entities/interact
games: 6
coin: tin
coin_seen: {"tin": 1}
---
# Усі перемикачі одночасно

## Суть
Усі перемикачі одночасно. Один описаний варіант — «вихід відчинений, лише коли всі кнопки ввімкнені». Задай дві сутності на малому полі й перевір, що після їхньої взаємодії змінилися саме передбачені властивості.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Які об’єкти повинні одночасно зайняти позиції | вихід відчинений, лише коли всі кнопки ввімкнені · Усі перемикачі одночасно · Перемога «усі кнопки натиснуті одночасно» | `push-slide/katti` · `thinky/void-stranger` · `grid-platformer/clony` |

Для чернетки можна взяти вісь «які об’єкти повинні одночасно зайняти позиції».

## Приклади
1. **Katti** (`push-slide/katti`) — Вихід відчинений, лише коли всі кнопки ввімкнені. [Джерело](<https://kultisti.itch.io/katti>)
2. **Void Stranger** (`thinky/void-stranger`) — Перемикачі «всі натиснуті одночасно» + вороги як тягар на кнопці. [Джерело](<https://store.steampowered.com/app/2121980/Void_Stranger/>)
3. **CLONY** (`grid-platformer/clony`) — Перемога «усі кнопки натиснуті одночасно». [Джерело](<https://store.steampowered.com/app/2953590/CLONY/>)
4. **Heroes of Sokoban** (`thinky/heroes-of-sokoban`) — Двері, відчинені лише поки натиснуті всі кнопки кольору (перерахунок щоходу в late). [Джерело](<https://emanueleferonato.com/2026/11/06/porting-a-puzzlescript-game-to-the-commodore-64-heroes-of-sokoban-in-c-with-oscar64/>)
5. **RPG dungeon puzzle rooms (Pokémon, Zelda, Golden Sun, Lufia II)** · **Для першого прототипу** (`push-slide/rpg-dungeon-puzzle-rooms`) — Кристал-перемикач і два кольори барʼєрів (глобальний стан на кімнату). [Джерело](<https://en.wikipedia.org/wiki/Lufia_II:_Rise_of_the_Sinistrals>)

## Ціна
Запропонована ціна — 🌳. У файлах ігор — 🌳 1. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`swap-on-contact` — Сутність, що заходить на клітину іншої, не впирається, а міняється з нею місцями (SWAP у Baba Is You, скарабей у Khet).

## Непевне
—

## Чернетка картки
```yaml
- hold-all-switches: "🌳 Усі перемикачі одночасно ✍️ — Усі перемикачі одночасно."
```
