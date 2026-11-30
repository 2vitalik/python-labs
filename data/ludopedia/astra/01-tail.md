# Від пропозицій до карток

Таблиці нижче описують перший знімок. Для другого проходу див. [чергу всіх тегів](tail-review/queue.tsv), [ручні рішення за купками](tail-batches.tsv) та [стан міжкупкової звірки](REPORT.md).

У 1,955 іграх знайдено 11,325 різних тегів із плюсом. Після зведення залишилося 11,196 кластерів. Кожна гра входить у частоту кластера один раз, навіть коли автор дав два синоніми.

| Рішення | Кластерів |
|---|---:|
| `new` | 887 |
| `same-as` | 126 |
| `variant-of` | 63 |
| `rare` | 10119 |
| `noise` | 1 |

## 100 найчастіших самостійних механік

Зони й монетки запропоновано для обговорення. За наявності явних оцінок узято найчастішу. У вихідному файлі можна звірити опис за шляхом гри.

| Механіка | Назва | Ігор | Три гри | Зона | Монетка |
|---|---|---:|---|---|---|
| `deck-draw` | Добір карт із колоди до руки | 73 | [`tower-lanes/inscryption`](../games/tower-lanes/inscryption.md) · [`board-digital/arboretum`](../games/board-digital/arboretum.md) · [`chess-abstract/below-the-crown`](../games/chess-abstract/below-the-crown.md) | entities/state | 🥉 |
| `action-points` | Запас очок дій на хід | 41 | [`tactics/death-howl`](../games/tactics/death-howl.md) · [`board-digital/beacon-patrol`](../games/board-digital/beacon-patrol.md) · [`chess-abstract/hyper-chinese-chess`](../games/chess-abstract/hyper-chinese-chess.md) | game-logic/opponent | ☘️ |
| `lane-grid` | Поділ поля на смуги руху | 36 | [`tower-lanes/plants-vs-zombies`](../games/tower-lanes/plants-vs-zombies.md) · [`board-digital/dicevaders`](../games/board-digital/dicevaders.md) · [`falling-match/dungeon-hearts`](../games/falling-match/dungeon-hearts.md) | field/grid | 🥉 |
| `boss-fight` | Бій із босом за окремими правилами | 35 | [`tactics/sunken-stones`](../games/tactics/sunken-stones.md) · [`board-digital/dicevaders`](../games/board-digital/dicevaders.md) · [`chess-abstract/below-the-crown`](../games/chess-abstract/below-the-crown.md) | game-logic/waves | 🥉 |
| `crumbling-floor` | Підлога руйнується після проходу | 35 | [`grid-platformer/nebulus`](../games/grid-platformer/nebulus.md) · [`board-digital/the-night-cage`](../games/board-digital/the-night-cage.md) · [`connect-rotate/blobun`](../games/connect-rotate/blobun.md) | entities/interact | ☘️ |
| `solution-metrics` | Оцінювання розв’язку за кількома вимірами | 34 | [`connect-rotate/prelogate`](../games/connect-rotate/prelogate.md) · [`build-sim/automate-it`](../games/build-sim/automate-it.md) · [`program-robots/7-billion-humans`](../games/program-robots/7-billion-humans.md) | game-logic/score | 🌳 |
| `cell-shade-toggle` | Перемикання стану позначки на клітині | 33 | [`pencil-logic/nurikabe`](../games/pencil-logic/nurikabe.md) · [`pencil-logic/aqre`](../games/pencil-logic/aqre.md) · [`pencil-logic/chained-block`](../games/pencil-logic/chained-block.md) | interface/input | ☘️ |
| `hand-of-tiles` | Запас плиток у руці гравця | 32 | [`board-digital/qwirkle-ingenious`](../games/board-digital/qwirkle-ingenious.md) · [`connect-rotate/linie-1`](../games/connect-rotate/linie-1.md) · [`tactics/hero-academy`](../games/tactics/hero-academy.md) | game-logic/economy | 🌳 |
| `deck-builder` | Збирання ігрової колоди | 31 | [`tactics/duelyst`](../games/tactics/duelyst.md) · [`board-digital/culdcept`](../games/board-digital/culdcept.md) · [`chess-abstract/knightmare-chess`](../games/chess-abstract/knightmare-chess.md) | interface/menus | 🥉 |
| `step-run-speed` | Запуск, пауза й покрокова симуляція | 30 | [`build-sim/game-of-life`](../games/build-sim/game-of-life.md) · [`program-robots/block-machine`](../games/program-robots/block-machine.md) · [`push-slide/the-golem`](../games/push-slide/the-golem.md) | interface/input | ☘️ |
| `cellular-automaton-rule` | Крок клітинного автомата за станом сусідів | 27 | [`roguelike/adom`](../games/roguelike/adom.md) · [`build-sim/3d-life`](../games/build-sim/3d-life.md) · [`program-robots/advent-of-code-grids`](../games/program-robots/advent-of-code-grids.md) | entities/state | 🥉 |
| `connected-placement` | Нова частина торкається своєї | 27 | [`tactics/dungeon-dice-monsters`](../games/tactics/dungeon-dice-monsters.md) · [`board-digital/akropolis`](../games/board-digital/akropolis.md) · [`word-number/sumoku`](../games/word-number/sumoku.md) | entities/legality | ☘️ |
| `meta-unlocks` | Відкриття нових можливостей між забігами | 27 | [`tactics/invisible-inc`](../games/tactics/invisible-inc.md) · [`board-digital/beacon-patrol`](../games/board-digital/beacon-patrol.md) · [`build-sim/steamworld-build`](../games/build-sim/steamworld-build.md) | levels/progression | 🌳 |
| `retaliation` | Удар у відповідь на атаку | 26 | [`tactics/battle-for-wesnoth`](../games/tactics/battle-for-wesnoth.md) · [`tower-lanes/darkest-dungeon`](../games/tower-lanes/darkest-dungeon.md) · [`tactics/battle-brothers`](../games/tactics/battle-brothers.md) | entities/combat | 🌳 |
| `multiple-endings` | Кілька кінцівок епізоду | 25 | [`tactics/la-pucelle-tactics`](../games/tactics/la-pucelle-tactics.md) · [`grid-platformer/elechead`](../games/grid-platformer/elechead.md) · [`push-slide/conveyor-confusion`](../games/push-slide/conveyor-confusion.md) | levels/progression | ☘️ |
| `irregular-regions` | Нерегулярні регіони (Jigsaw) | 24 | [`pencil-logic/sudoku-variants`](../games/pencil-logic/sudoku-variants.md) · [`hidden-deduction/ryb`](../games/hidden-deduction/ryb.md) · [`pencil-logic/aqre`](../games/pencil-logic/aqre.md) | levels/format | 🌳 |
| `knockback` | Удар зсуває ціль | 24 | [`tactics/sunken-stones`](../games/tactics/sunken-stones.md) · [`chess-abstract/shotgun-king`](../games/chess-abstract/shotgun-king.md) · [`dig-gravity/lemmings-2-the-tribes`](../games/dig-gravity/lemmings-2-the-tribes.md) | entities/combat | 🌳 |
| `rule-discovery` | Правила відкриваються по ходу гри | 24 | [`pencil-logic/sudokuvania`](../games/pencil-logic/sudokuvania.md) · [`hidden-deduction/dont-step-wrong`](../games/hidden-deduction/dont-step-wrong.md) · [`thinky/0player`](../games/thinky/0player.md) | levels/progression | 🥈 |
| `flip-screen-rooms` | Перемикання екрана між кімнатами | 23 | [`grid-platformer/knight-lore`](../games/grid-platformer/knight-lore.md) · [`program-robots/chipwits`](../games/program-robots/chipwits.md) · [`push-slide/mr-swop`](../games/push-slide/mr-swop.md) | interface/render | 🌳 |
| `run-meta-carry` | Перенесення частини стану між забігами | 23 | [`tactics/into-the-breach`](../games/tactics/into-the-breach.md) · [`board-digital/feed-the-scorchpot`](../games/board-digital/feed-the-scorchpot.md) · [`build-sim/atomicrops`](../games/build-sim/atomicrops.md) | levels/progression | 🌳 |
| `wildcard-tile` | Плитка-джокер під час перевірки збігу | 23 | [`falling-match/tidalis`](../games/falling-match/tidalis.md) · [`board-digital/domino-grove`](../games/board-digital/domino-grove.md) · [`connect-rotate/atomino`](../games/connect-rotate/atomino.md) | entities/state | ☘️ |
| `hit-chance` | Перевірка ймовірності влучання | 22 | [`roguelike/doomrl`](../games/roguelike/doomrl.md) · [`tactics/battle-brothers`](../games/tactics/battle-brothers.md) · [`tower-lanes/darkest-dungeon`](../games/tower-lanes/darkest-dungeon.md) | entities/combat | 🌳 |
| `tile-bag-draw` | Випадковий добір плиток із мішка | 22 | [`word-number/scrabble`](../games/word-number/scrabble.md) · [`board-digital/beacon-patrol`](../games/board-digital/beacon-patrol.md) · [`chess-abstract/entropy`](../games/chess-abstract/entropy.md) | entities/spawn | ☘️ |
| `connected-group-pop` | Зникнення зв’язної групи однакових плиток | 21 | [`falling-match/puyo-puyo`](../games/falling-match/puyo-puyo.md) · [`dig-gravity/mr-driller`](../games/dig-gravity/mr-driller.md) · [`dig-gravity/mr-driller-drill-land`](../games/dig-gravity/mr-driller-drill-land.md) | entities/interact | 🌳 |
| `tiebreak-chain` | Послідовна перевірка критеріїв за нічиєї | 21 | [`board-digital/nova-luna`](../games/board-digital/nova-luna.md) · [`tactics/dungeon-dice-monsters`](../games/tactics/dungeon-dice-monsters.md) · [`tower-lanes/schotten-totten`](../games/tower-lanes/schotten-totten.md) | game-logic/score | ☘️ |
| `damage-preview` | Прогноз втрат перед боєм | 20 | [`roguelike/vapormancer`](../games/roguelike/vapormancer.md) · [`falling-match/drop-duchy`](../games/falling-match/drop-duchy.md) · [`tactics/battle-for-wesnoth`](../games/tactics/battle-for-wesnoth.md) | interface/hud | 🌳 |
| `metric-histograms` | Гістограма метрик спільноти | 20 | [`program-robots/opus-magnum`](../games/program-robots/opus-magnum.md) · [`build-sim/sugarscape`](../games/build-sim/sugarscape.md) · [`connect-rotate/octopticom`](../games/connect-rotate/octopticom.md) | interface/results | 🥉 |
| `speed-control` | Зміна швидкості симуляції | 20 | [`grid-platformer/mousecraft`](../games/grid-platformer/mousecraft.md) · [`board-digital/tiny-islands`](../games/board-digital/tiny-islands.md) · [`connect-rotate/freshly-frosted`](../games/connect-rotate/freshly-frosted.md) | interface/input | ☘️ |
| `territory-capture` | Захоплення території контуром | 20 | [`maze-arcade/tron-light-cycles`](../games/maze-arcade/tron-light-cycles.md) · [`board-digital/culdcept`](../games/board-digital/culdcept.md) · [`build-sim/patternsight`](../games/build-sim/patternsight.md) | game-logic/win | 🥈 |
| `cover-system` | Укриття змінює результат атаки | 19 | [`tactics/xcom`](../games/tactics/xcom.md) · [`roguelike/doomrl`](../games/roguelike/doomrl.md) · [`tactics/atlas-reactor`](../games/tactics/atlas-reactor.md) | entities/combat | 🥉 |
| `day-night-cycle` | Зміна правил між днем і ніччю | 19 | [`build-sim/dragon-quest-builders-rooms`](../games/build-sim/dragon-quest-builders-rooms.md) · [`dig-gravity/dig-or-die`](../games/dig-gravity/dig-or-die.md) · [`grid-platformer/knight-lore`](../games/grid-platformer/knight-lore.md) | entities/spawn | 🌳 |
| `friendly-fire` | Атака бʼє і своїх | 19 | [`program-robots/robot-rumble`](../games/program-robots/robot-rumble.md) · [`build-sim/boom-beach`](../games/build-sim/boom-beach.md) · [`maze-arcade/wizard-of-wor`](../games/maze-arcade/wizard-of-wor.md) | entities/combat | ☘️ |
| `hand-limit` | Обмеження кількості карт у руці | 19 | [`tower-lanes/castle-panic`](../games/tower-lanes/castle-panic.md) · [`board-digital/arboretum`](../games/board-digital/arboretum.md) · [`hidden-deduction/necrosweeper`](../games/hidden-deduction/necrosweeper.md) | entities/state | ☘️ |
| `leader-death-lose` | Загибель лідера | 19 | [`tactics/battle-for-wesnoth`](../games/tactics/battle-for-wesnoth.md) · [`tower-lanes/legend-of-keepers`](../games/tower-lanes/legend-of-keepers.md) · [`tactics/bahamut-lagoon`](../games/tactics/bahamut-lagoon.md) | game-logic/lose | ☘️ |
| `adjacency-buff` | Бонус за сусідство в сітці | 18 | [`build-sim/backpack-hero`](../games/build-sim/backpack-hero.md) · [`board-digital/culdcept`](../games/board-digital/culdcept.md) · [`falling-match/drop-duchy`](../games/falling-match/drop-duchy.md) | entities/interact | ☘️ |
| `camera-orbit` | Обертання камери навколо поля | 18 | [`hidden-deduction/globesweeper`](../games/hidden-deduction/globesweeper.md) · [`board-digital/taluva`](../games/board-digital/taluva.md) · [`build-sim/3d-life`](../games/build-sim/3d-life.md) | interface/graphics | 🥉 |
| `cell-coloring` | Кольорова розмітка клітинок | 18 | [`pencil-logic/sudoku`](../games/pencil-logic/sudoku.md) · [`hidden-deduction/ryb`](../games/hidden-deduction/ryb.md) · [`word-number/the-stupefying-sweater`](../games/word-number/the-stupefying-sweater.md) | interface/input | ☘️ |
| `deterministic-combat` | Бій без випадковості | 18 | [`tactics/frozen-synapse`](../games/tactics/frozen-synapse.md) · [`dig-gravity/dig-dig-boom`](../games/dig-gravity/dig-dig-boom.md) · [`roguelike/achronal-dungeon`](../games/roguelike/achronal-dungeon.md) | entities/combat | 🌳 |
| `edge-walls` | Стіни на ребрах клітин | 18 | [`chess-abstract/quoridor`](../games/chess-abstract/quoridor.md) · [`board-digital/flash-point-fire-rescue`](../games/board-digital/flash-point-fire-rescue.md) · [`connect-rotate/lasergoose`](../games/connect-rotate/lasergoose.md) | entities/legality | 🌳 |
| `no-adjacent-check` | Позначені клітинки не торкаються | 18 | [`pencil-logic/hitori`](../games/pencil-logic/hitori.md) · [`board-digital/tiny-islands`](../games/board-digital/tiny-islands.md) · [`push-slide/animal-planner`](../games/push-slide/animal-planner.md) | game-logic/constraints | ☘️ |
| `open-world-puzzles` | Пазли розкидані у відкритому світі | 18 | [`thinky/islands-of-insight`](../games/thinky/islands-of-insight.md) · [`dig-gravity/full-bore`](../games/dig-gravity/full-bore.md) · [`pencil-logic/the-artisan-of-glimmith`](../games/pencil-logic/the-artisan-of-glimmith.md) | levels/progression | 🌳 |
| `shared-field-versus` | Суперники діють на спільному полі | 18 | [`maze-arcade/blockade`](../games/maze-arcade/blockade.md) · [`dig-gravity/lemmings`](../games/dig-gravity/lemmings.md) · [`falling-match/devil-dice`](../games/falling-match/devil-dice.md) | game-logic/opponent | 🥉 |
| `simultaneous-turns` | Усі ходять одночасно | 18 | [`board-digital/cartographers`](../games/board-digital/cartographers.md) · [`dig-gravity/gem-worlds`](../games/dig-gravity/gem-worlds.md) · [`tactics/atlas-reactor`](../games/tactics/atlas-reactor.md) | game-logic/opponent | 🌳 |
| `asymmetric-sides` | Сторони з різними силами й цілями | 17 | [`tactics/ogre`](../games/tactics/ogre.md) · [`chess-abstract/bagh-chal`](../games/chess-abstract/bagh-chal.md) · [`maze-arcade/gotcha`](../games/maze-arcade/gotcha.md) | game-logic/opponent | ☘️ |
| `cascade-gravity` | Кожна клітина падає окремо | 17 | [`falling-match/puyo-puyo`](../games/falling-match/puyo-puyo.md) · [`dig-gravity/mr-driller`](../games/dig-gravity/mr-driller.md) · [`dig-gravity/subterrarium`](../games/dig-gravity/subterrarium.md) | entities/move | 🌳 |
| `crossing-detection` | Перетини відрізків | 17 | [`connect-rotate/shannon-switching`](../games/connect-rotate/shannon-switching.md) · [`pencil-logic/angle-loop`](../games/pencil-logic/angle-loop.md) · [`tactics/la-pucelle-tactics`](../games/tactics/la-pucelle-tactics.md) | game-logic/constraints | 🌳 |
| `local-coop` | Двоє на одному екрані/спліті | 17 | [`thinky/toodee-and-topdee`](../games/thinky/toodee-and-topdee.md) · [`board-digital/beacon-patrol`](../games/board-digital/beacon-patrol.md) · [`dig-gravity/oxrox`](../games/dig-gravity/oxrox.md) | game-logic/opponent | 🥉 |
| `multi-agent-sync` | Синхронізація кількох акторів (барʼєр, монітор) | 17 | [`program-robots/kara`](../games/program-robots/kara.md) · [`build-sim/langtons-ant`](../games/build-sim/langtons-ant.md) · [`connect-rotate/rytmos`](../games/connect-rotate/rytmos.md) | game-logic/program | 🥇 |
| `optional-objectives` | Додаткові умови рівня (час, ліміт дій, пацифізм) | 17 | [`thinky/toodee-and-topdee`](../games/thinky/toodee-and-topdee.md) · [`chess-abstract/chessarama`](../games/chess-abstract/chessarama.md) · [`connect-rotate/cyberpunk-breach-protocol`](../games/connect-rotate/cyberpunk-breach-protocol.md) | game-logic/score | 🌳 |
| `secret-area` | Прихована ділянка рівня | 17 | [`push-slide/prince-of-darkness-jr`](../games/push-slide/prince-of-darkness-jr.md) · [`dig-gravity/full-bore`](../games/dig-gravity/full-bore.md) · [`grid-platformer/krustys-fun-house`](../games/grid-platformer/krustys-fun-house.md) | levels/progression | 🌳 |
| `terrain-move-cost` | Режим руху × місцевість | 17 | [`roguelike/gearhead`](../games/roguelike/gearhead.md) · [`board-digital/hare-and-tortoise`](../games/board-digital/hare-and-tortoise.md) · [`connect-rotate/feed-all-monsters`](../games/connect-rotate/feed-all-monsters.md) | entities/move | 🌳 |
| `trail-wall` | Слід стає стіною | 17 | [`maze-arcade/tron-light-cycles`](../games/maze-arcade/tron-light-cycles.md) · [`program-robots/bot-arenas`](../games/program-robots/bot-arenas.md) · [`push-slide/jetstream`](../games/push-slide/jetstream.md) | entities/move | ☘️ |
| `card-collection` | Колекція карт гравця | 16 | [`tower-lanes/marvel-snap`](../games/tower-lanes/marvel-snap.md) · [`board-digital/culdcept`](../games/board-digital/culdcept.md) · [`dig-gravity/pocket-mine`](../games/dig-gravity/pocket-mine.md) | interface/menus | 🌳 |
| `connected-group-scoring` | Очки за звʼязні групи однакового типу | 16 | [`board-digital/kingdomino`](../games/board-digital/kingdomino.md) · [`board-digital/a-feast-for-odin-polyomino`](../games/board-digital/a-feast-for-odin-polyomino.md) · [`board-digital/akropolis`](../games/board-digital/akropolis.md) | game-logic/score | 🌳 |
| `fire-spread` | Поширення вогню | 16 | [`tactics/wildermyth`](../games/tactics/wildermyth.md) · [`board-digital/flash-point-fire-rescue`](../games/board-digital/flash-point-fire-rescue.md) · [`build-sim/cosmoteer`](../games/build-sim/cosmoteer.md) | entities/state | 🌳 |
| `local-referee` | Суддя-рушій з запуском ботів | 16 | [`program-robots/bot-arenas`](../games/program-robots/bot-arenas.md) · [`dig-gravity/quarries-of-scred-2`](../games/dig-gravity/quarries-of-scred-2.md) · [`program-robots/ai-challenge-ants`](../games/program-robots/ai-challenge-ants.md) | code/architecture | 🥇 |
| `summon-creature` | Виклик сутності закляттям | 16 | [`tactics/archon`](../games/tactics/archon.md) · [`dig-gravity/teztlotzl`](../games/dig-gravity/teztlotzl.md) · [`tower-lanes/castle-doombad`](../games/tower-lanes/castle-doombad.md) | entities/spawn | 🌳 |
| `team-play` | Команди з партнерів навпроти | 16 | [`chess-abstract/halma-chinese-checkers`](../games/chess-abstract/halma-chinese-checkers.md) · [`board-digital/sequence`](../games/board-digital/sequence.md) · [`dig-gravity/infiniminer`](../games/dig-gravity/infiniminer.md) | game-logic/opponent | 🌳 |
| `tech-tree` | Дерево досліджень | 16 | [`build-sim/frostpunk`](../games/build-sim/frostpunk.md) · [`connect-rotate/rail-route`](../games/connect-rotate/rail-route.md) · [`program-robots/yendor`](../games/program-robots/yendor.md) | game-logic/economy | 🥉 |
| `tile-exchange` | Обмін плиток замість ходу | 16 | [`word-number/scrabble`](../games/word-number/scrabble.md) · [`board-digital/beacon-patrol`](../games/board-digital/beacon-patrol.md) · [`board-digital/lanterns`](../games/board-digital/lanterns.md) | game-logic/opponent | ☘️ |
| `auto-battle` | Автобій без участі гравця | 15 | [`tower-lanes/teamfight-tactics`](../games/tower-lanes/teamfight-tactics.md) · [`build-sim/backpack-battles`](../games/build-sim/backpack-battles.md) · [`roguelike/sword-of-fargoal`](../games/roguelike/sword-of-fargoal.md) | game-logic/opponent | 🥉 |
| `king-capture-win` | Перемога взяттям короля (без шаху) | 15 | [`chess-abstract/chess-rule-twists`](../games/chess-abstract/chess-rule-twists.md) · [`hidden-deduction/dark-chess-kriegspiel`](../games/hidden-deduction/dark-chess-kriegspiel.md) · [`maze-arcade/crazy-arcade-bnb`](../games/maze-arcade/crazy-arcade-bnb.md) | game-logic/win | ☘️ |
| `path-trace-word` | Слово трасуванням по суміжних клітинах | 15 | [`word-number/nyt-connections`](../games/word-number/nyt-connections.md) · [`word-number/balda`](../games/word-number/balda.md) · [`word-number/boggle`](../games/word-number/boggle.md) | interface/input | 🥉 |
| `region-size-check` | Число = розмір компоненти | 15 | [`pencil-logic/nodes-of-a-feather`](../games/pencil-logic/nodes-of-a-feather.md) · [`hidden-deduction/ryb`](../games/hidden-deduction/ryb.md) · [`pencil-logic/araf`](../games/pencil-logic/araf.md) | game-logic/constraints | 🌳 |
| `sandbox-mode` | Пісочниця для вільних експериментів | 15 | [`program-robots/infinifactory`](../games/program-robots/infinifactory.md) · [`board-digital/beacon-patrol`](../games/board-digital/beacon-patrol.md) · [`build-sim/steamworld-build`](../games/build-sim/steamworld-build.md) | game-logic/difficulty | 🌳 |
| `signal-propagation` | Сигнал іде провідною мережею | 15 | [`program-robots/kohctpyktop`](../games/program-robots/kohctpyktop.md) · [`build-sim/firing-squad-synchronization`](../games/build-sim/firing-squad-synchronization.md) · [`connect-rotate/transmission-information-age`](../games/connect-rotate/transmission-information-age.md) | entities/interact | 🥉 |
| `clear-all-goal` | Перемога після очищення поля | 14 | [`falling-match/trouballs`](../games/falling-match/trouballs.md) · [`connect-rotate/atomino`](../games/connect-rotate/atomino.md) · [`push-slide/kitten-kaboodle`](../games/push-slide/kitten-kaboodle.md) | game-logic/win | ☘️ |
| `input-scheme-toggle` | Схема вводу: дві кнопки / одна кнопка-цикл | 14 | [`pencil-logic/hitori`](../games/pencil-logic/hitori.md) · [`pencil-logic/araf`](../games/pencil-logic/araf.md) · [`pencil-logic/kuromasu`](../games/pencil-logic/kuromasu.md) | interface/input | ☘️ |
| `party-formation` | Передній/задній ряд загону | 14 | [`roguelike/etrian-odyssey`](../games/roguelike/etrian-odyssey.md) · [`falling-match/sdorica`](../games/falling-match/sdorica.md) · [`tower-lanes/darkest-dungeon`](../games/tower-lanes/darkest-dungeon.md) | entities/combat | 🌳 |
| `throw-item` | Кинути предмет з рук | 14 | [`dig-gravity/spelunky`](../games/dig-gravity/spelunky.md) · [`connect-rotate/feed-all-monsters`](../games/connect-rotate/feed-all-monsters.md) · [`grid-platformer/amazoo`](../games/grid-platformer/amazoo.md) | entities/combat | 🌳 |
| `branching-campaign` | Кампанія з гілками за рішеннями | 13 | [`tactics/triangle-strategy`](../games/tactics/triangle-strategy.md) · [`falling-match/drop-duchy`](../games/falling-match/drop-duchy.md) · [`pencil-logic/cert`](../games/pencil-logic/cert.md) | levels/progression | 🌳 |
| `crush-by-fall` | Падаючий об’єкт розчавлює ціль | 13 | [`grid-platformer/burgertime`](../games/grid-platformer/burgertime.md) · [`dig-gravity/dig-dig-boom`](../games/dig-gravity/dig-dig-boom.md) · [`falling-match/super-puzzle-platformer-deluxe`](../games/falling-match/super-puzzle-platformer-deluxe.md) | entities/combat | ☘️ |
| `letter-feedback` | Позиційний кольоровий фідбек спроби | 13 | [`word-number/wordle`](../games/word-number/wordle.md) · [`word-number/absurdle`](../games/word-number/absurdle.md) · [`word-number/crosswordle`](../games/word-number/crosswordle.md) | game-logic/constraints | 🥉 |
| `mana-pool-spells` | Кольори → мана → закляття | 13 | [`falling-match/puzzle-quest`](../games/falling-match/puzzle-quest.md) · [`dig-gravity/teztlotzl`](../games/dig-gravity/teztlotzl.md) · [`roguelike/bloodwych`](../games/roguelike/bloodwych.md) | entities/state | 🌳 |
| `player-elimination` | Вибування сторони посеред партії | 13 | [`chess-abstract/four-player-chess`](../games/chess-abstract/four-player-chess.md) · [`board-digital/taluva`](../games/board-digital/taluva.md) · [`dig-gravity/quarries-of-scred-2`](../games/dig-gravity/quarries-of-scred-2.md) | game-logic/lose | 🌳 |
| `reach-row-win` | Дійти до протилежного краю | 13 | [`chess-abstract/quoridor`](../games/chess-abstract/quoridor.md) · [`program-robots/codingame-great-escape`](../games/program-robots/codingame-great-escape.md) · [`tower-lanes/ironclad-tactics`](../games/tower-lanes/ironclad-tactics.md) | game-logic/win | ☘️ |
| `region-quota` | Рівно N обʼєктів у кожній зоні | 13 | [`pencil-logic/star-battle`](../games/pencil-logic/star-battle.md) · [`pencil-logic/aqre`](../games/pencil-logic/aqre.md) · [`pencil-logic/country-road`](../games/pencil-logic/country-road.md) | game-logic/constraints | ☘️ |
| `shape-identity-check` | Звʼязна група = форма з набору з точністю до поворотів/дзеркал | 13 | [`pencil-logic/statue-park`](../games/pencil-logic/statue-park.md) · [`thinky/workworkwork`](../games/thinky/workworkwork.md) · [`pencil-logic/chained-block`](../games/pencil-logic/chained-block.md) | game-logic/constraints | 🌳 |
| `shop-reroll` | Оновити вітрину за ціну | 13 | [`tower-lanes/teamfight-tactics`](../games/tower-lanes/teamfight-tactics.md) · [`board-digital/dicevaders`](../games/board-digital/dicevaders.md) · [`build-sim/backpack-battles`](../games/build-sim/backpack-battles.md) | game-logic/economy | ☘️ |
| `variable-player-powers` | Учасники мають різні особливі дії | 13 | [`board-digital/forbidden-desert`](../games/board-digital/forbidden-desert.md) · [`connect-rotate/feed-all-monsters`](../games/connect-rotate/feed-all-monsters.md) · [`push-slide/treasure-n-trio`](../games/push-slide/treasure-n-trio.md) | entities/state | 🥉 |
| `belief-set-tracking` | Множина можливих позицій прихованої сутності | 12 | [`hidden-deduction/scotland-yard`](../games/hidden-deduction/scotland-yard.md) · [`hidden-deduction/clue-the-great-museum-caper`](../games/hidden-deduction/clue-the-great-museum-caper.md) · [`hidden-deduction/code-name-sector`](../games/hidden-deduction/code-name-sector.md) | entities/state | 🥈 |
| `carry-object` | Нести один предмет | 12 | [`grid-platformer/bagman`](../games/grid-platformer/bagman.md) · [`dig-gravity/dome-keeper`](../games/dig-gravity/dome-keeper.md) · [`program-robots/star-stuff`](../games/program-robots/star-stuff.md) | entities/interact | 🌳 |
| `character-classes` | Класи героя зі статами | 12 | [`maze-arcade/gauntlet`](../games/maze-arcade/gauntlet.md) · [`dig-gravity/infiniminer`](../games/dig-gravity/infiniminer.md) · [`falling-match/sdorica`](../games/falling-match/sdorica.md) | entities/state | 🥉 |
| `equipment-durability` | Зношення зброї та спорядження | 12 | [`tactics/fire-emblem`](../games/tactics/fire-emblem.md) · [`dig-gravity/pocket-mine`](../games/dig-gravity/pocket-mine.md) · [`hidden-deduction/mimic-logic`](../games/hidden-deduction/mimic-logic.md) | entities/state | ☘️ |
| `falling-sand-cell` | Клітина-частинка: порошок/рідина/газ | 12 | [`dig-gravity/the-powder-toy`](../games/dig-gravity/the-powder-toy.md) · [`falling-match/sandtrix`](../games/falling-match/sandtrix.md) · [`dig-gravity/full-bore`](../games/dig-gravity/full-bore.md) | entities/move | 🥉 |
| `hub-world` | Хаб із постійним станом | 12 | [`thinky/starseed-pilgrim`](../games/thinky/starseed-pilgrim.md) · [`pencil-logic/cert`](../games/pencil-logic/cert.md) · [`program-robots/star-stuff`](../games/program-robots/star-stuff.md) | levels/progression | 🌳 |
| `latin-square` | Кожна цифра раз у рядку й стовпці | 12 | [`pencil-logic/kenken`](../games/pencil-logic/kenken.md) · [`pencil-logic/battleship-sudoku`](../games/pencil-logic/battleship-sudoku.md) · [`pencil-logic/doppelblock`](../games/pencil-logic/doppelblock.md) | game-logic/constraints | ☘️ |
| `line-clear` | Зчищення повних рядів | 12 | [`falling-match/block-blast`](../games/falling-match/block-blast.md) · [`hidden-deduction/tetrisweeper`](../games/hidden-deduction/tetrisweeper.md) · [`word-number/daves-word-game`](../games/word-number/daves-word-game.md) | game-logic/score | 🌳 |
| `modular-board` | Мапа з випадкових секторів | 12 | [`board-digital/kingdom-builder`](../games/board-digital/kingdom-builder.md) · [`hidden-deduction/tobago`](../games/hidden-deduction/tobago.md) · [`tactics/betrayal-at-house-on-the-hill`](../games/tactics/betrayal-at-house-on-the-hill.md) | levels/generation | 🌳 |
| `random-soup` | Випадковий початковий стан клітинного автомата | 12 | [`build-sim/3d-life`](../games/build-sim/3d-life.md) · [`build-sim/bml-traffic`](../games/build-sim/bml-traffic.md) · [`build-sim/brians-brain-seeds`](../games/build-sim/brians-brain-seeds.md) | levels/generation | 🌳 |
| `run-simulation` | План → запуск симуляції | 12 | [`connect-rotate/cosmic-express`](../games/connect-rotate/cosmic-express.md) · [`board-digital/electrogical`](../games/board-digital/electrogical.md) · [`build-sim/sleeper-cells`](../games/build-sim/sleeper-cells.md) | game-logic/program | 🥉 |
| `swarm-separate-programs` | Кожен герой — свій файл | 12 | [`program-robots/kingdom-py`](../games/program-robots/kingdom-py.md) · [`program-robots/craftomation-101`](../games/program-robots/craftomation-101.md) · [`program-robots/exapunks`](../games/program-robots/exapunks.md) | game-logic/program | 🥉 |
| `symmetric-map-generation` | Симетрична карта для чесного старту | 12 | [`program-robots/bot-arenas`](../games/program-robots/bot-arenas.md) · [`maze-arcade/entombed`](../games/maze-arcade/entombed.md) · [`program-robots/ai-challenge-ants`](../games/program-robots/ai-challenge-ants.md) | levels/generation | 🥉 |
| `town-hub` | Місто-хаб між походами | 12 | [`roguelike/tangledeep`](../games/roguelike/tangledeep.md) · [`tactics/pit-people`](../games/tactics/pit-people.md) · [`roguelike/azure-dreams`](../games/roguelike/azure-dreams.md) | interface/menus | 🌳 |
| `xp-level-up` | Підвищення рівня за накопичений досвід | 12 | [`hidden-deduction/dragonsweeper`](../games/hidden-deduction/dragonsweeper.md) · [`dig-gravity/10key-survival`](../games/dig-gravity/10key-survival.md) · [`maze-arcade/bombergirl`](../games/maze-arcade/bombergirl.md) | entities/state | 🥉 |
| `bridge-cell` | Клітина-міст з двома каналами | 11 | [`connect-rotate/flow-free`](../games/connect-rotate/flow-free.md) · [`grid-platformer/magicube`](../games/grid-platformer/magicube.md) · [`pencil-logic/nagenawa`](../games/pencil-logic/nagenawa.md) | entities/interact | 🥉 |
| `collectible-secrets` | Прихована колекційка в рівні | 11 | [`thinky/paper-trail`](../games/thinky/paper-trail.md) · [`dig-gravity/oxrox`](../games/dig-gravity/oxrox.md) · [`grid-platformer/elechead`](../games/grid-platformer/elechead.md) | levels/progression | ☘️ |
| `drag-build-line` | Тягни — будуй лінію з автопідбором форми | 11 | [`build-sim/openttd-rails`](../games/build-sim/openttd-rails.md) · [`build-sim/a-train`](../games/build-sim/a-train.md) · [`build-sim/caesar-3`](../games/build-sim/caesar-3.md) | interface/input | 🥉 |
| `edge-matching` | Зіставлення країв сусідніх плиток | 11 | [`build-sim/dorfromantik`](../games/build-sim/dorfromantik.md) · [`board-digital/beacon-patrol`](../games/board-digital/beacon-patrol.md) · [`push-slide/landflip`](../games/push-slide/landflip.md) | entities/legality | 🌳 |
| `equip-loadout` | Екіпіровка обмеженої кількості пасивних бонусів перед рівнем | 11 | [`word-number/bookworm-adventures`](../games/word-number/bookworm-adventures.md) · [`falling-match/battle-chef-brigade`](../games/falling-match/battle-chef-brigade.md) · [`roguelike/fatal-labyrinth`](../games/roguelike/fatal-labyrinth.md) | game-logic/economy | 🌳 |

