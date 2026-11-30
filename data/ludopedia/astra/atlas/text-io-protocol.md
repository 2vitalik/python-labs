---
id: text-io-protocol
written: template
kind: new
name_ua: "Бот спілкується з суддею рядками stdin/stdout"
zone: entities/interact
games: 11
coin: silver
coin_seen: {"silver": 1}
---
# Бот спілкується з суддею рядками stdin/stdout

## Суть
Бот спілкується з суддею рядками stdin/stdout. Задай дві сутності на малому полі й перевір, що після їхньої взаємодії змінилися саме передбачені властивості.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Який стан і яку дію передають через інтерфейс | Ввід — програма будь-якою мовою: стартові набори (starter packages) з класом стану · Протокол stdin/stdout і локальний рефері для 2–3 ботів · Бот щоходу читає зі stdin усі сутності поля й друкує по команді на кожен свій організм: GROW | `program-robots/ai-challenge-ants` · `program-robots/codingame-great-escape` · `program-robots/codingame-cellularena` |

Для чернетки можна взяти вісь «який стан і яку дію передають через інтерфейс».

## Приклади
1. **Google AI Challenge — Ants** (`program-robots/ai-challenge-ants`) — Ввід — програма будь-якою мовою: стартові набори (starter packages) з класом стану; протокол — текстові рядки в stdin/stdout. [Джерело](<https://www.csee.umbc.edu/news-events/recent-news/post/9649/>)
2. **CodinGame: The Great Escape** (`program-robots/codingame-great-escape`) — Протокол stdin/stdout і локальний рефері для 2–3 ботів. [Джерело](<https://www.codingame.com/multiplayer/bot-programming/great-escape>)
3. **CodinGame: Cellularena (Winter Challenge 2024)** (`program-robots/codingame-cellularena`) — Бот щоходу читає зі stdin усі сутності поля й друкує по команді на кожен свій організм: GROW (виростити орган із наявного), SPORE (вистрілити новий корінь) або WAIT. [Джерело](<https://github.com/CodinGame/WinterChallenge2024-Cellularena>)
4. **CodinGame Summer Challenge 2025: Soak Overflow** (`program-robots/codingame-soak-overflow`) — Бот отримує кількість агентів і рядки agentId x y cooldown splashBombs wetness, потім myAgentCount. [Джерело](<https://github.com/CodinGame/SummerChallenge2025-SoakOverflow>)
5. **CodinGame: Keep Off the Grass (Fall Challenge 2022)** · **Для першого прототипу** (`program-robots/codingame-keep-off-the-grass`) — Суддя шле myMatter oppMatter і width×height рядків по 7 чисел: scrap owner units recycler canBuild canSpawn inRangeOfRecycler. [Джерело](<https://github.com/CodinGame/FallChallenge2022-KeepOffTheGrass>)

## Ціна
Запропонована ціна — 🥈. У файлах ігор — 🥈 1. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`thief` — Ворог-злодій при контакті забирає в гравця предмет з інвентаря — ключ, черевики, золото (Chip's Challenge, Gauntlet).

## Непевне
—

## Чернетка картки
```yaml
- text-io-protocol: "🥈 Бот спілкується з суддею рядками stdin/stdout ✍️ — Бот спілкується з суддею рядками stdin/stdout."
```
