---
id: solitaire-minigame
written: template
kind: new
name_ua: "Окрема мінігра-пасьянс"
zone: entities/interact
games: 5
coin: bronze
coin_seen: {"bronze": 1}
---
# Окрема мінігра-пасьянс

## Суть
Окрема мінігра-пасьянс. Задай дві сутності на малому полі й перевір, що після їхньої взаємодії змінилися саме передбачені властивості.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Яка подія запускає окрему гру | В окремому вікні відкривається Pachi-Sol — поєднання пасьянсу й пачинко з трьома варіантами гри. · як в Opus Magnum · Міні-ігри як окремі вікна: ПАСЬЯНС | `program-robots/kaizen-a-factory-story` · `program-robots/molek-syntez` · `program-robots/exapunks` |

Для чернетки можна взяти вісь «яка подія запускає окрему гру».

## Приклади
1. **Kaizen: A Factory Story** (`program-robots/kaizen-a-factory-story`) — В окремому вікні відкривається Pachi-Sol — поєднання пасьянсу й пачинко з трьома варіантами гри. [Джерело](<https://en.wikipedia.org/wiki/Kaizen:_A_Factory_Story>)
2. **MOLEK-SYNTEZ** (`program-robots/molek-syntez`) — Пасьянс з чит-ходом; achievements, cloud-save. [Джерело](<https://www.zachtronics.com/molek-syntez/>)
3. **EXAPUNKS** (`program-robots/exapunks`) — Міні-ігри як окремі вікна: ПАСЬЯНС (пасьянс), HACK\*MATCH (match-гра на консолі Sawayama WonderDisc), TEC Redshift (кишенькова консоль для власних ігор). [Джерело](<https://en.wikipedia.org/wiki/Exapunks>)
4. **U.V.S. Nirmana** (`program-robots/uvs-nirmana`) — Пасьянс Eternal Solitaire з лічильником перемог і рекордом. [Джерело](<https://store.steampowered.com/app/2536720/UVS_Nirmana/>)
5. **Opus Magnum** · **Для першого прототипу** (`program-robots/opus-magnum`) — Пасьянс Sigmar's Garden (кожна роздача розвʼязна); DLC De Re Metallica (2026). [Джерело](<https://en.wikipedia.org/wiki/Opus_Magnum_(video_game)>)

## Ціна
Запропонована ціна — 🥉. У файлах ігор — 🥉 1. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`thief` — Ворог-злодій при контакті забирає в гравця предмет з інвентаря — ключ, черевики, золото (Chip's Challenge, Gauntlet).

## Непевне
—

## Чернетка картки
```yaml
- solitaire-minigame: "🥉 Окрема мінігра-пасьянс ✍️ — Окрема мінігра-пасьянс."
```
