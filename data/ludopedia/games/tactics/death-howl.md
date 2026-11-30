---
title: Death Howl
slug: death-howl
aka: [Виття смерті]
family: tactics
also: []
klass: avatar
axes:
  field: square
  time: turn
  opponent: ai
  info: partial
  random: runtime
  goal: state
year: 2025
platforms: [PC, Switch, PS5, Xbox Series]
links:
  - {kind: other, url: "https://www.screenhype.co.uk/how-to-play-death-howl-a-beginners-guide/", best: true, note: "правила бою: 5 мани, рух як тура по 1 мані, скидання руки, Doomed, стартові карти з цінами, гаї, Death Howls, тотеми, знаки мапи"}
  - {kind: steam, url: "https://store.steampowered.com/app/2825880/Death_Howl/", note: "160+ карт, архетипи, тотеми, 4 царства / 13 регіонів, 30+ видів ворогів; демо"}
  - {kind: wiki, url: "https://en.wikipedia.org/wiki/Death_Howl", note: "енергія на рух і карти, крафт з ресурсів ворогів, механіки царств, дати й порти"}
  - {kind: other, url: "https://intoindiegames.com/walkthroughs/tips-tricks/death-howl-7-essential-combat-tips/", note: "вибір стартової клітини, Spirit Cards, Echo, Backstab, отрута, заморозка, знак «!», слоти тотемів"}
  - {kind: other, url: "https://noobfeed.com/articles/death-howl-how-to-build-a-deck", note: "колода 15–20 карт, 20 збережених колод, перетасовка скидання, Exhaust"}
  - {kind: other, url: "https://noobfeed.com/articles/death-howl-how-to-use-cards-effectively", note: "ключові слова First / Still / Last"}
  - {kind: other, url: "https://noobfeed.com/articles/death-howl-how-to-defeat-enemies", note: "отрута стеками; павук, равлик, щука — поведінка"}
  - {kind: other, url: "https://noobfeed.com/articles/death-howl-guide-use-totems-escape-cards", note: "тотеми: слоти, приклади ефектів; квест-карти"}
  - {kind: other, url: "https://noobfeed.com/articles/death-howl-advance-the-progress-tree", note: "дерево царства, шкала царства, Spirit Cards"}
  - {kind: other, url: "https://www.neonlightsmedia.com/blog/death-howl-tips-tricks-guide", note: "гай конвертує Death Howls у Teardrops, карти старих царств дорожчі, Realmless"}
  - {kind: official, url: "https://blog.playstation.com/2026/02/16/how-open-world-soulslike-deckbuilder-death-howl-was-built/", note: "Розробник пояснює бій та наслідки смерті"}
stage: v1
coverage: 60
mechanics: [move-4dir, impassable-cells, hp-damage, status-effects, temporary-modes, melee-vs-ranged, line-of-sight-attack, threat-range, telegraphed-intents, hover-highlight, destroy-all-enemies, spawner-entity, checkpoint, respawn, map-window, game-screen, +action-points, +deck-draw, +deck-builder, +card-keywords, +junk-cards, +knockback, +retaliation, +facing-hit-bonus, +status-stacks, +crafting-recipes, +skill-tree, +equip-loadout, +deployment-phase, +fast-travel-points, +overworld-travel, +boss-fight, +spirit-card-on-kill, +dynamic-card-cost, +rest-resets-world, +realm-card-cost, +realm-gauge, +poison-trail, +quest-card-burden]
proposes: ["+trigger:attacked", "+effect:draw_card", "+effect:discard", "+effect:sacrifice_card", "+effect:exchange", "+cond:cost", "+role:card", "+window:deck-editor", "+window:craft-window", "+window:skill-tree", "+window:start-position", "+ui:pile-counters", "+ui:intent-alert", "+feature:fast-travel", "+feature:rest-reset", "+axis:session"]
author: opus
date: 2026-11-23
---

# Death Howl — колодобудівна тактика одного героя: 5 мани на хід ділиш між кроками по сітці й картами

