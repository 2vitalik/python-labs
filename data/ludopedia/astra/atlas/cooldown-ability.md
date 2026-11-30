---
id: cooldown-ability
written: template
kind: new
name_ua: "Здібність з перезарядкою"
zone: entities/state
games: 9
coin: tin
coin_seen: {"tin": 1}
---
# Здібність з перезарядкою

## Суть
Здібність з перезарядкою. Запиши початкове значення властивості й подію, після якої воно змінюється. Для перевірки порівняй стан сутності до і після цієї події.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Скільки часу минає до спрацьовування | Здібність з перезарядкою · Модифікатори кулдауну Haste/Slow/Freeze/Charge з тривалістю і випадковою ціллю · Cooldown минув | `tactics/hoplite` · `tower-lanes/the-bazaar` · `dig-gravity/gem-worlds` |

Для чернетки можна взяти вісь «скільки часу минає до спрацьовування».

## Приклади
1. **Hoplite** (`tactics/hoplite`) — Здібність з перезарядкою. [Джерело](<https://en.wikipedia.org/wiki/Hoplite_(video_game)>)
2. **The Bazaar** (`tower-lanes/the-bazaar`) — Модифікатори кулдауну Haste/Slow/Freeze/Charge з тривалістю і випадковою ціллю. [Джерело](<https://loadlastsave.substack.com/p/the-bazaar-review>)
3. **Gem Worlds** (`dig-gravity/gem-worlds`) — Cooldown минув. [Джерело](<https://store.steampowered.com/app/1858760/Gem_Worlds/>)
4. **Mario + Rabbids Kingdom Battle** (`tactics/mario-rabbids-kingdom-battle`) — Здібність перезарядилась. [Джерело](<https://www.mariowiki.com/Mario_%2B_Rabbids_Kingdom_Battle>)
5. **Sunderfolk** · **Для першого прототипу** (`tactics/sunderfolk`) — Ультимейт з кулдауном і правилом «один на раунд на всю партію». [Джерело](<https://dreamhaven.com/sunderfolk/beginners-guide>)

## Ціна
Запропонована ціна — 🌳. У файлах ігор — 🌳 1. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`ability-gating` — Здібність відкриває тип клітин.

## Непевне
—

## Чернетка картки
```yaml
- cooldown-ability: "🌳 Здібність з перезарядкою ✍️ — Здібність з перезарядкою."
```