## 30 найбільших повернень у каталог

«Додано» рахує ігри, де картка досі не мала позначки без плюса.

| Картка | Тегів із плюсом | Ігор із цими тегами | Додано | Разом |
|---|---:|---:|---:|---:|
| `grid-hex` · Гексагональна | 1 | 69 | 69 | 69 |
| `undo-redo` · Undo/redo ходів гри | 1 | 65 | 65 | 265 |
| `bonus-stage` · Бонусний рівень | 1 | 22 | 22 | 22 |
| `view-first-person` · Від першої особи | 3 | 19 | 19 | 19 |
| `world-map` · Мапа світу з вузлами-рівнями | 1 | 19 | 19 | 193 |
| `move-limit` · Ліміт ходів на рівень | 5 | 18 | 16 | 62 |
| `cursor-place` · Поставити обʼєкт курсором на вільну клітину | 1 | 17 | 13 | 120 |
| `chain-reaction` · Каскад і ланцюг | 1 | 16 | 16 | 111 |
| `permadeath` · Смерть стирає збереження | 1 | 15 | 15 | 109 |
| `wrap-edges` · Замкнене поле | 2 | 15 | 15 | 92 |
| `seed-share` · Показати/ввести seed рівня | 1 | 14 | 14 | 55 |
| `dig-terrain` · Копання: земля → порожня клітина | 1 | 13 | 13 | 76 |
| `dot-mark` · Позначки-нагадування на клітині | 1 | 13 | 13 | 50 |
| `level-exchange` · Обмін рівнями | 2 | 13 | 4 | 112 |
| `move-notation` · Запис ходів у нотації | 1 | 13 | 13 | 60 |
| `n-in-a-row-win` · Перемога лінією з N | 1 | 13 | 13 | 13 |
| `tile-rotate` · Поворот плитки | 1 | 13 | 13 | 58 |
| `fog-of-war` · Туман війни | 2 | 11 | 11 | 118 |
| `hunger-clock` · Голод як таймер | 1 | 11 | 11 | 49 |
| `extra-life-threshold` · Життя за пороги очок | 1 | 10 | 10 | 52 |
| `grid-graph` · Граф (точки й лінії) | 3 | 10 | 10 | 10 |
| `polyomino-placement` · Викладання поліоміно на сітку | 1 | 10 | 10 | 51 |
| `rule-variants` · Конструктор варіантів правил | 1 | 10 | 10 | 174 |
| `step-execution` · Покрокове виконання з підсвіткою команди | 1 | 10 | 10 | 52 |
| `code-editor-window` · Редактор програми | 1 | 9 | 9 | 45 |
| `grow-on-eat` · Ріст від їжі | 2 | 9 | 9 | 9 |
| `piece-rotate-flip` · Поворот фігури чи плитки | 1 | 9 | 9 | 73 |
| `status-effects` · Статуси зі стеками й тіком | 2 | 9 | 7 | 168 |
| `tower-range` · Радіус/форма дії вежі | 1 | 9 | 9 | 39 |
| `command-program` · Програма команд для сутності | 1 | 8 | 8 | 57 |