## Суть
Мисливиця Ро йде у світ духів по мертвого сина. Бій — квадратна сітка проти 1–4 духів; кожен хід є 5 мани, які гравець ділить між кроками (1 клітина = 1 мана, лише по прямій) і картами з руки; уся рука наприкінці ходу скидається. Поза боєм — відкрита мапа царств із «soulslike»-структурою: гаї-чекпойнти, після відпочинку вороги відроджуються, а нагороди з них (Death Howls, матеріали) ідуть на крафт карт і дерево навичок. Незвичне — таймінгові ключові слова карт (First / Still / Last), вартість, що залежить від стану ходу, і ціни карт, що зростають у кожному новому царстві.

## Поле і час
- Бій — квадратна сітка-арена на мапі світу; каміння й барʼєри непрохідні й блокують багато атак; вузькі проходи 2–3 клітини, кути й закутки ділять бій на частини (noobfeed, positioning).
- Перед боєм гравець обирає стартову клітину; усі вороги видно, їх можна оглянути (HP, рух, здібності); деякі бої мають кілька входів; піти до старту можна без штрафу.
- Хід гравця: 5 мани, рух лише ортогонально (як тура), діагоналі нема; таймера нема. Потім ходять духи: теж без діагоналей.
- Видимість: HP і дальність руху ворога видно під портретом, шкоду — ні; знак «!» над ворогом — він може атакувати Ро цього ходу.
- Світ: 4 царства, 13 регіонів; бої, гнізда й печери позначені на мапі; гаї — точки відпочинку й телепорту.

## Сутності
| Сутність | Роль | Параметри | Поведінка |
|---|---|---|---|
| Ро | player | HP (переходить між боями до гаю), 5 мани на хід | рух ортогонально 1 мана/клітина; грає карти; без «переду» й «спини» |
| Колода / рука / скидання | supply | колода 15–20 карт; базовий добір — 5 карт | рука добирається на старті ходу; наприкінці ходу скидається вся; вичерпану колоду поповнює перетасоване скидання |
| Карта ближньої атаки | supply | ціна, шкода | без іконки дальності — лише по сусідній клітині; варіанти — по всіх сусідах |
| Карта дальньої атаки (Aim for the Heart, Hurl Rock) | supply | ціна, мін. дальність | більшість не бʼє впритул; деякі бʼють крізь істот, по кількох цілях або весь ряд |
| Карта блоку (Block of Wood) | supply | 2 мани → 2 Block | стеки Block поглинають шкоду до HP; скинута іншою картою — теж дає Block |
| Карта поштовху (Quick Strike) | supply | 1 мана, 1 шкода | відкидає ворога на 2 клітини |
| Карта руху (Sprint) | supply | 1 мана + пожертва карти | +2 клітини руху; ламає умову Still |
| Карта з плаваючою ціною (Furious Strike, Defensive Swing) | supply | 4 − зіграні цього ходу / 3 − стеки Block | вартість рахується від стану ходу |
| Spirit Card | supply | 1–2 мани | дається за вбитого духа лише на цей хід; невикористана зникає; лікує, зсуває, знімає отруту, добиває |
| Карта з Exhaust | supply | — | грається раз за бій |
| Сміттєві карти (Doomed, Mind Glare, Blinded) | supply | — | ворог кладе в руку/колоду: Doomed не скинуто до кінця ходу → смерть; Mind Glare займає слот руки; скинути Blinded коштує мани |
| Квест-карта | supply | не рахується в ліміт колоди | поки в колоді — телепорт між гаями заборонено; на деяких — засідка |
| Тотем | supply | слоти 1 → 4 | пасивний бонус на першому ході бою або за подію (вбивство) |
| Дух ближнього бою (Skulldog…) | enemy | HP, рух N | іде ортогонально до N клітин і бʼє сусіда |
| Dreadfin | enemy | дальність | атакує здалеку |
| Gloomcroak | enemy | — | язиком притягує Ро впритул і ранить |
| Павук (Crawling Terror) | enemy | 7 HP, рух 4 | перестрибує перешкоди й істот; удар — 3 стеки отрути |
| Равлик | enemy | — | лишає отруйний слід; після удару — 5 Block до кінця ходу гравця |
| Щука (Pike) | enemy | рух 2 | на удар впритул — контратака; на дальній — ривок крізь клітину Ро зі шкодою, далі стоїть спиною |
| Цілитель / Коза | enemy | — | лікує себе, сусіда або всіх; дехто породжує лікувальника, що лікує щохід |
| Сова | enemy | — | додає Mind Glare в руку Ро |
| Дух-щит | enemy | — | дає Block усім духам на полі |
| Породжений дух | enemy | ½ HP | зʼявляється неподалік того, хто його викликав |
| Elder Spirit | boss | статистики +1–2 | інший колір, одна додаткова здібність; стереже гнізда й тотеми |
| Бос / мінібос | boss | — | кінцеві бої регіонів (?) |
| Камінь / барʼєр | static | — | непрохідний, блокує багато атак |
| Цілющий обʼєкт | object | — | удар по ньому лікує Ро |
| Отруйний слід | hazard | — | стати → отрута |
| Священний гай | static | — | відпочинок (повне HP, конвертація валюти, відродження ворогів); телепорт; колода й крафт |
| Гніздо (Nest) | zone | — | бій з елітою; переможені захисники стають картами; дає Teardrop-очки |
| Death Howls | resource | носяться з собою | за перемоги; на крафт карт; у гаю → Teardrops |
| Матеріали | resource | часто свої для царства | з ворогів, з землі й каміння на мапі, у печерах; рецепти карт і тотемів |

