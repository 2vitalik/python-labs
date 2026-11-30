---
id: new-game-plus
written: template
kind: new
name_ua: "Нова гра зі збереженим прогресом"
zone: levels/progression
games: 8
coin: wood
coin_seen: {"wood": 3}
---
# Нова гра зі збереженим прогресом

## Суть
Нова гра зі збереженим прогресом. Один описаний варіант — «Перенесення частини прогресу в нове проходження». Збережи умову переходу та дані, що переходять у наступний етап. Перевір стан на останньому ході одного етапу й першому ході наступного.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Що відкриває або блокує доступ до частини світу | Нова гра зі збереженим прогресом · Start+ — «unlockable challenge mode» після проходження (new-game-plus) · Перенесення частини прогресу в нове проходження | `tactics/steamworld-heist` · `roguelike/myth-bearer` · `build-sim/hot-springs-story` |

Для чернетки можна взяти вісь «що відкриває або блокує доступ до частини світу».

## Приклади
1. **SteamWorld Heist** (`tactics/steamworld-heist`) — Difficulty-presets — можна міняти між місіями; +feature:new-game-plus — після проходження, зберігає капелюхи й досвід. [Джерело](<https://en.wikipedia.org/wiki/SteamWorld_Heist>)
2. **Myth Bearer** (`roguelike/myth-bearer`) — Start+ — «unlockable challenge mode» після проходження (new-game-plus); у ньому гравці доходять до рівня 78. [Джерело](<https://store.steampowered.com/app/1453450/Myth_Bearer/>)
3. **Hot Springs Story** (`build-sim/hot-springs-story`) — Перенесення частини прогресу в нове проходження. [Джерело](<https://www.pocketgamer.com/articles/027950/r/>)
4. **Defender's Quest: Valley of the Forgotten** (`tower-lanes/defenders-quest`) — Друге проходження з новим контентом. [Джерело](<https://store.steampowered.com/app/218410/Defenders_Quest_Valley_of_the_Forgotten_DX_edition/>)
5. **Bahamut Lagoon** · **Для першого прототипу** (`tactics/bahamut-lagoon`) — Прогресія поза полем. [Джерело](<https://en.wikipedia.org/wiki/Bahamut_Lagoon>)

## Ціна
Запропонована ціна — ☘️. У файлах ігор — ☘️ 3. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`story-chapters` — Сюжетні глави відкриваються прогресом.

## Непевне
—

## Чернетка картки
```yaml
- new-game-plus: "☘️ Нова гра зі збереженим прогресом ✍️ — Прогресія поза полем."
```
