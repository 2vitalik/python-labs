---
id: inventory
written: template
kind: catalog
name_ua: "Інвентар"
zone: entities/state
games: 103
coin: bronze
coin_seen: {}
---
# Інвентар

## Суть
Сутність носить підібрані предмети щонайменше двох видів: вони зберігаються, видно, скільки чого є (досить рядка на панелі стану), і витрачаються. Ліміт — параметр «Місткість»; застосування клавішею — «Застосування предмета», окремий екран — «Вікно інвентаря», один ключ до своїх дверей — частина «Ключ і двері».

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Що може нести гравець і де залишити | Character-sheet · пул кубиків · кошики й карти в руці | `roguelike/dungeon-master` · `tactics/dungeon-dice-monsters` · `board-digital/the-isle-of-cats` |

У каталозі слотів немає. Для обговорення можна взяти вісь «що може нести гравець і де залишити». Серед тегів є кандидати у слоти: «Предмети-фігури в сітці інвентаря» (6). [Повний перелік і частоти](../01-tail.md).

## Приклади
1. **Dungeon Master** (`roguelike/dungeon-master`) — Character-sheet (inventory-window): «лялька» чемпіона, рюкзак 17, сагайдак, око/рот, атрибути, навички. [Джерело](<https://en.wikipedia.org/wiki/Dungeon_Master_(video_game)>)
2. **Yu-Gi-Oh! Dungeon Dice Monsters** (`tactics/dungeon-dice-monsters`) — Пул кубиків: настільний стартовий набір — 12 кубиків і 6 монстрів (базова гра); фан-правила й розширена гра — пул 15, 10 монстрів/предметів, макс. 3 кубики 4-го рівня. [Джерело](<https://en.wikipedia.org/wiki/Dungeon_Dice_Monsters>)
3. **The Isle of Cats** (`board-digital/the-isle-of-cats`) — Щодня: рибу (валюту) витрачаєш на карти з драфту — рятувальні (швидкість і кошики), уроки (таємні й публічні цілі), скарби, Oshax — а потім по черзі купуєш котів з двох полів (ближче — дешевше). [Джерело](<https://www.ultraboardgames.com/the-isle-of-cats/game-rules.php>)
4. **Escape from Tarkov (inventory)** (`build-sim/tarkov-inventory`) — Предмет у певній зоні інвентаря; тут — у захищеному контейнері/спецслоті, тому не губиться. [Джерело](<https://en.wikipedia.org/wiki/Escape_from_Tarkov>)
5. **Montezuma's Revenge** · **Для першого прототипу** (`grid-platformer/montezumas-revenge`) — Інвентар заповнено, предмет не береться (Montezuma, роглайки). [Джерело](<https://en.wikipedia.org/wiki/Montezuma%27s_Revenge_(video_game)>)

## Ціна
Каталог — 🥉. Окремої оцінки, однозначно прив’язаної до цієї механіки, у вибірці не знайдено.

## Сусіди
`key-and-door` — Зачинені двері пропускають лише того, хто має ключ: з ключем відчиняються, без нього — стіна.

## Непевне
—