## Правила (КОЛИ → ЯКЩО → ТО)
- КОЛИ `level_start` → ТО `choose(start_cell)`; до старту — `custom: «вийти з бою без штрафу»`.
- КОЛИ `turn_start(player)` → ТО `counter(mana, =5)`, `custom: «добрати руку»` (+`draw_card`).
- КОЛИ `input(move, cell)` → ЯКЩО `counter(mana, >=, 1) and free(cell)` → ТО `move(player, dir)` ортогонально, `counter(mana, -1)`; діагональ — `block`.
- КОЛИ `input(play_card, card, cell)` → ЯКЩО `counter(mana, >=, cost) and in_range(player, target, range)` → ТО `counter(mana, -cost)` і ефект карти; інакше `block`.
- КОЛИ `input(play_card, melee_card)` → ЯКЩО `not in_range(player, enemy, 1)` → ТО `block`; дальня карта з мін. дальністю — навпаки, `block` впритул; ЯКЩО `not line_of_sight(player, enemy)` → `block` (камінь, барʼєр).
- КОЛИ `turn_end(player)` → ТО `custom: «уся рука йде в скидання»` (+`discard`); ЯКЩО `has(hand, doomed)` → ТО `lose`.
- КОЛИ `custom: «колода порожня, треба добрати»` → ТО `custom: «скидання перетасовується в колоду»`.
- КОЛИ `input(play_card, exhaust_card)` → ТО `custom: «карта вибуває до кінця бою»`; Echo — `custom: «карта лишається в руці»`.
- КОЛИ `input(play_card, first_card)` → ЯКЩО `counter(cards_played, ==, 0)` → ТО бонус (приклад: ціна 3, `counter(mana, +2)`); рух до неї не шкодить.
- КОЛИ `input(play_card, still_card)` → ЯКЩО `counter(tiles_moved, ==, 0)` → ТО бонус (друга атака / повернення в руку раз на хід); Sprint теж рахується як рух.
- КОЛИ `turn_end(player)` → ЯКЩО `custom: «остання зіграна карта — Last»` → ТО її ефект (Block переходить на наступний хід, +Block); рух після неї дозволено.
- КОЛИ `input(play_card, furious_strike)` → ТО `custom: «ціна = 4 − зіграні цього ходу карти»`, `damage(3)`; Defensive Swing — `custom: «ціна = 3 − стеки Block»`, `damage(3)`.
- КОЛИ `input(play_card, sprint)` → ТО `custom: «пожертвувати карту з руки»` (+`sacrifice_card`), `move(player, dir)` ×2.
- КОЛИ `input(play_card, quick_strike)` → ТО `damage(1)`, `push(enemy)` на 2 клітини геть.
- КОЛИ `after(push(a))` → ЯКЩО `occupied(cell_behind, unit) or custom: «за ним нема клітини»` → ТО `damage(n)` додатково (число — `(?)`); вороги так само штовхають Ро.
- КОЛИ `input(play_card, block_card)` → ТО `set_state(player, block, 2)`; КОЛИ `contact(attack, player)` → ЯКЩО `state(player, block)` → ТО `custom: «удар знімає стек Block замість HP»`; отрута й частина атак Block ігнорують.
- КОЛИ `contact(strike, enemy)` → ЯКЩО `facing(enemy, away)` → ТО `damage(n + backstab)` (Backstab; щука після ривку, духи з орієнтацією).
- КОЛИ `contact(poison_attack, player)` → ТО `set_state(player, poison, +k)`; КОЛИ `turn_start(player)` → ЯКЩО `state(player, poison)` → ТО `damage(stacks)`, `counter(poison, -1)` (6 стеків → 6, далі 5…).
- КОЛИ `custom: «заморозка»` → ТО `set_state(player, frozen, n)` — `block` руху на кілька ходів; Cure Poison / Cleanse → `clear_state(player, poison|frozen)`.
- КОЛИ `custom: «Weak»` → ТО `set_state(a, weak, +1)` — менше шкоди за стек; Enchant Weapon → `set_state(player, dmg_up, +1)` на наступну атаку.
- КОЛИ `died(enemy)` → ТО `give(player, spirit_card)` на цей хід; КОЛИ `turn_end(player)` → ТО `disappear(spirit_card)`.
- КОЛИ `turn_start(enemy)` → ТО `move(enemy, to)` ортогонально ≤ рух; ЯКЩО `in_range(enemy, player, 1)` (стрілець — `line_of_sight`) → ТО `damage(n)`; HP ворога не впливає на його шкоду.
- КОЛИ `custom: «Ро ударив щуку впритул»` (+`attacked`) → ТО `damage(n)` по Ро; на дальній удар — `custom: «ривок крізь клітину Ро»`, `damage(n)`, `face(pike, away)`; ЯКЩО `not free(cell_behind_player)` → ТО `block`.
- КОЛИ `custom: «равлика вдарено»` → ТО `set_state(snail, block, 5)` до кінця ходу гравця; рух равлика → `spawn_at(poison_trail, cell)`; КОЛИ `enter(player, poison_trail)` → ТО `set_state(player, poison)`.
- КОЛИ `turn_start(enemy)` → павук: `custom: «стрибок через перешкоди й істот»`; Gloomcroak: `pull(player)`, `damage(n)`; сова: `give(player, mind_glare)`; цілитель: `heal(enemy, n)`; закликач: `spawn_at(spirit, near)` з ½ HP.
- КОЛИ `contact(strike, heal_object)` → ТО `heal(player, n)`.
- КОЛИ `level_start` → ТО ефект тотема (+шкода першого ходу; `damage(1)` вогнем усім сусідам); Tree Roots: КОЛИ `died(enemy)` → ТО `set_state(player, dmg_up, +1)` до кінця ходу; інший: КОЛИ `died(enemy)` → ТО `set_state(player, block, 3)`.
- КОЛИ `counter(realm_gauge, >=, max)` → ТО здібність царства (Piercing Winds: шкала росте від Block, дає `counter(mana, +1)`).
- КОЛИ `all_gone(enemy)` → ТО `win` бою, `currency(death_howls, +n)`, `give(player, materials)` (?).
- КОЛИ `hp_zero(player)` → ТО `lose` бою, `custom: «повернення до моменту перед сутичкою; залишені Death Howls можна підібрати після відродження»`.
- КОЛИ `input(rest, grove)` → ТО `heal(player, full)`, `custom: «усі Death Howls → Teardrops, без скасування»` (+`exchange`), `respawn(all_enemies)`, `checkpoint`.
- КОЛИ `input(teleport, grove)` → ЯКЩО `has(player, quest_card)` → ТО `block`; інакше `teleport(player, grove)`.
- КОЛИ `enter(player, new_realm)` → ЯКЩО `custom: «карта з попереднього царства, не Realmless»` → ТО `custom: «ціна карти зростає»` (2 мани → 3–4).
- Перемога: у бою — не лишити духів; у грі — пройти царства до фіналу сюжету · Поразка: HP Ро = 0 або Doomed у руці наприкінці ходу · Рахунку нема: валюти Death Howls / Teardrops.

