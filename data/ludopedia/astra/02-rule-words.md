# Слова для правил і ролей

Шапка і секція «Пропозиції до словників» об’єднані за грою. Підписи з аргументами збережено серед початкових форм. Однакові назви в різних полях правила мають окремі значення.

| Тип | Вихідних форм | Кластерів | Є в коді або словнику | Нових у ≥3 іграх |
|---|---:|---:|---:|---:|
| trigger | 762 | 586 | 39 | 80 |
| cond | 1614 | 1186 | 24 | 146 |
| effect | 1785 | 1274 | 69 | 217 |
| role | 329 | 329 | 18 | 60 |

## Коли відбувається подія

| Слово | Як вжито | Ігор | Де описано | Приклад |
|---|---|---:|---|---|
| `input` | Гравець зробив дію. | 86 | код | [`thinky/lok-digital`](../games/thinky/lok-digital.md) |
| `pattern` | На полі склався шаблон. | 45 | код | [`connect-rotate/trax`](../games/connect-rotate/trax.md) |
| `attacked` | Сутність стає ціллю атаки. | 39 | пропозиція | [`tactics/battle-brothers`](../games/tactics/battle-brothers.md) |
| `land` | Сутність завершує політ або падіння на клітині. | 39 | пропозиція | [`maze-arcade/motos`](../games/maze-arcade/motos.md) |
| `round-end` | Раунд завершується після передбачених правилами дій. | 33 | пропозиція | [`tower-lanes/mechabellum`](../games/tower-lanes/mechabellum.md) |
| `enter` | А стає на клітину Б. | 28 | код | [`build-sim/openttd-rails`](../games/build-sim/openttd-rails.md) |
| `deck-empty` | У колоді закінчуються карти. | 27 | пропозиція | [`connect-rotate/saboteur`](../games/connect-rotate/saboteur.md) |
| `counter` | Лічильник досяг. | 24 | код | [`falling-match/puzzle-and-dragons`](../games/falling-match/puzzle-and-dragons.md) |
| `card-played` | Карту розіграно. | 20 | пропозиція | [`tower-lanes/cross-blitz`](../games/tower-lanes/cross-blitz.md) |
| `beam-hit` | Промінь досягає цілі. | 19 | пропозиція | [`connect-rotate/electric-box`](../games/connect-rotate/electric-box.md) |
| `exec` | Виконується чергова команда програми. | 18 | пропозиція | [`program-robots/the-farmer-was-replaced`](../games/program-robots/the-farmer-was-replaced.md) |
| `phase-start` | Почалась фаза тіку. | 16 | код | [`tower-lanes/emberward`](../games/tower-lanes/emberward.md) |
| `round-start` | Починається новий раунд. | 15 | пропозиція | [`tactics/tactics-ogre`](../games/tactics/tactics-ogre.md) |
| `timeout` | Час, відведений для дії або відповіді, вичерпано. | 15 | пропозиція | [`program-robots/codingame-hypersonic`](../games/program-robots/codingame-hypersonic.md) |
| `all-constraints-met` | Усі обмеження виконано (пазл). | 13 | код | [`connect-rotate/flow-free`](../games/connect-rotate/flow-free.md) |
| `turn-end` | Кінець ходу сторони. | 13 | код | [`tactics/archon`](../games/tactics/archon.md) |
| `after` | Одразу після іншого ефекту (каскад). | 12 | словник | [`thinky/snakebird`](../games/thinky/snakebird.md) |
| `day-start` | (новий: початок дня). | 12 | пропозиція | [`build-sim/loop-hero`](../games/build-sim/loop-hero.md) |
| `enemy-moved` | Ворог закінчив крок. | 12 | пропозиція | [`tower-lanes/wordefense`](../games/tower-lanes/wordefense.md) |
| `settled` | Поле осіло після падінь. | 12 | код | [`falling-match/dr-mario`](../games/falling-match/dr-mario.md) |
| `signal` | У мережі змінилось значення. | 12 | пропозиція | [`program-robots/hard-chip`](../games/program-robots/hard-chip.md) |
| `revealed` | Прихований елемент щойно відкрито. | 11 | пропозиція | [`roguelike/nethack`](../games/roguelike/nethack.md) |
| `tick` | Кожен тік. | 11 | код | [`build-sim/oxygen-not-included-cells`](../games/build-sim/oxygen-not-included-cells.md) |
| `placed` | Тайл щойно покладено (підрахунок одразу). | 10 | пропозиція | [`board-digital/castles-of-mad-king-ludwig`](../games/board-digital/castles-of-mad-king-ludwig.md) |
| `board-full` | Заповнено останню вільну клітину поля. | 9 | пропозиція | [`board-digital/nmbr-9`](../games/board-digital/nmbr-9.md) |
| `repetition` | Позиція повторилася під час партії. | 9 | пропозиція | [`chess-abstract/xiangqi`](../games/chess-abstract/xiangqi.md) |
| `sighted` | (блип у полі зору → розкриття). | 9 | пропозиція | [`tactics/heroquest-space-hulk`](../games/tactics/heroquest-space-hulk.md) |
| `timer` | Кожні N тіків. | 9 | код | [`maze-arcade/wizard-of-wor`](../games/maze-arcade/wizard-of-wor.md) |
| `adjacent` | А поруч із Б. | 8 | код | [`build-sim/luck-be-a-landlord`](../games/build-sim/luck-be-a-landlord.md) |
| `bump` | Удар знизу стрибком. | 8 | пропозиція | [`grid-platformer/blocks-that-matter`](../games/grid-platformer/blocks-that-matter.md) |
| `path-changed` | Змінилась прохідність поля (поставили/продали вежу). | 8 | пропозиція | [`tower-lanes/fieldrunners`](../games/tower-lanes/fieldrunners.md) |
| `program-end` | Виконання програми завершилося. | 8 | пропозиція | [`program-robots/7-billion-humans`](../games/program-robots/7-billion-humans.md) |
| `reach` | А досяг місця. | 8 | код | [`tower-lanes/gemcraft`](../games/tower-lanes/gemcraft.md) |
| `spotted` | Прибулець уперше в полі зору. | 8 | пропозиція | [`tactics/ufo-enemy-unknown`](../games/tactics/ufo-enemy-unknown.md) |
| `blocked` | А вперся в перешкоду. | 7 | код | [`push-slide/ricochet-robots`](../games/push-slide/ricochet-robots.md) |

