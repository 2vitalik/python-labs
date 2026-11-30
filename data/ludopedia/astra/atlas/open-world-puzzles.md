---
id: open-world-puzzles
written: template
kind: new
name_ua: "Пазли розкидані у відкритому світі"
zone: levels/progression
games: 18
coin: tin
coin_seen: {"tin": 1, "bronze": 1, "silver": 1}
---
# Пазли розкидані у відкритому світі

## Суть
Пазли розкидані у відкритому світі. Один описаний варіант — «Відкритий світ пазлів замість списку рівнів». Збережи умову переходу та дані, що переходять у наступний етап. Перевір стан на останньому ході одного етапу й першому ході наступного.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Що відкриває або блокує доступ до частини світу | Відкритий світ пазлів замість списку рівнів · є з A Monster's Expedition · World-map з плінтами, «mastery»-фінали, collectibles | `thinky/a-monsters-expedition` · `push-slide/a-monsters-snowball` · `pencil-logic/the-artisan-of-glimmith` |

Для чернетки можна взяти вісь «що відкриває або блокує доступ до частини світу».

## Приклади
1. **A Monster's Expedition** (`thinky/a-monsters-expedition`) — Відкритий світ пазлів замість списку рівнів. [Джерело](<https://en.wikipedia.org/wiki/A_Monster%27s_Expedition>)
2. **A Monster's Snowball** (`push-slide/a-monsters-snowball`) — Замість рівнів — одна велика відкрита мапа, натхненна A Monster's Expedition: острови-пазли, до яких повертаєшся, і фінальний найбільший острів. [Джерело](<https://competor.itch.io/a-monsters-snowball>)
3. **The Artisan of Glimmith** (`pencil-logic/the-artisan-of-glimmith`) — World-map з плінтами, «mastery»-фінали, collectibles — приховані пазли (острів під Glimmith Overlook), Vidimus-плінти в кінці гри. [Джерело](<https://store.steampowered.com/app/4160210/The_Artisan_of_Glimmith/>)
4. **Full Bore** (`dig-gravity/full-bore`) — Відкритий світ без єдиного шляху: кілька областей паралельно, більшість пазлів можна пропустити; нових здібностей по ходу нема. [Джерело](<https://games.jayisgames.com/review/full-bore.php>)
5. **Hermit's New Home** · **Для першого прототипу** (`push-slide/hermits-new-home`) — Чекпойнти-плитки на карті замість рівнів: continue з титулу. [Джерело](<https://bnhw.itch.io/hermit-the-crab>)

## Ціна
Запропонована ціна — 🌳. У файлах ігор — 🌳 1 · 🥉 1 · 🥈 1. Серед оцінок є така сама монетка. Для порівняння варто однаково зафіксувати параметр «що відкриває або блокує доступ до частини світу».

## Сусіди
`world-map` — Рівні складаються в граф (світи, гілки): пройдений відкриває сусідні, порядок можна обирати.

## Непевне
—

## Чернетка картки
```yaml
- open-world-puzzles: "🌳 Пазли розкидані у відкритому світі ✍️ — Одна карта замість рівнів."
```