## Керування і ввід
- Миша / геймпад: клік по клітині — рух (по мані за клітину); клік по карті → ціль на полі; наведення на карту показує ефект, на ворога — HP, рух, здібності.
- Кінець ходу — кнопка (?); недограні карти пропадають.
- Перед боєм — клік по стартовій клітині; на мапі світу — вибір бою, вхід у печеру, відпочинок у гаю, телепорт.

## Вікна, меню, HUD
- `game-screen`: арена; `pocket` (рука) знизу з ціною в червоному колі в кутку карти; `action-points` (5 мани); іконки колоди (ліворуч) і скидання (праворуч) — переглядаються; `hp-bar` і щит Block над ним; під портретом ворога — HP і рух; знак «!» над ворогом, що дістане Ро; `tooltip` карт і ворогів; `end-turn-button` (?).
- `custom-window` «вибір старту» — поле з усіма ворогами, огляд кожного, вибір клітини, вихід без бою.
- `map-window` — мапа царства: червоний ромб — непереможені духи; золотий олень — гніздо (спершу відкрити); чотири зелені точки ромбом — гай; дві золоті стрілки — Ро; світло-зелений хрестик — активний квест; позначки переможених.
- `custom-window` «колода» — до 20 збережених колод, одна активна; тут же прибирається квест-карта.
- `custom-window` «крафт» — карта з матеріалів і Death Howls; тотеми з особливих матеріалів.
- `custom-window` «дерево Teardrop» — своє на кожне царство: шкала царства, гілка Spirit Cards, слоти тотемів.
- `custom-window` «тотеми» — вибір у слоти, заміна без штрафу.
- `dialogue-window` — духи з квестами.
- `main-menu`, `settings-window` — є в будь-якій ПК-грі, складу не бачила (?).
- Переходи: мапа → бій (вибір старту → бій) → мапа; мапа → гай (відпочинок / крафт / колода / дерево / телепорт).

