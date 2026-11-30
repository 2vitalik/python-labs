---
id: phase-cycle
written: template
kind: new
name_ua: "Цикл фаз гри"
zone: game-logic/waves
games: 7
coin: bronze
coin_seen: {"bronze": 1}
---
# Цикл фаз гри

## Суть
Цикл фаз гри. Один описаний варіант — «Build/Battle з таймерами». Для першої реалізації відтвори дію з останнього прикладу й перевір результат на одному ході.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Коли гра фіксує наступний стан | Build/Battle з таймерами · Цикл фаз «копання за таймером → бій до зачистки» з таймером, що росте від видобутку · Цикл: Рух A ‖ Дія B → Рух B ‖ Дія A → … | `tower-lanes/locks-quest` · `dig-gravity/dome-keeper` · `tactics/battle-isle` |

Для чернетки можна взяти вісь «коли гра фіксує наступний стан».

## Приклади
1. **Lock's Quest** (`tower-lanes/locks-quest`) — Фаза Build — таймер; фаза Battle — відлік, наприкінці якого йде фінальний штурм; пережити відлік (або вбити боса) = перемога дня. [Джерело](<https://en.wikipedia.org/wiki/Lock%27s_Quest>)
2. **Dome Keeper** (`dig-gravity/dome-keeper`) — Цикл фаз «копання за таймером → бій до зачистки» з таймером, що росте від видобутку. [Джерело](<https://store.steampowered.com/app/1637320/Dome_Keeper/>)
3. **Battle Isle** (`tactics/battle-isle`) — Цикл: Рух A ‖ Дія B → Рух B ‖ Дія A → … — дві фази на «хід», обидві сторони діють одночасно в різних фазах. [Джерело](<https://en.wikipedia.org/wiki/Battle_Isle>)
4. **Rampart** (`tower-lanes/rampart`) — Цикл фаз зі своїм вводом і таймером: машина станів гри. [Джерело](<https://en.wikipedia.org/wiki/Rampart_(video_game)>)
5. **Ironclad Tactics** · **Для першого прототипу** (`tower-lanes/ironclad-tactics`) — Поточна фаза ходу (Play/Act/Kill/Move). [Джерело](<https://en.wikipedia.org/wiki/Ironclad_Tactics>)

## Ціна
Запропонована ціна — 🥉. У файлах ігор — 🥉 1. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`enemy-waves` — Вороги йдуть хвилями за розкладом рівня: у кожної хвилі свій склад і пауза перед нею, остання — велика фінальна.

## Непевне
—

## Чернетка картки
```yaml
- phase-cycle: "🥉 Цикл фаз гри ✍️ — Цикл фаз гри."
```
