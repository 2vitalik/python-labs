# Вікна, елементи екрана і можливості гри

Шапка і секція «Пропозиції до словників» об’єднані за грою. Підписи з аргументами збережено серед початкових форм. Однакові назви в різних полях правила мають окремі значення.

| Тип | Вихідних форм | Кластерів | Є в коді або словнику | Нових у ≥3 іграх |
|---|---:|---:|---:|---:|
| window | 846 | 845 | 22 | 80 |
| ui | 1794 | 1794 | 50 | 126 |
| feature | 1180 | 1180 | 52 | 61 |

## Окремі вікна

| Слово | Як вжито | Ігор | Де описано | Приклад |
|---|---|---:|---|---|
| `map-window` | Карта світу/підземелля на весь екран (мінікарта — HUD). | 35 | словник | [`tower-lanes/inscryption`](../games/tower-lanes/inscryption.md) |
| `deck-builder` | Екран для зміни складу колоди. | 27 | пропозиція | [`tactics/warhammer-underworlds`](../games/tactics/warhammer-underworlds.md) |
| `message-screen` | Окремий екран для текстового повідомлення гравцеві. | 18 | пропозиція | [`thinky/lock-and-pin`](../games/thinky/lock-and-pin.md) |
| `round-summary` | Підсумки завершеного раунду. | 18 | пропозиція | [`board-digital/avenue`](../games/board-digital/avenue.md) |
| `splash-screen` | Заставка/лого. | 18 | словник | [`thinky/isaac-conservation-of-momentum`](../games/thinky/isaac-conservation-of-momentum.md) |
| `params-dialog` | Діалог вибору параметрів задачі. | 17 | пропозиція | [`pencil-logic/shikaku`](../games/pencil-logic/shikaku.md) |
| `character-select` | Вибір персонажа/загону/фігур. | 16 | словник | [`tower-lanes/emberward`](../games/tower-lanes/emberward.md) |
| `loadout-select` | Екран вибору спорядження або набору дій. | 16 | пропозиція | [`tower-lanes/arknights`](../games/tower-lanes/arknights.md) |
| `bonus-round` | Бонус-екран між сценами. | 15 | пропозиція | [`maze-arcade/devil-world`](../games/maze-arcade/devil-world.md) |
| `choice-window` | Вибір 1 з N карт. | 15 | пропозиція | [`tower-lanes/the-bazaar`](../games/tower-lanes/the-bazaar.md) |
| `game-id-dialog` | Діалог для введення або копіювання ідентифікатора головоломки. | 15 | пропозиція | [`pencil-logic/futoshiki`](../games/pencil-logic/futoshiki.md) |
| `crafting-window` | Дослідження й алхімія. | 13 | пропозиція | [`roguelike/requiem-of-reuinis`](../games/roguelike/requiem-of-reuinis.md) |
| `match-setup` | Кількість гравців і хто AI. | 13 | пропозиція | [`connect-rotate/tsuro`](../games/connect-rotate/tsuro.md) |
| `mode-select` | Вибір режиму (класика / на час / нескінченний). | 13 | словник | [`push-slide/sliding-tile-permutation`](../games/push-slide/sliding-tile-permutation.md) |
| `research-window` | Вибір технології. | 13 | пропозиція | [`roguelike/dungeon-of-the-endless`](../games/roguelike/dungeon-of-the-endless.md) |
| `inventory-window` | Інвентар/спорядження (роглайки). | 12 | словник | [`roguelike/rogue`](../games/roguelike/rogue.md) |
| `code-editor` | Тут у формі слотів. | 11 | пропозиція | [`program-robots/lightbot`](../games/program-robots/lightbot.md) |
| `replay-viewer` | (= ⏳ `replay-window`, тут головне вікно жанру). | 11 | пропозиція | [`program-robots/kaggle-hungry-geese`](../games/program-robots/kaggle-hungry-geese.md) |
| `upgrade-window` | Вибір апгрейда між хвилями/рівнями (Vampire Survivors, PvZ-карта). | 11 | словник | [`build-sim/backpack-hero`](../games/build-sim/backpack-hero.md) |
| `variant-select` | Вибір національного варіанта. | 11 | пропозиція | [`chess-abstract/checkers`](../games/chess-abstract/checkers.md) |
| `metric-histograms` | Гістограми лідерборду. | 10 | пропозиція | [`program-robots/abi-dos`](../games/program-robots/abi-dos.md) |
| `puzzle-info` | Вікно з відомостями про поточну головоломку. | 10 | пропозиція | [`pencil-logic/arofuro`](../games/pencil-logic/arofuro.md) |
| `character-sheet` | Витрата досвіду на навички/здібності. | 9 | пропозиція | [`roguelike/sil`](../games/roguelike/sil.md) |
| `dialogue-window` | Діалог/катсцена. | 9 | словник | [`tactics/spybot-nightfall`](../games/tactics/spybot-nightfall.md) |
| `skill-tree` | Дерево мета-прогресу. | 9 | пропозиція | [`build-sim/the-king-is-watching`](../games/build-sim/the-king-is-watching.md) |
| `codex-window` | Бестіарій/енциклопедія елементів гри (!) — донор для «паспорта гри» | 7 | словник | [`roguelike/magic-tower`](../games/roguelike/magic-tower.md) |
| `battle-screen` | Окремий екран прямого бою двох загонів. | 6 | пропозиція | [`tactics/bahamut-lagoon`](../games/tactics/bahamut-lagoon.md) |
| `card-zoom` | Збільшене зображення карти, на якому можна прочитати її властивості. | 6 | пропозиція | [`board-digital/sagrada`](../games/board-digital/sagrada.md) |
| `character-create` | Екран створення нового персонажа. | 6 | пропозиція | [`roguelike/dungeon-hack`](../games/roguelike/dungeon-hack.md) |
| `collection-window` | Колекція зібраних сутностей з рівнями. | 6 | пропозиція | [`word-number/alphabear`](../games/word-number/alphabear.md) |
| `editor-window` | Редактор рівнів. | 6 | словник | [`grid-platformer/catrap`](../games/grid-platformer/catrap.md) |
| `level-password` | Вхід на рівень за паролем/кодом (Chip's Challenge, старі консолі). | 6 | словник | [`push-slide/adventures-of-lolo`](../games/push-slide/adventures-of-lolo.md) |
| `puzzle-select` | Сітка пазлів з позначками «розвʼязано» (банк пазлів). | 6 | словник | [`push-slide/rush-hour`](../games/push-slide/rush-hour.md) |
| `scenario-briefing` | Історична довідка й умови сценарію. | 6 | пропозиція | [`tactics/memoir-44`](../games/tactics/memoir-44.md) |
| `swap-dialog` | Вікно вибору, чи обмінятися сторонами після початкового ходу. | 6 | пропозиція | [`chess-abstract/tumbleweed`](../games/chess-abstract/tumbleweed.md) |

## Елементи екрана

| Слово | Як вжито | Ігор | Де описано | Приклад |
|---|---|---:|---|---|
| `card-hand` | Панель з картами поточної руки. | 27 | пропозиція | [`board-digital/culdcept`](../games/board-digital/culdcept.md) |
| `score-preview` | Попередній показ очок за заплановану дію. | 18 | пропозиція | [`build-sim/islanders`](../games/build-sim/islanders.md) |
| `range-circle` | Позначення радіуса дії навколо об’єкта. | 15 | пропозиція | [`tower-lanes/arknights`](../games/tower-lanes/arknights.md) |
| `dice-tray` | Область із доступними або кинутими кубиками. | 13 | пропозиція | [`tactics/memoir-44`](../games/tactics/memoir-44.md) |
| `move-counter` | 🔥 (ходи / ліміт). | 12 | словник | [`falling-match/samegame-flood`](../games/falling-match/samegame-flood.md) |
| `deck-counter` | Кількість карт, що лишилися в колоді. | 11 | пропозиція | [`board-digital/flamme-rouge`](../games/board-digital/flamme-rouge.md) |
| `turn-order-bar` | Черга учасників, які виконуватимуть ходи. | 11 | пропозиція | [`tactics/kings-bounty-the-legend`](../games/tactics/kings-bounty-the-legend.md) |
| `hand-slots` | Ліва/права рука. | 10 | пропозиція | [`roguelike/dungeons-of-daggorath`](../games/roguelike/dungeons-of-daggorath.md) |
| `hit-chance` | (шанс над ціллю). | 10 | пропозиція | [`roguelike/doomrl`](../games/roguelike/doomrl.md) |
| `phase-indicator` | Поточна з 8 фаз. | 10 | пропозиція | [`tactics/squad-leader`](../games/tactics/squad-leader.md) |
| `piece-tray` | Лоток фігур, з яких можна обрати фігуру для викладання. | 10 | пропозиція | [`chess-abstract/cathedral`](../games/chess-abstract/cathedral.md) |
| `generation-counter` | Номер покоління. | 9 | пропозиція | [`build-sim/elementary-cellular-automata`](../games/build-sim/elementary-cellular-automata.md) |
| `action-pips` | ОД обраної фігури. | 8 | пропозиція | [`tactics/heroquest-space-hulk`](../games/tactics/heroquest-space-hulk.md) |
| `clue-list` | Списки Inward/Outward. | 8 | пропозиція | [`word-number/spiral-puzzle`](../games/word-number/spiral-puzzle.md) |
| `conflict-highlight` | Червоне порушення. | 8 | словник | [`pencil-logic/tatham-collection`](../games/pencil-logic/tatham-collection.md) |
| `dice-result` | Результат кидка. | 8 | пропозиція | [`hidden-deduction/clue-the-great-museum-caper`](../games/hidden-deduction/clue-the-great-museum-caper.md) |
| `mana-bar` | Запас і приріст мани. | 8 | пропозиція | [`tower-lanes/rogue-tower`](../games/tower-lanes/rogue-tower.md) |
| `opponent-boards` | (є 🔥). | 8 | пропозиція | [`tower-lanes/random-dice`](../games/tower-lanes/random-dice.md) |
| `path-preview` | (підсвітка броні). | 8 | словник | [`build-sim/openttd-rails`](../games/build-sim/openttd-rails.md) |
| `stack-view` | Стоси на клітинах. | 8 | пропозиція | [`board-digital/camel-up`](../games/board-digital/camel-up.md) |
| `value-popup-menu` | Спливне меню біля клітини для вибору її значення. | 8 | пропозиція | [`pencil-logic/ziegelmauer`](../games/pencil-logic/ziegelmauer.md) |
| `word-preview` | Рядок вводу слова з × і ▷. | 8 | пропозиція | [`word-number/daves-word-game`](../games/word-number/daves-word-game.md) |
| `hp-bar` | (числом). | 7 | словник | [`maze-arcade/gauntlet`](../games/maze-arcade/gauntlet.md) |
| `inventory-bar` | Сітка предметів у HUD. | 7 | словник | [`maze-arcade/chips-challenge`](../games/maze-arcade/chips-challenge.md) |
| `map-overlay` | Додатковий шар даних поверх карти. | 7 | пропозиція | [`build-sim/cities-skylines-zoning`](../games/build-sim/cities-skylines-zoning.md) |
| `on-screen-keyboard` | Екранна клавіатура зі станами. | 7 | пропозиція | [`word-number/xordle`](../games/word-number/xordle.md) |
| `reachable-highlight` | Підсвічування клітин, до яких можна дістатися. | 7 | пропозиція | [`board-digital/labyrinth`](../games/board-digital/labyrinth.md) |
| `solved-frame` | Рамка навколо поля як сигнал розвʼязку. | 7 | пропозиція | [`pencil-logic/suraido`](../games/pencil-logic/suraido.md) |
| `status-line` | (два рядки статусу). | 7 | пропозиція | [`roguelike/nethack`](../games/roguelike/nethack.md) |
| `target-score` | Ціль раунду поруч із сумою. | 7 | пропозиція | [`word-number/beyond-words`](../games/word-number/beyond-words.md) |
| `discard-pile` | Автор пропонує слово «discard-pile». Значення потребує звіряння з правилом у файлі гри. | 6 | пропозиція | [`board-digital/sequence`](../games/board-digital/sequence.md) |
| `found-words-list` | Списки слів кожного гравця. | 6 | пропозиція | [`word-number/balda`](../games/word-number/balda.md) |
| `height-badge` | Число рівня на гексі. | 6 | пропозиція | [`board-digital/taluva`](../games/board-digital/taluva.md) |
| `instruction-highlight` | Підсвітка поточної інструкції. | 6 | пропозиція | [`program-robots/karel`](../games/program-robots/karel.md) |
| `live-ranking` | Поточний порядок верблюдів. | 6 | пропозиція | [`board-digital/camel-up`](../games/board-digital/camel-up.md) |

## Можливості гри

| Слово | Як вжито | Ігор | Де описано | Приклад |
|---|---|---:|---|---|
| `permadeath` | Загибель героя остаточна (перемикач на старті). | 17 | пропозиція | [`tactics/fort-triumph`](../games/tactics/fort-triumph.md) |
| `mode-coop` | Кооп і змагання в одній партії. | 14 | словник | [`maze-arcade/wizard-of-wor`](../games/maze-arcade/wizard-of-wor.md) |
| `undo` | Автор пропонує слово «undo». Значення потребує звіряння з правилом у файлі гри. | 14 | словник | [`push-slide/ice-sliding-puzzles`](../games/push-slide/ice-sliding-puzzles.md) |
| `solution-metrics` | Метрики розвʼязку як рахунок. | 13 | пропозиція | [`program-robots/block-machine`](../games/program-robots/block-machine.md) |
| `level-editor` | Збереження на зовнішній носій (касета/дискета). | 10 | словник | [`grid-platformer/wrecking-crew`](../games/grid-platformer/wrecking-crew.md) |
| `bot-upload` | Автор пропонує слово «bot-upload». Значення потребує звіряння з правилом у файлі гри. | 9 | пропозиція | [`program-robots/lux-ai`](../games/program-robots/lux-ai.md) |
| `fast-travel` | Переміщення між відкритими точками. | 9 | пропозиція | [`thinky/a-monsters-expedition`](../games/thinky/a-monsters-expedition.md) |
| `seed-input` | Ввести seed вручну. | 9 | словник | [`roguelike/dungeon-hack`](../games/roguelike/dungeon-hack.md) |
| `custom-rules` | Перемикачі правил. | 8 | словник | [`chess-abstract/checkers`](../games/chess-abstract/checkers.md) |
| `handicap` | Слабшому додаткові фішки. | 8 | пропозиція | [`chess-abstract/gipf`](../games/chess-abstract/gipf.md) |
| `meta-progression` | ⏳, вжито. | 8 | словник | [`roguelike/crypt-of-the-necrodancer`](../games/roguelike/crypt-of-the-necrodancer.md) |
| `world-map` | Автор пропонує слово «world-map». Значення потребує звіряння з правилом у файлі гри. | 8 | словник | [`falling-match/candy-crush`](../games/falling-match/candy-crush.md) |
| `card-collection` | Збережена колекція карт гравця. | 7 | пропозиція | [`tower-lanes/mega-man-battle-network`](../games/tower-lanes/mega-man-battle-network.md) |
| `league-promotion` | Автор пропонує слово «league-promotion». Значення потребує звіряння з правилом у файлі гри. | 7 | пропозиція | [`program-robots/codingame-olymbits`](../games/program-robots/codingame-olymbits.md) |
| `mode-sandbox` | Автор пропонує слово «mode-sandbox». Значення потребує звіряння з правилом у файлі гри. | 7 | словник | [`build-sim/cell-machine`](../games/build-sim/cell-machine.md) |
| `new-game-plus` | Перенесення загону в нове проходження. | 7 | пропозиція | [`tactics/disgaea`](../games/tactics/disgaea.md) |
| `roster-carryover` | (з Wesnoth) — ліга. | 7 | пропозиція | [`tactics/blood-bowl`](../games/tactics/blood-bowl.md) |
| `run-map` | Карта вузлів забігу (Slay the Spire-подібна). | 7 | пропозиція | [`tower-lanes/inscryption`](../games/tower-lanes/inscryption.md) |
| `workshop` | Обмін рівнями через Steam Workshop. | 7 | пропозиція | [`roguelike/quasimorph`](../games/roguelike/quasimorph.md) |
| `agent-api` | Програмний інтерфейс, через який керувальний агент отримує стан гри й передає дію. | 6 | пропозиція | [`program-robots/gvgai`](../games/program-robots/gvgai.md) |
| `gif-export` | Запис GIF розвʼязку. | 6 | пропозиція | [`program-robots/abi-dos`](../games/program-robots/abi-dos.md) |
| `operator-settings` | DIP-налаштування. | 6 | пропозиція | [`maze-arcade/space-invaders`](../games/maze-arcade/space-invaders.md) |
| `puzzle-bank` | Оцінка відносно мінімуму, колода карток. | 6 | словник | [`push-slide/rush-hour`](../games/push-slide/rush-hour.md) |
| `share-code` | (посилання на розстановку). | 6 | словник | [`build-sim/clash-of-clans-base`](../games/build-sim/clash-of-clans-base.md) |
| `view-toggle` | Перемикання камери 3/4 ↔ згори. | 6 | пропозиція | [`push-slide/after-light-fades`](../games/push-slide/after-light-fades.md) |
| `daily-attempts` | Ліміт спроб щоденного пазла. | 5 | пропозиція | [`word-number/pile-up-poker`](../games/word-number/pile-up-poker.md) |
| `hard-mode` | Опційне посилення правил. | 5 | пропозиція | [`word-number/wordle`](../games/word-number/wordle.md) |
| `hint` | Підказка без ліміту, аж до автопроходження. | 5 | словник | [`push-slide/sumoo`](../games/push-slide/sumoo.md) |
| `local-referee` | Автор пропонує слово «local-referee». Значення потребує звіряння з правилом у файлі гри. | 5 | пропозиція | [`program-robots/robot-rumble`](../games/program-robots/robot-rumble.md) |
| `mode-versus` | Командний PvP. | 5 | словник | [`tower-lanes/legion-td`](../games/tower-lanes/legion-td.md) |
| `photo-mode` | Режим знімання поля гри. | 5 | пропозиція | [`dig-gravity/grain`](../games/dig-gravity/grain.md) |
| `stars-rating` | = корони. | 5 | словник | [`grid-platformer/boxboy`](../games/grid-platformer/boxboy.md) |
| `streaks` | Автор пропонує слово «streaks». Значення потребує звіряння з правилом у файлі гри. | 5 | словник | [`roguelike/868-hack`](../games/roguelike/868-hack.md) |
| `auto-check` | Автор пропонує слово «auto-check». Значення потребує звіряння з правилом у файлі гри. | 4 | словник | [`pencil-logic/fillomino`](../games/pencil-logic/fillomino.md) |
| `boosters` | Одноразові інструменти поза правилами за валюту. | 4 | пропозиція | [`dig-gravity/pocket-mine`](../games/dig-gravity/pocket-mine.md) |

## Межі зведення

- Екран добору спорядження, віджет руки та можливість збирати колоду мають різні місця в описі гри. Перенесення з одного типу в інший потребує перевірки інтерфейсу.
- Підсумок раунду може з’являтися багато разів за партію. Фінальний екран і підсумок раунду краще залишити окремими значеннями.

Повний склад кожного кластера й приклади зберігаються в [clusters.yaml](clusters.yaml).