## Фічі поза полем
- Прогресія: `world-map`-подібна відкрита мапа (4 царства, 13 регіонів), гнізда й печери з секретами, побічні квести духів; `skill-tree` на царство (Teardrops), що не переноситься в наступне.
- Гаї: `checkpoint` + `autosave`-подібний сейв, повне лікування, телепорт між відкритими гаями, `respawn` усіх ворогів — фарм Death Howls.
- Колодобудування: 160+ карт, архетипи (отрута, сила, пожертва, відплата, удар у спину, блок, рух); рідкісні карти — до 1 копії; карти Realmless без подорожчання.
- `achievements` і `cloud-save` (Steam), `localization` (10 мов), демо.
- Критика: обмежена підтримка геймпада й мало налаштувань доступності (Wikipedia).

## Варіації й родичі
- Родичі в корпусі: [fights-in-tight-spaces](fights-in-tight-spaces.md) (один герой, карти-прийоми, поштовхи), [card-hunter](card-hunter.md) (колоди на сітці), [metal-gear-acid](metal-gear-acid.md) (карти як дії на полі), [hoplite](hoplite.md) (один герой, ворог за видимим правилом), [into-the-breach](into-the-breach.md) (поштовхи й позиція), [duelyst](duelyst.md) (карти + клітини).
- Поза корпусом: Slay the Spire (енергія, скидання руки, сміттєві карти), Dark Souls (гаї-багаття, відродження ворогів, валюта з убитих).
- **Осі варіацій**: рух — з того ж пулу мани, що й карти (DH) / лише картами (FiTS) / окремий крок (Hoplite) · ціна карти — фіксована / від стану ходу / від царства · смерть — HP / карта-прокляття в руці · структура — забіг (StS, FiTS) / відкритий світ із чекпойнтами (DH).