## Що перевіряє умова

| Слово | Як вжито | Ігор | Де описано | Приклад |
|---|---|---:|---|---|
| `free` | Клітина вільна. | 37 | код | [`thinky/bonfire-peaks`](../games/thinky/bonfire-peaks.md) |
| `same` | А і Б однакові за…. | 29 | код | [`build-sim/oxygen-not-included-cells`](../games/build-sim/oxygen-not-included-cells.md) |
| `state` | А у стані. | 27 | код | [`dig-gravity/repton`](../games/dig-gravity/repton.md) |
| `has` | У А є предмет. | 24 | код | [`push-slide/adventures-of-lolo`](../games/push-slide/adventures-of-lolo.md) |
| `count-in` | Підрахунок елементів у заданій множині або області. | 22 | пропозиція | [`pencil-logic/magnets`](../games/pencil-logic/magnets.md) |
| `connected` | Множина звʼязна. | 21 | код | [`pencil-logic/masyu`](../games/pencil-logic/masyu.md) |
| `crosses` | Перевірка перетину з іншим елементом. | 21 | пропозиція | [`pencil-logic/hashiwokakero`](../games/pencil-logic/hashiwokakero.md) |
| `in-zone` | Чи належить позиція до заданої області. | 20 | пропозиція | [`tower-lanes/clash-royale`](../games/tower-lanes/clash-royale.md) |
| `powered` | Є заряд батареї. | 19 | пропозиція | [`board-digital/galaxy-trucker`](../games/board-digital/galaxy-trucker.md) |
| `facing` | А дивиться у напрямку. | 16 | код | [`dig-gravity/xor`](../games/dig-gravity/xor.md) |
| `fits` | Фігура вміщується. | 16 | код | [`board-digital/sagrada`](../games/board-digital/sagrada.md) |
| `supported` | ⏳ — є опора знизу. | 15 | пропозиція | [`dig-gravity/mr-driller`](../games/dig-gravity/mr-driller.md) |
| `adjacent-count` | Кількість сусідів виду. | 14 | код | [`program-robots/advent-of-code-grids`](../games/program-robots/advent-of-code-grids.md) |
| `enclosed` | Область повністю обведена межами. | 13 | пропозиція | [`board-digital/agricola-farm-grid`](../games/board-digital/agricola-farm-grid.md) |
| `in-range` | Б у радіусі від А. | 13 | код | [`maze-arcade/wizard-of-wor`](../games/maze-arcade/wizard-of-wor.md) |
| `afford` | Вистачає срібла. | 12 | пропозиція | [`board-digital/the-castles-of-burgundy`](../games/board-digital/the-castles-of-burgundy.md) |
| `cell` | Клітина (попереду / під / ціль) має тип. | 12 | словник | [`build-sim/mindustry`](../games/build-sim/mindustry.md) |
| `height-diff` | Різниця висот атакувальника і цілі. | 12 | пропозиція | [`tactics/tactics-ogre`](../games/tactics/tactics-ogre.md) |
| `count` | Кількість сутностей на полі. | 11 | код | [`dig-gravity/dig-dug`](../games/dig-gravity/dig-dug.md) |
| `degree` | Скільки зайнятих ребер сходяться у вершині. | 11 | пропозиція | [`pencil-logic/pencils`](../games/pencil-logic/pencils.md) |
| `duplicate-in-line` | Чи трапляється те саме значення в одному ряду або стовпці двічі. | 11 | пропозиція | [`pencil-logic/str8ts`](../games/pencil-logic/str8ts.md) |
| `edge-match` | Край тайла збігається з сусіднім (двері до дверей). | 11 | пропозиція | [`board-digital/castles-of-mad-king-ludwig`](../games/board-digital/castles-of-mad-king-ludwig.md) |
| `from-behind` | Удар з боку чи ззаду (коп). | 11 | пропозиція | [`push-slide/slayaway-camp`](../games/push-slide/slayaway-camp.md) |
| `path-exists` | Існує шлях. | 11 | код | [`build-sim/openttd-rails`](../games/build-sim/openttd-rails.md) |
| `visible` | Точка видна стороні. | 11 | пропозиція | [`hidden-deduction/phantom-go`](../games/hidden-deduction/phantom-go.md) |
| `can-capture` | У фігури є доступне взяття (Lasca, ZÈRTZ). | 10 | пропозиція | [`chess-abstract/zertz`](../games/chess-abstract/zertz.md) |
| `in-dictionary` | Чи є зібрана послідовність літер у словнику. | 10 | пропозиція | [`thinky/lok-digital`](../games/thinky/lok-digital.md) |
| `occupied` | У клітині сутність. | 10 | код | [`build-sim/openttd-rails`](../games/build-sim/openttd-rails.md) |
| `region-has` | Чи є в області сутність виду. | 10 | пропозиція | [`maze-arcade/xonix`](../games/maze-arcade/xonix.md) |
| `cooldown-ready` | Здібність готова. | 9 | пропозиція | [`tactics/auro`](../games/tactics/auro.md) |
| `line-of-sight` | А бачить Б. | 9 | код | [`maze-arcade/gauntlet`](../games/maze-arcade/gauntlet.md) |
| `lit` | Клітина освітлена. | 9 | пропозиція | [`roguelike/brogue`](../games/roguelike/brogue.md) |
| `path-adjacent8` | Автор пропонує слово «path-adjacent8». Значення потребує звіряння з правилом у файлі гри. | 9 | пропозиція | [`word-number/puzzlejuice`](../games/word-number/puzzlejuice.md) |
| `wall-between` | Чи розділяє дві позиції стіна. | 9 | пропозиція | [`hidden-deduction/labyrinth-paper-and-pencil`](../games/hidden-deduction/labyrinth-paper-and-pencil.md) |
| `adjacent` | Клітина по ребру поруч із сутністю виду (призов біля стіни). | 8 | пропозиція | [`tactics/summoner-wars`](../games/tactics/summoner-wars.md) |

