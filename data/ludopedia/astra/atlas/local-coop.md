---
id: local-coop
written: template
kind: new
name_ua: "Двоє на одному екрані/спліті"
zone: game-logic/opponent
games: 17
coin: bronze
coin_seen: {"bronze": 2}
---
# Двоє на одному екрані/спліті

## Суть
Двоє на одному екрані/спліті. Один описаний варіант — «Двоє на одному полі одночасно». Визнач, які дії може подати кожен учасник і в якій черзі їх застосовують до спільної позиції.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Як гравці передають або узгоджують свої ходи | Двоє на одному екрані/спліті · Двоє на одному полі одночасно · Mode-coop — локальний кооп на двох, спільний екран; Remote Play Together | `thinky/toodee-and-topdee` · `maze-arcade/battle-city` · `push-slide/double-trip` |

Для чернетки можна взяти вісь «як гравці передають або узгоджують свої ходи».

## Приклади
1. **Toodee and Topdee** (`thinky/toodee-and-topdee`) — Двоє на одному екрані/спліті. [Джерело](<https://store.steampowered.com/app/1303950/Toodee_and_Topdee/>)
2. **Battle City (Танчики) і Tank Battalion** (`maze-arcade/battle-city`) — Одночасно на полі ≤ 4 ворожих танки (у грі на двох — ≤ 6); решта — у резерві, показаному іконками на панелі. [Джерело](<https://en.wikipedia.org/wiki/Battle_City>)
3. **Double Trip** (`push-slide/double-trip`) — Mode-coop — локальний кооп на двох, спільний екран; Remote Play Together. [Джерело](<https://store.steampowered.com/app/3414480/Double_Trip/>)
4. **Mario + Rabbids Kingdom Battle** (`tactics/mario-rabbids-kingdom-battle`) — Mode-coop (локальний, двоє гравців по 2 героя, окремі арени) · versus (оновлення: 3 дії на всіх трьох героїв). [Джерело](<https://www.mariowiki.com/Mario_%2B_Rabbids_Kingdom_Battle>)
5. **Schnappt Hubi!** · **Для першого прототипу** (`hidden-deduction/schnappt-hubi`) — Гравці радяться (кооператив): хто куди йде, хто стає з іншого боку дверей. [Джерело](<https://de.wikipedia.org/wiki/Schnappt_Hubi!>)

## Ціна
Запропонована ціна — 🥉. У файлах ігор — 🥉 2. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`shared-field-coop` — Двоє гравців на одному ширшому полі.

## Непевне
—

## Чернетка картки
```yaml
- local-coop: "🥉 Двоє на одному екрані/спліті ✍️ — Двоє на одному екрані/спліті."
```