## Цікавинки для курсу
- Спільний пул 5 мани на рух і карти, рух лише ортогонально по 1 мані — 🌳 (один лічильник, дві витрати).
- Колода / рука / скидання з повним скиданням руки й перетасовкою, ліміт 15–20 карт — 🥉.
- Таймінгові ключові слова First / Still / Last і ціна від стану ходу (Furious Strike, Defensive Swing) — 🥈: треба вести історію ходу й перераховувати ціни на кожну дію.
- Сміттєві карти ворогів: Doomed (смерть, якщо не скинуто), Mind Glare (займає слот), Blinded (скинути за ману) — 🌳.
- Реакції духів: равлик ховається за Block, щука контратакує або ривком проходить крізь Ро й підставляє спину, павук стрибає через фігури — 🥉 (таблиця «подія → реакція»).
- Гай-чекпойнт: відпочинок лікує, конвертує валюту без скасування й відроджує світ — 🥉 (стан світу + скидання до знімка).
- Ціни карт за царством + дерево навичок на кожне царство — 🌳.

## Мапа на каталог
- Є: `move-4dir` ↔ рух як тура · `impassable-cells` ↔ каміння · `hp-damage` · `status-effects` / `temporary-modes` ↔ отрута, заморозка, Weak, Block · `melee-vs-ranged` ↔ карти впритул / з мін. дальністю · `line-of-sight-attack` ↔ каміння блокує атаки · `threat-range` ↔ рух ворога під портретом · `telegraphed-intents` ↔ знак «!» · `hover-highlight` ↔ огляд карти й ворога · `destroy-all-enemies` · `spawner-entity` ↔ закликачі лікувальників · `checkpoint` + `respawn` ↔ гай · `map-window` · `game-screen`.
- **Нема** → пропозиції карток:
  - `+action-points` «Пул дій на хід» · game-logic/economy · ☘️ · {mana: 5, move_cost: 1} — є в корпусі.
  - `+deck-draw` · `+deck-builder` · `+card-keywords` · `+junk-cards` · `+knockback` · `+retaliation` · `+facing-hit-bonus` · `+status-stacks` · `+crafting-recipes` · `+skill-tree` · `+equip-loadout` · `+deployment-phase` · `+fast-travel-points` · `+overworld-travel` · `+boss-fight` — уже в корпусі.
  - `+spirit-card-on-kill` «Вбивство дає тимчасову карту на цей хід» · game-logic/economy · 🌳.
  - `+dynamic-card-cost` «Ціна карти від стану ходу» · game-logic/economy · 🌳 · {base, per: cards_played | block_stacks}.
  - `+rest-resets-world` «Відпочинок лікує й відроджує ворогів» · levels/progression · 🥉 — багаття soulslike.
  - `+realm-card-cost` «Карти старих зон дорожчають» · game-logic/economy · ☘️ · {delta}.
  - `+realm-gauge` «Шкала зони від улюбленої дії» · game-logic/score · 🌳 · {action, reward}.
  - `+poison-trail` «Ворог лишає небезпечний слід» · entities/spawn · 🌳.
  - `+quest-card-burden` «Квест-предмет у колоді забороняє телепорт» · game-logic/economy · ☘️.

