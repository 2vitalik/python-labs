---
id: call-wave-early
written: template
kind: new
name_ua: "Хвиля раніше за бонус"
zone: game-logic/waves
games: 8
coin: wood
coin_seen: {"wood": 2}
---
# Хвиля раніше за бонус

## Суть
Хвиля раніше за бонус. Один описаний варіант — «Виклик хвилі раніше за бонус». Для першої реалізації відтвори дію з останнього прикладу й перевір результат на одному ході.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Що запускає чергову хвилю або зміну темпу | Виклик хвилі раніше за бонус · Pause, швидкий виклик хвиль (+call-wave-early) · Хвиля раніше за бонус | `tower-lanes/dungeon-warfare` · `tower-lanes/desktop-tower-defense` · `tower-lanes/fieldrunners` |

Для чернетки можна взяти вісь «що запускає чергову хвилю або зміну темпу».

## Приклади
1. **Dungeon Warfare** (`tower-lanes/dungeon-warfare`) — Виклик хвилі раніше: ризик ↔ нагорода (wrath у DW3). [Джерело](<https://store.steampowered.com/app/355980>)
2. **Desktop Tower Defense** (`tower-lanes/desktop-tower-defense`) — Pause, швидкий виклик хвиль (+call-wave-early). [Джерело](<https://en.wikipedia.org/wiki/Desktop_Tower_Defense>)
3. **Fieldrunners** (`tower-lanes/fieldrunners`) — Хвиля раніше за бонус. [Джерело](<https://en.wikipedia.org/wiki/Fieldrunners>)
4. **GemCraft** (`tower-lanes/gemcraft`) — Real-time з паузою й прискоренням; хвилі йдуть каменями хвиль (wave stones) за таймером або раніше за кліком. [Джерело](<https://store.steampowered.com/app/296490/GemCraft_Chasing_Shadows/>)
5. **Defender's Quest: Valley of the Forgotten** · **Для першого прототипу** (`tower-lanes/defenders-quest`) — Хвилі видно наперед списком (тип, кількість, рівень); наступну можна викликати раніше кнопкою «Send NEXT». [Джерело](<https://store.steampowered.com/app/218410/Defenders_Quest_Valley_of_the_Forgotten_DX_edition/>)

## Ціна
Запропонована ціна — ☘️. У файлах ігор — ☘️ 2. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`enemy-waves` — Вороги йдуть хвилями за розкладом рівня: у кожної хвилі свій склад і пауза перед нею, остання — велика фінальна.

## Непевне
—

## Чернетка картки
```yaml
- call-wave-early: "☘️ Хвиля раніше за бонус ✍️ — Хвиля раніше за бонус."
```