## Що змінює дія

| Слово | Як вжито | Ігор | Де описано | Приклад |
|---|---|---:|---|---|
| `draw-card` | Взяти одну або кілька карт із колоди. | 75 | пропозиція | [`hidden-deduction/top-secret-spies`](../games/hidden-deduction/top-secret-spies.md) |
| `discard` | Перемістити вибрану карту або карти до скидання. | 58 | пропозиція | [`roguelike/pawnbarian`](../games/roguelike/pawnbarian.md) |
| `place` | Ставить із запасу на поле. | 47 | код | [`program-robots/kara`](../games/program-robots/kara.md) |
| `roll-dice` | Кинути кубики й передати результат наступному правилу. | 45 | пропозиція | [`tactics/mage-wars`](../games/tactics/mage-wars.md) |
| `set-state` | Увімкнути стан. | 36 | код | [`grid-platformer/wrecking-crew`](../games/grid-platformer/wrecking-crew.md) |
| `sell` | Продати за частку ціни. | 35 | пропозиція | [`tower-lanes/the-bazaar`](../games/tower-lanes/the-bazaar.md) |
| `move` | Рухається на 1. | 33 | код | [`thinky/patricks-parabox`](../games/thinky/patricks-parabox.md) |
| `knockback` | Відкинути на N клітин. | 32 | пропозиція | [`tactics/inkulinati`](../games/tactics/inkulinati.md) |
| `set-cell` | Клітина стає іншою. | 30 | код | [`push-slide/kwirk`](../games/push-slide/kwirk.md) |
| `fall` | Падає. | 29 | код | [`push-slide/rpg-dungeon-puzzle-rooms`](../games/push-slide/rpg-dungeon-puzzle-rooms.md) |
| `upgrade` | Змінити параметри дії. | 25 | пропозиція | [`roguelike/rift-wizard`](../games/roguelike/rift-wizard.md) |
| `jump` | Стрибок на N клітин. | 23 | пропозиція | [`grid-platformer/kings-valley-2`](../games/grid-platformer/kings-valley-2.md) |
| `rotate` | Повертається. | 23 | код | [`build-sim/cell-machine`](../games/build-sim/cell-machine.md) |
| `draw` | Нічия. | 21 | код | [`tower-lanes/ratropolis`](../games/tower-lanes/ratropolis.md) |
| `eliminate` | Вивести вказаного учасника з поточної партії. | 21 | пропозиція | [`program-robots/codingame-hypersonic`](../games/program-robots/codingame-hypersonic.md) |
| `leave-trail` | Слід отрути за слимаком. | 21 | пропозиція | [`thinky/leafs-odyssey`](../games/thinky/leafs-odyssey.md) |
| `reroll` | Оновити вітрину. | 21 | пропозиція | [`tower-lanes/dota-auto-chess`](../games/tower-lanes/dota-auto-chess.md) |
| `flip` | Перевернути двосторонню картку/жетон. | 19 | пропозиція | [`tactics/warhammer-underworlds`](../games/tactics/warhammer-underworlds.md) |
| `spawn-at` | Зʼявляється у місці. | 19 | код | [`tactics/chaos-battle-of-wizards`](../games/tactics/chaos-battle-of-wizards.md) |
| `spread` | Рідина/газ розтікається по сусідах з обсягом. | 19 | пропозиція | [`roguelike/brogue`](../games/roguelike/brogue.md) |
| `fight` | Авто-бій (з Magic Tower). | 17 | пропозиція | [`hidden-deduction/mimic-logic`](../games/hidden-deduction/mimic-logic.md) |
| `identify` | Розкрити тип предмета. | 17 | пропозиція | [`roguelike/dungeon-crawl-stone-soup`](../games/roguelike/dungeon-crawl-stone-soup.md) |
| `counterattack` | Слот контратаки. | 16 | пропозиція | [`tactics/fell-seal`](../games/tactics/fell-seal.md) |
| `flow` | Передати частку маси сусіду. | 16 | пропозиція | [`tower-lanes/creeper-world`](../games/tower-lanes/creeper-world.md) |
| `reflect` | Дзеркало повертає промінь. | 16 | пропозиція | [`push-slide/push-blox`](../games/push-slide/push-blox.md) |
| `reveal` | Відкрити клітини. | 16 | код | [`program-robots/bot-arenas`](../games/program-robots/bot-arenas.md) |
| `transform` | Перетворюється на. | 16 | код | [`thinky/gorogoa`](../games/thinky/gorogoa.md) |
| `counter` | ± лічильник. | 15 | код | [`push-slide/rush-hour`](../games/push-slide/rush-hour.md) |
| `emit-beam` | Емітер випускає промінь. | 14 | пропозиція | [`connect-rotate/prelogate`](../games/connect-rotate/prelogate.md) |
| `extend-path` | Додати клітину до шляху. | 14 | пропозиція | [`connect-rotate/flow-free`](../games/connect-rotate/flow-free.md) |
| `slide` | Ковзає до упору. | 14 | код | [`push-slide/ricochet-robots`](../games/push-slide/ricochet-robots.md) |
| `announce` | Повідомити суперника частину стану. | 13 | пропозиція | [`hidden-deduction/captain-sonar`](../games/hidden-deduction/captain-sonar.md) |
| `capture` | Захопити споруду. | 13 | пропозиція | [`tactics/battle-isle`](../games/tactics/battle-isle.md) |
| `eat` | Спожити об’єкт, що слугує їжею. | 13 | пропозиція | [`build-sim/niche`](../games/build-sim/niche.md) |
| `level-up` | Підвищити рівень сили (буст). | 13 | пропозиція | [`tower-lanes/defenders-quest`](../games/tower-lanes/defenders-quest.md) |

