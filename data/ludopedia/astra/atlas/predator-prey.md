---
id: predator-prey
written: template
kind: new
name_ua: "Хижак і жертва на сітці"
zone: entities/interact
games: 5
coin: tin
coin_seen: {"tin": 2}
---
# Хижак і жертва на сітці

## Суть
Хижак і жертва на сітці. Один описаний варіант — «Хижак мусить зʼїсти здобич». Задай дві сутності на малому полі й перевір, що після їхньої взаємодії змінилися саме передбачені властивості.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Хто реагує на присутність або дію іншої сутності | Хижак мусить зʼїсти здобич · Хижак і жертва на falling-sand сітці: енергія, розмноження, голод · Харчовий ланцюг мох → личинка → ящір, де хижак забирає поживу здобичі | `build-sim/viva-pinata` · `dig-gravity/grain` · `tower-lanes/what-did-i-do-to-deserve-this` |

Для чернетки можна взяти вісь «хто реагує на присутність або дію іншої сутності».

## Приклади
1. **Viva Piñata** (`build-sim/viva-pinata`) — Вимога хижака — зʼїсти здобич. [Джерело](<https://en.wikipedia.org/wiki/Viva_Pi%C3%B1ata_(video_game)>)
2. **Grain** (`dig-gravity/grain`) — Хижак і жертва на falling-sand сітці: енергія, розмноження, голод. [Джерело](<https://frizzle3.itch.io/grain>)
3. **What Did I Do to Deserve This, My Lord?** (`tower-lanes/what-did-i-do-to-deserve-this`) — Харчовий ланцюг мох → личинка → ящір, де хижак забирає поживу здобичі. [Джерело](<https://en.wikipedia.org/wiki/What_Did_I_Do_to_Deserve_This,_My_Lord%3F>)
4. **Dino Sort** (`push-slide/dino-sort`) — Компсогнат — «try to avoid predators, or hide by cycad patches.» — нема сусіда-хижака або є саговник. [Джерело](<https://adamatomic.itch.io/dino-sort>)
5. **Wa-Tor (Ва-Тор)** · **Для першого прототипу** (`build-sim/wa-tor`) — Хижак і жертва на сітці. [Джерело](<http://www.leinweb.com/snackbar/wator/>)

## Ціна
Запропонована ціна — 🌳. У файлах ігор — 🌳 2. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`adjacency-buff` — Величина бонусу залежить від сусідніх сутностей.

## Непевне
—

## Чернетка картки
```yaml
- predator-prey: "🌳 Хижак і жертва на сітці ✍️ — Хижак і жертва на сітці."
```
