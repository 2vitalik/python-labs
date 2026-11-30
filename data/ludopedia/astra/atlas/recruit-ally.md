---
id: recruit-ally
written: template
kind: new
name_ua: "Найняти NPC у загін"
zone: entities/interact
games: 7
coin: tin
coin_seen: {"tin": 2}
---
# Найняти NPC у загін

## Суть
Найняти NPC у загін. Задай дві сутності на малому полі й перевір, що після їхньої взаємодії змінилися саме передбачені властивості.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Хто реагує на присутність або дію іншої сутності | Найняти NPC · Обʼєкт поля — розбити → зброя, предмет або особиста річ для вербування · Найняти NPC у загін | `roguelike/one-way-heroics` · `tactics/knights-in-the-nightmare` · `roguelike/dungeon-of-the-endless` |

Для чернетки можна взяти вісь «хто реагує на присутність або дію іншої сутності».

## Приклади
1. **'One Way Heroics (Mystery Chronicle: One Way Heroics)'** (`roguelike/one-way-heroics`) — Діалоги з NPC (найм, торгівля), вибір у подіях. [Джерело](<https://store.steampowered.com/app/266210/One_Way_Heroics/>)
2. **Knights in the Nightmare** (`tactics/knights-in-the-nightmare`) — Обʼєкт поля — розбити → зброя, предмет або особиста річ для вербування. [Джерело](<https://en.wikipedia.org/wiki/Knights_in_the_Nightmare>)
3. **Dungeon of the Endless** (`roguelike/dungeon-of-the-endless`) — Найняти NPC у загін. [Джерело](<https://en.wikipedia.org/wiki/Dungeon_of_the_Endless>)
4. **IVAN (Iter Vehemens ad Necem)** (`roguelike/ivan`) — Найманці · раби — вербуються або купуються; команди загону (I). [Джерело](<https://www.roguebasin.com/index.php/IVAN>)
5. **La Pucelle: Tactics** · **Для першого прототипу** (`tactics/la-pucelle-tactics`) — У петлі є ворог; для блакитного — союзник. [Джерело](<https://en.wikipedia.org/wiki/La_Pucelle:_Tactics>)

## Ціна
Запропонована ціна — 🌳. У файлах ігор — 🌳 2. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`mirror-reflect` — Снаряд чи мʼяч, що влетів у клітину з дзеркалом, повертає на 90° залежно від нахилу дзеркала й летить далі (щити в New Ball Game).

## Непевне
—

## Чернетка картки
```yaml
- recruit-ally: "🌳 Найняти NPC у загін ✍️ — Найняти NPC у загін."
```