## Яку роль має сутність

| Слово | Як вжито | Ігор | Де описано | Приклад |
|---|---|---:|---|---|
| `card` | Карта з ігровими властивостями. | 75 | пропозиція | [`board-digital/pandemic`](../games/board-digital/pandemic.md) |
| `terrain` | Підлога з властивістю 🟫. | 42 | код | [`push-slide/bloxorz`](../games/push-slide/bloxorz.md) |
| `zone` | Зона / область 🟦. | 42 | код | [`board-digital/cartographers`](../games/board-digital/cartographers.md) |
| `hazard` | Пастка / стихія 🔥. | 35 | код | [`push-slide/rpg-dungeon-puzzle-rooms`](../games/push-slide/rpg-dungeon-puzzle-rooms.md) |
| `tile` | Плитка 🔷. | 29 | код | [`roguelike/868-hack`](../games/roguelike/868-hack.md) |
| `supply` | Запас поза полем 🗃️. | 27 | код | [`board-digital/ubongo`](../games/board-digital/ubongo.md) |
| `gate` | Двері / барʼєр 🚪. | 24 | код | [`push-slide/rpg-dungeon-puzzle-rooms`](../games/push-slide/rpg-dungeon-puzzle-rooms.md) |
| `tower` | Башта на полі. | 20 | пропозиція | [`tower-lanes/creeper-world`](../games/tower-lanes/creeper-world.md) |
| `base` | База з HP на краю лінії. | 19 | пропозиція | [`tower-lanes/the-battle-cats`](../games/tower-lanes/the-battle-cats.md) |
| `lane` | З inscryption/PvZ. | 18 | пропозиція | [`tower-lanes/wildfrost`](../games/tower-lanes/wildfrost.md) |
| `unit` | Бойовий юніт загону. | 18 | пропозиція | [`tower-lanes/dota-auto-chess`](../games/tower-lanes/dota-auto-chess.md) |
| `piece` | Фігура ♟️. | 17 | код | [`tactics/spybot-nightfall`](../games/tactics/spybot-nightfall.md) |
| `conduit` | Рейка (порти, як труба). | 16 | пропозиція | [`connect-rotate/railbound`](../games/connect-rotate/railbound.md) |
| `container` | Контейнер / скриня 🎁. | 16 | код | [`build-sim/backpack-hero`](../games/build-sim/backpack-hero.md) |
| `boss` | Бос 👹. | 15 | код | [`dig-gravity/mole-mania`](../games/dig-gravity/mole-mania.md) |
| `building` | Будівля міста з HP і функцією. | 15 | пропозиція | [`tactics/the-last-spell`](../games/tactics/the-last-spell.md) |
| `material` | (ящики матеріалів) і. | 15 | пропозиція | [`build-sim/a-train`](../games/build-sim/a-train.md) |
| `mark` | Розмітка ✏️. | 14 | код | [`thinky/lok-digital`](../games/thinky/lok-digital.md) |
| `neutral` | Нейтральний персонаж 🐾. | 14 | код | [`roguelike/pixel-dungeon`](../games/roguelike/pixel-dungeon.md) |
| `resource` | Ресурс 🪙. | 14 | код | [`program-robots/bot-arenas`](../games/program-robots/bot-arenas.md) |
| `spawner` | Спавнер / генератор 🌀. | 14 | код | [`dig-gravity/repton`](../games/dig-gravity/repton.md) |
| `leader` | Командир-модифікатор. | 12 | пропозиція | [`tactics/steel-panthers`](../games/tactics/steel-panthers.md) |
| `source` | Сфінкс/лазер як джерело променя. | 12 | пропозиція | [`connect-rotate/khet`](../games/connect-rotate/khet.md) |
| `switch` | Кнопка / важіль 🔘. | 12 | код | [`connect-rotate/railbound`](../games/connect-rotate/railbound.md) |
| `ally` | Союзник 🤝. | 11 | код | [`falling-match/puzzle-and-dragons`](../games/falling-match/puzzle-and-dragons.md) |
| `die` | Кубик як елемент гри. | 11 | пропозиція | [`program-robots/asteroyds`](../games/program-robots/asteroyds.md) |
| `node` | Вузол графа як сутність поля. | 10 | пропозиція | [`board-digital/code-master`](../games/board-digital/code-master.md) |
| `sink` | Локомотив як приймач. | 10 | пропозиція | [`connect-rotate/railbound`](../games/connect-rotate/railbound.md) |
| `stairs` | Перехід між рівнями (зараз `static`). | 9 | пропозиція | [`roguelike/sil`](../games/roguelike/sil.md) |
| `worker` | Фішка, що займає місце й повертається. | 9 | пропозиція | [`board-digital/new-york-1901`](../games/board-digital/new-york-1901.md) |
| `wire` | Провід для передавання сигналу між елементами. | 8 | пропозиція | [`program-robots/factorio-circuit-network`](../games/program-robots/factorio-circuit-network.md) |
| `portal` | Портал як обʼєкт із гранню входу. | 7 | пропозиція | [`push-slide/a-slugs-dream`](../games/push-slide/a-slugs-dream.md) |
| `projectile` | Снаряд 🔸. | 7 | код | [`maze-arcade/space-invaders`](../games/maze-arcade/space-invaders.md) |
| `terminal` | Стартова точка лінії. | 7 | пропозиція | [`connect-rotate/feed-all-monsters`](../games/connect-rotate/feed-all-monsters.md) |
| `token` | Літера як дані, що течуть лініями. | 7 | пропозиція | [`program-robots/word-factori`](../games/program-robots/word-factori.md) |

## Межі зведення

- Подія «на сутність напали» може запустити відповідь ще до шкоди. Тому вона відокремлена від факту втрати HP.
- Дія `draw` буває добором із колоди або малюванням. Варіант із параметрами шару й клітини виділено окремо. Саме слово без аргументів лишається непевним.
- Форма, наявна в описовому словнику, не обов’язково має відповідний пункт у формі сайту. Колонка «Де описано» розрізняє ці випадки.

Повний склад кожного кластера й приклади зберігаються в [clusters.yaml](clusters.yaml).
