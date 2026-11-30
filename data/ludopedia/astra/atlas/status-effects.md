---
id: status-effects
written: template
kind: catalog
name_ua: "Статуси зі стеками й тіком"
zone: entities/state
games: 168
coin: bronze
coin_seen: {"wood": 1, "tin": 1, "bronze": 2, "silver": 1}
---
# Статуси зі стеками й тіком

## Суть
Отрута, горіння, заморозка: стан зі стеками — повторне накладання додає стеки, а не лише оновлює таймер; щотіку стан діє за числом стеків (шкода, сповільнення) і спадає (Slay the Spire, роглайки); число стеків видно біля сутності. Простий стан на час — «Тимчасові режими».

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Які властивості беруть для вибору наслідку | паніка, кровотеча, отрута, підпал, оглушення · отрута, травми, сон · засліплення / сум'яття на N ходів | `tactics/xcom` · `roguelike/dungeon-master` · `hidden-deduction/yamainu-no-kan` |

У каталозі слотів немає. Для обговорення можна взяти вісь «які властивості беруть для вибору наслідку».

## Приклади
1. **XCOM: Enemy Unknown / XCOM 2** (`tactics/xcom`) — Паніка, кровотеча, отрута, підпал, оглушення. [Джерело](<https://en.wikipedia.org/wiki/XCOM:_Enemy_Unknown>)
2. **Dungeon Master** (`roguelike/dungeon-master`) — Отрута, травми, сон. [Джерело](<https://en.wikipedia.org/wiki/Dungeon_Master_(video_game)>)
3. **Yamainu no Kan (山犬の勘)** (`hidden-deduction/yamainu-no-kan`) — Засліплення / сум'яття на N ходів. [Джерело](<https://romamaa.itch.io/yamainu-no-kan>)
4. **Wildfrost** (`tower-lanes/wildfrost`) — Система статусів-стаків, що спадають у кінці ходу, з порядком застосування (Block → Shell → HP; Bom/Demonize множать). [Джерело](<https://wildfrostwiki.com/Getting_Started>)
5. **Demonschool** · **Для першого прототипу** (`tactics/demonschool`) — Namako — Defense Down (ціль отримує ×2 шкоди), Burning Fist (опік). [Джерело](<https://en.wikipedia.org/wiki/Demonschool>)

## Ціна
Каталог — 🥉. У файлах ігор — ☘️ 1 · 🌳 1 · 🥉 2 · 🥈 1. Серед оцінок є така сама монетка.

## Сусіди
`temporary-modes` — Бонус чи подія вмикає стан на N тіків, що міняє правило взаємодії: Пакман їсть привидів, танк зі щитом не гине, заморожені вороги стоять.

## Непевне
—