## Пропозиції до словників
- `+trigger:attacked` — сутність стала ціллю атаки (щука контратакує, равлик ховається).
- `+effect:draw_card` — добрати карти в руку (не `draw` = нічия).
- `+effect:discard` — карта / уся рука йде в скидання.
- `+effect:sacrifice_card` — пожертвувати карту з руки як ціну дії (Sprint).
- `+effect:exchange` — обміняти одну валюту на іншу (Death Howls → Teardrops у гаю).
- `+cond:cost` — вистачає ресурсу на карту (мана); зараз через `counter(mana, >=, cost)`.
- `+role:card` — карта як сутність поза полем (рука, колода, тотем).
- `+window:deck-editor` — кілька збережених колод з лімітом 15–20 карт.
- `+window:craft-window` — крафт карт і предметів з матеріалів.
- `+window:skill-tree` — дерево навичок за валюту.
- `+window:start-position` — вибір стартової клітини з оглядом ворогів і правом піти.
- `+ui:pile-counters` — іконки колоди й скидання з переглядом.
- `+ui:intent-alert` — знак над ворогом «дістане тебе цього ходу» без показу клітин.
- `+feature:fast-travel` — телепорт між відкритими чекпойнтами.
- `+feature:rest-reset` — відпочинок відновлює героя й відроджує світ.
- `+axis:session` — `open-world`: бої як місця відкритого світу, без забігів.

## Джерела
- ⭐ [ScreenHype: How to Play Death Howl](https://www.screenhype.co.uk/how-to-play-death-howl-a-beginners-guide/) — 5 мани, рух як тура, скидання руки, Doomed, 6 стартових карт з цінами, вороги, гаї, Death Howls / Teardrops, тотеми, знаки мапи.
- [Steam](https://store.steampowered.com/app/2825880/Death_Howl/) — розробник The Outer Zone, видавець 11 bit studios, 160+ карт і архетипи, тотеми, 4 царства / 13 регіонів, 30+ ворогів.
- [Wikipedia](https://en.wikipedia.org/wiki/Death_Howl) — енергія на рух і карти, крафт з ресурсів, механіки царств, порти 2026, критика.
- [Into Indie Games: 7 combat tips](https://intoindiegames.com/walkthroughs/tips-tricks/death-howl-7-essential-combat-tips/) — стартова позиція, Spirit Cards, Echo / Backstab / Push / Sprint, отрута, заморозка, «!», тотеми 1→4.
- NoobFeed: [колода](https://noobfeed.com/articles/death-howl-how-to-build-a-deck) · [First/Still/Last](https://noobfeed.com/articles/death-howl-how-to-use-cards-effectively) · [вороги й отрута](https://noobfeed.com/articles/death-howl-how-to-defeat-enemies) · [тотеми й квест-карти](https://noobfeed.com/articles/death-howl-guide-use-totems-escape-cards) · [дерево царства](https://noobfeed.com/articles/death-howl-advance-the-progress-tree).
- [Neon Lights Media: tips](https://www.neonlightsmedia.com/blog/death-howl-tips-tricks-guide) — конвертація в гаю, подорожчання карт у новому царстві, Realmless.
- [Розробник пояснює бій та наслідки смерті](https://blog.playstation.com/2026/02/16/how-open-world-soulslike-deckbuilder-death-howl-was-built/).

## Непевне
- (?) Скільки шкоди поглинає один стек Block і коли Block згасає; додаткова шкода при поштовху в зайняте чи за край; бонус Backstab — чисел нема.
- (?) Хто ходить першим і в якому порядку діють духи; чи є кнопка кінця ходу.
- (?) Перемога в бою = знищити всіх духів — логічно з гайдів, дослівно не прочитано; Death Howls і матеріали — за бій чи за кожного духа.
- (?) «Overwhelmed»: один гайд — Teardrop-навичка +1/2/3 шкоди за стеки, інший — шкала царства (+1 мана в Piercing Winds за Block); можливо, одна механіка з різними наслідками в царствах.
- (?) Чи мапа світу — вільна ходьба чи сітка; назва 4-го царства; «escape cards» — є в назві гайду, змісту нема.
- (?) Огляд NoobFeed (reviews/death-howl-review) описує іншу гру (стелс-горор) — не використано.