## Кандидати у слоти

Для кожного значення збережено власний id. Під час імпорту можна зберегти, наприклад, і картку штовхання, і її ознаку «рухає ланцюг».

| Батьківська картка або кластер | Значення зі спостереження | Ігор |
|---|---|---:|
| `action-points` | `saved-action-points` · Перенесення невитрачених очок дій | 1 |
| `ai-opponent` | `ai-expectimax` · AI з вузлами випадковості (кидки) | 2 |
| `ai-opponent` | `hunt-target-ai` · AI полювання/добивання | 1 |
| `button-toggle` | `pressure-plate` · Що мусить стояти на плиті та чи треба утримувати натиск | 21 |
| `button-toggle` | `inverted-plate` · Активний стан плити без навантаження | 1 |
| `button-toggle` | `piece-specific-plate` · Тип фігури, яка може натиснути плиту | 1 |
| `chase-bfs` | `pathfinder-penalties` · Вартість шляху зі штрафами | 1 |
| `chase-player` | `target-preference` · Пріоритет цілі за типом | 1 |
| `collect-quota` | `multi-resource-quota` · Квота кількох видів ресурсів | 1 |
| `coverage-area` | `road-distance-range` · Дальність сутності по дорожньому графу | 1 |
| `day-night-cycle` | `day-night-hazard` · Небезпеки, активні лише вночі | 1 |
| `destructible-blocks` | `multi-hit-block` · Блок з міцністю | 6 |
| `explode-area` | `piece-pattern-blast` · Вибух за патерном шахової фігури | 1 |
| `fill-hole` | `typed-fill` · Тип заповнювача ↔ тип ями | 1 |
| `gravity-fall` | `segment-support` · Опора будь-якою клітиною тіла | 5 |
| `gravity-fall` | `buoyant-rise` · Обʼєкт падає вгору | 3 |
| `hand-limit` | `hand-limit-discard` · Наслідок перевищення ліміту карт | 2 |
| `hand-limit` | `objective-hand-limit` · Ліміт карт цілей | 1 |
| `hint-limited` | `hint-reveal` · Що відкриває підказка і чи потрібен ліміт | 28 |
| `hint-limited` | `hint-tokens` · Джерело поповнення ліміту підказок | 1 |
| `hp-damage` | `body-as-hp` · Довжина тіла = здоровʼя | 1 |
| `hunger-clock` | `food-regen-fuel` · «Їжа живить регенерацію | 1 |
| `hunger-clock` | `fuel-tank` · Паливо як таймер рейсу з заправкою | 1 |
| `inertia-slide` | `log-roll-side` · Обʼєкт котиться до упору лише поперек своєї осі | 1 |
| `inventory` | `shaped-items` · Предмети-фігури в сітці інвентаря | 6 |
| `inventory-limit` | `carriage-capacity` · Місткість носія | 2 |
| `key-and-door` | `key-opens-door-on-eat` · Ключ відчиняє свої двері одразу | 1 |
| `key-and-door` | `numbered-key-door` · Двері з номером, ключ із тим самим номером | 1 |
| `knockback` | `mass-knockback` · Дальність відкидання за масою | 1 |
| `knockback` | `shockwave-knockback` · Область відкидання навколо вибуху | 1 |
| `knockback` | `shot-knockback` · Постріл відштовхує ціль | 1 |
| `leaderboard` | `monthly-reset-leaderboard` · Період скидання таблиці | 2 |
| `level-par` | `stars-rating` · Що саме дає зірки наприкінці рівня | 15 |
| `line-clear` | `mono-color-row-clear` · Колір як додаткова умова зникнення ряду | 1 |
| `line-match-clear` | `row-extension-clear` · Ряд знімається з продовженнями | 1 |
| `line-of-sight-attack` | `aim-blocks-sight` · Приціл закриває ворогові лінію зору | 1 |
| `move-limit` | `turn-limit-objectives` · Яку ціль треба виконати до останнього ходу | 10 |
| `move-limit` | `floor-turn-limit` · Окремий бюджет ходів поверху | 2 |
| `move-timer` | `turn-time-limit` · На що відведено час одного ходу | 16 |
| `multi-cell-size` | `axis-locked-move` · Рух лише вздовж власної осі | 7 |
| `neighbor-count-clue` | `avatar-mine-detector` · Детектор сусідніх мін для аватара | 1 |
| `neighbor-count-clue` | `same-color-count-clue` · Число рахує клітинки кольору самої підказки в околі | 1 |
| `one-way-cell` | `one-way-tunnel` · Односторонній тунель крізь стіну | 1 |
| `orientation-state` | `roll-block` · Перекочування бруска | 10 |
| `orientation-state` | `log-roll-tip` · Котити або перекидати | 1 |
| `pull-object` | `hook-pull` · Гак: тягнення по лінії | 1 |
| `push-object` | `push-chain` · Скільки об’єктів можна зсунути одним поштовхом | 54 |
| `push-object` | `collision-damage` · Шкода від зіткнення при поштовху | 6 |
| `push-object` | `height-gated-push` · Поштовх лише з рівня на 1 нижче | 1 |
| `push-object` | `majority-push` · Штовхання чисельною перевагою | 1 |
| `restart-level` | `hold-to-restart` · Рестарт після утримання кнопки | 7 |
| `shop-catalog` | `rising-price-shop` · Ціна росте з кожною покупкою | 2 |
| `stick-together` | `valence-bonds` · Валентність: ліміт звʼязків на сутності | 4 |
| `stick-together` | `merge-into-body` · Злиття в одне багатоклітинне тіло назавжди | 1 |
| `tile-merge` | `merge-tiers` · Злиття в старший рівень до межі | 1 |
| `time-wego` | `simultaneous-hidden-orders` · Видимість наказів до спільного виконання | 24 |
| `undo-redo` | `solve-into-undo` · Чи зберігається команда розв’язувача в історії | 16 |
| `undo-redo` | `undo-through-restart` · Чи входить рестарт до історії ходів | 13 |
| `undo-redo` | `undo-after-death` · Чи доступне скасування після смерті | 4 |
| `undo-redo` | `undo-immune-objects` · Які сутності зберігають свій стан після відкату | 4 |
| `undo-redo` | `per-room-undo` · Межі історії в межах кімнати | 1 |
| `undo-step` | `undo-last-push` · Одиниця скасування — останній поштовх | 1 |
| `undo-step` | `undo-limited` · Глибина історії скасування | 1 |

## Де проходить межа

- Крок симуляції клітинного автомата не гарантує, що у гри є програма з підсвічуванням поточної команди. Тому `step-run-speed` і `step-execution` мають різні ідентифікатори.
- Випадкова карта з колоди змінює руку. Натомість карта події може одразу змінити поле. Спільного слова «колода» для об’єднання недостатньо.
- Утримання натискної плити, скасування смерті й рестарт як крок історії можуть бути значеннями слотів. У цих випадках втрата сирого тегу прибрала б важливу різницю між іграми.
- У 1211 кластерах залишено `sure: false`. У [таблиці доказів](mechanic-evidence.tsv) є гра, підстава рішення й вихідний опис для кожного тегу. Коли шапка дає лише назву, це позначено окремо.
- Частоти вимірюють те, що помітили автори корпусу. Вони не оцінюють поширеність механіки в усіх іграх.
