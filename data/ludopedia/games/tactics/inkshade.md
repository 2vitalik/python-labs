---
title: Inkshade
slug: inkshade
aka: []
family: tactics
also: [roguelike]
klass: figure
axes:
  field: hex
  time: turn
  opponent: ai
  info: partial
  random: both
  goal: state
year: 2025
platforms: [Windows]
links:
  - {kind: steam, url: "https://store.steampowered.com/app/3141310/Inkshade/", best: true, note: "трейлер і опис: покрокова тактика деревʼяних мініатюр проти істоти-гейммайстра за столом, забіги, класи фігур, вербування переможених ворогів; Studio Vezelle, 14.08.2025"}
  - {kind: other, url: "https://turnbasedlovers.com/review/inkshade-impressions/", note: "огляд: фігура ходить, потім бʼє; undo руху до атаки; стати фігур; перемога — знищити всіх або протриматись на клітині перемоги; гілляста мапа; крамниця апгрейдів; втрата рекрутів при поразці"}
  - {kind: other, url: "https://gamingfurever.com/?p=14172", note: "огляд: перший бій програшний, корабель із прихованими мініатюрами, класи й рідкісні вміння (лікування, крізь стіни), засідки в тіні, головоломки з зорями й лампою"}
  - {kind: other, url: "https://api.steampowered.com/ISteamNews/GetNewsForApp/v2/?appid=3141310&count=20&maxlength=3000", note: "Steam News: челенджі Double Pain / Unleashed / Berserk / Copycat, Monomanipulation, Journey of the Vagabond, hex site, атаки за HP, лінія видимості, агро босів"}
  - {kind: youtube, url: "https://www.youtube.com/results?search_query=Inkshade+gameplay", note: "пошук; геймплей"}
stage: v1
coverage: 50
mechanics: [hp-damage, melee-vs-ranged, line-of-sight-attack, impassable-cells, ai-opponent, undo-step, world-map, map-window, shop-between-levels, in-round-upgrades, round-currency, run-relics, time-bonus, difficulty-levels, game-screen, main-menu, settings-window, end-screen, save-autosave, +hex-grid-render, +move-then-attack, +recruit-defeated, +game-master, +zone-capture-hold, +hp-cost-attack, +damage-type-resistances, +run-modifiers, +run-meta-carry, +encounter-choice, +boss-fight, +enemy-aggro, +random-deploy-hand, +lose-run-recruits, +explore-between-battles]
proposes: ["+trigger:aggro", "+cond:aggroed", "+effect:recruit", "+window:exploration-room", "+window:unit-reward", "+feature:challenge-modifiers", "+feature:monocrew-run", "+card:victory-tile-hold", "+card:lose-run-recruits", "+card:random-deploy-hand"]
author: opus
date: 2026-11-23
---

# Inkshade — тактика деревʼяних мініатюр за столом істоти-гейммайстра: переможені вороги поповнюють твій екіпаж

## Суть
Роглайт-тактика Studio Vezelle (2025): Капітан грає в настільну гру зі зловісною істотою, яка веде партію як гейммайстер і коментує кожен крок. Бій — покроковий на гексах: кожна фігура ходить, потім атакує, і в більшості фігур немає вмінь, лише HP, рух, шкода й дальність. Посеред забігу екіпаж росте за рахунок **переможених ворогів**, а поразка забирає всіх, кого завербував цього забігу. Між партіями гравець ходить кораблем «за столом»: розвʼязує головоломки й знаходить нові класи мініатюр.

## Поле і час
- Бій — карта з гексів (тег Steam «Hex Grid», огляд Final Boss «hex-based maps»); на клітинах є перешкоди, що блокують рух і лінію видимості.
- Хід: усі фігури гравця по одній — рух, потім атака; коли використано всіх, ходить ворог (Turn Based Lovers).
- Розстановка: на початку кожного бою — випадкова вибірка фігур зі стартового пулу; є клітини розміщення з нагородами (Steam News).
- Інформація часткова: частина ворогів чекає в темних провулках для засідки (?); боси й еліти діють лише після «агро».
- Поза боєм — гілляста мапа забігу з вузлами й дослідження корабля в темряві з лампою.

## Сутності
| Сутність | Роль | Параметри | Поведінка |
|---|---|---|---|
| Фігура екіпажу (класи, напр. Starseer) | piece | HP, рух, шкода, дальність, опір фізичній / магічній шкоді | хід: рух → атака; після атаки фігура зафіксована |
| Фігура з умінням | piece | лікування, прохід крізь стіни тощо | рідкісні вміння; у пізніх класів вони відкриваються лише в бою |
| Фігура, що бʼє за HP | piece | — | атака коштує власне HP |
| Ворог | enemy | ті самі стати | ходить у фазу ворога; частина стоїть у засідці |
| Еліта | enemy | більше статів | зʼявляється частіше в режимі Unleashed |
| Бос | boss | агро | прокидається від атаки, зокрема здалеку |
| Обʼєкт на полі | object | HP | можна бити (досягнення Overkill) |
| Клітина перемоги | zone | — | протриматись на ній до кінця ворожого ходу — перемога |
| Перешкода | static | — | блокує рух і / або лінію видимості |
| Гейммайстер | neutral | — | істота за столом: веде партію, оповідає, запускає події |
| Скрип / монети | resource | — | валюта забігу: крамниці, апгрейди, hex site |
| Скриня з фігурою (unit reward box) | container | — | нагорода бою й Sacrifice Trade: нова фігура |

## Правила (КОЛИ → ЯКЩО → ТО)
Бій:
- КОЛИ `level_start` → ТО `custom: «випадкова вибірка фігур зі стартового пулу для розстановки»`, `place(player, pieces)` на клітини розміщення.
- КОЛИ `input(move, piece, hex)` → ЯКЩО `path_exists(piece, hex)` і `in_range(piece, hex, move)` → ТО `move(piece, hex)`; ЯКЩО фігура ще не атакувала → дозволено `undo`.
- КОЛИ `input(attack, piece, target)` → ЯКЩО `in_range(piece, target, range)` і `line_of_sight(piece, target)` → ТО `damage(target, attack − resistance)`, `set_state(piece, locked)`.
- КОЛИ `custom: «атака фігури, що платить HP»` → ТО `damage(piece, n)`, `damage(target, m)`.
- КОЛИ `custom: «усі фігури гравця використано»` → ТО `end_turn`, `custom: «хід ворога»`.
- КОЛИ `custom: «ворога атакували або він помітив фігуру»` → ТО `set_state(enemy, aggro)`; без агро бос чи вартовий не діє (?).
- КОЛИ `hp_zero(piece)` → ТО `disappear`.
- КОЛИ `all_gone(enemy)` → ТО `win`.
- КОЛИ `turn_end(enemy)` → ЯКЩО `occupied(victory_tile, player_piece)` → ТО `win`.
- КОЛИ `win` → ЯКЩО `timer(<=, limit)` → ТО `currency(+bonus)` — бонус за швидку перемогу.
- КОЛИ `custom: «бій програно»` → ТО `custom: «усі фігури, завербовані цього забігу, втрачено; знайдені на кораблі лишаються»`.

Забіг:
- КОЛИ `win` → ТО `choose(2 нові фігури)` — рекрути з переможених ворогів.
- КОЛИ `enter(party, node)` → ТО за типом вузла: бій · скарб · обмін екіпажу · сюжет · караван (крамниця) · hex site · Sacrifice Trade.
- КОЛИ `input(upgrade, piece)` → ЯКЩО `counter(scrip, >=, cost)` → ТО `custom: «стат фігури +n»`, `currency(-cost)`.
- Hex site: КОЛИ `input(buy, boon)` → ТО `set_state(piece, boon)`; КОЛИ `input(buy, mutation)` → ТО `custom: «мутація змінює всі фігури — і свої, і ворожі»`.
- КОЛИ `custom: «фінальний бій забігу виграно»` → ТО `custom: «наступний етап партії гейммайстра / фінал»`.

Челенджі (режими-модифікатори):
- Double Pain: `custom: «вороги завдають фігурам гравця подвійної шкоди»` · Unleashed: `custom: «більше ворогів і еліт»` · Berserk: `custom: «усі вороги постійно в агро»` · Copycat: `custom: «апгрейди гравця діють і на ворогів»`.
- One Run to Rule Them All: старт без апгрейдів і з малою кількістю скрипу.
- Monomanipulation: КОЛИ `custom: «старт з одним видом фігури (monocrew)»` → ТО `custom: «скрині з фігурами дають лише цей вид»`.

## Керування і ввід
- Миша: клік по фігурі — підсвітка руху й дальності атаки; клік по гексу — рух (можна скасувати); клік по ворогу — атака (фіксує фігуру).
- Клік по будь-якій фігурі, своїй чи ворожій, показує стати й опори.
- Поза боєм: ходиш кораблем від першої особи (?), вмикаєш лампу, тиснеш перемикачі й важелі зір, береш ключі.
- Налаштування: швидкість ходу фігур у бою.

## Вікна, меню, HUD
- `main-menu`: нова гра · продовжити (автосейв «Run Start») · налаштування.
- `custom-window` «корабель» (exploration-room): кімнати, перемикачі, замкнені двері, головоломки, лампа.
- `map-window` — гілляста мапа забігу з вузлами без легенди.
- `game-screen` — стіл з гексовим полем; HUD: стат-панель фігури (HP, рух, шкода, дальність, опори), підсвітка руху й дальності, кнопка кінця ходу, репліки гейммайстра.
- `upgrade-window` — стіл апгрейдів (стати за скрип).
- `shop-window` — караван; `custom-window` hex site — дари й мутації; `custom-window` Sacrifice Trade.
- `custom-window` «нагорода»: вибір 1 з 2 нових фігур.
- `dialogue-window` — оповідь гейммайстра й події.
- `end-screen` — перемога / поразка в бою, кінець забігу.
- `mode-select` — челенджі; Journey of the Vagabond після проходження.

## Фічі поза полем
- Забіги з різною мапою; `run-meta-carry`: мініатюри, знайдені на кораблі, лишаються між забігами, рекрути — ні.
- `custom-difficulty` через челенджі (Double Pain, Unleashed, Berserk, Copycat, One Run to Rule Them All, Monomanipulation).
- Journey of the Vagabond — після проходження: справжній роглайк через «тотем-череп», без мета-прогресу.
- `autosave` на старті забігу; `achievements` (Overkill та ін.); саундтрек окремо.
- Підказок мало: правила гравець відкриває сам (Turn Based Lovers).

## Варіації й родичі
- [Inscryption](../tower-lanes/inscryption.md) — найближчий за рамкою: істота-ведучий за столом, гра в гру, дослідження кімнати між партіями; тут замість карт — гексова тактика.
- [Inkulinati](inkulinati.md) — теж «намальований / настільний» світ і тактика; [D&D grid combat](dnd-grid-combat.md) — гейммайстер і мініатюри.
- [Pit People](pit-people.md) — теж поповнення загону переможеними ворогами.
- **Осі варіацій**: звідки рекрути «найм / полон / вибір 1 з 2 переможених» · ціна поразки «нічого / втрата рекрутів забігу / кінець забігу» · умова перемоги «знищити всіх / протриматись на клітині до кінця ходу ворога» · вміння фігур «багато / майже нема, лише стати».

## Цікавинки для курсу
- Фігура без умінь — лише HP, рух, шкода, дальність, опір: мінімальна тактика, придатна для першої лаби — ☘️.
- Undo руху до атаки: стан фігури «рушила, ще не атакувала» і відкат — 🌳.
- Перемога утриманням клітини до кінця ворожого ходу — ☘️.
- Випадкова «рука» фігур на кожен бій зі стартового пулу — 🌳.
- Мутації, що діють на обидві сторони, і челендж Copycat (апгрейди гравця — й ворогам) — 🌳.
- Агро: вороги стоять, доки їх не вдарили (і здалеку теж) — ☘️.
- Гілляста мапа забігу з типами вузлів — 🥉.

## Мапа на каталог
- Є: `hp-damage` · `melee-vs-ranged` ↔ дальність атаки · `line-of-sight-attack` ↔ блокатори видимості · `impassable-cells` ↔ перешкоди · `ai-opponent` · `undo-step` ↔ відкат руху · `world-map` + `map-window` ↔ мапа забігу · `shop-between-levels` ↔ караван · `in-round-upgrades` ↔ стіл апгрейдів · `round-currency` ↔ скрип · `run-relics` ↔ дари hex site · `time-bonus` ↔ монети за швидку перемогу · `difficulty-levels` ↔ челенджі · `game-screen` · `main-menu` · `settings-window` · `end-screen` · `save-autosave`.
- **Нема** → пропозиції карток:
  - `+victory-tile-hold` «Перемога — протриматись на клітині до кінця ходу суперника» · game-logic/win · ☘️ (родич `+zone-capture-hold`).
  - `+lose-run-recruits` «Поразка забирає рекрутів забігу, знайдене лишається» · game-logic/progress · 🌳.
  - `+random-deploy-hand` «Випадкова вибірка фігур зі стартового пулу на бій» · game-logic/opponent · 🌳.
  - `+enemy-aggro` «Ворог неактивний до агро» · entities/ai · ☘️.
  - `+explore-between-battles` «Дослідження кімнат між боями відкриває нові фігури» · levels/meta · 🥉.
  - `+hp-cost-attack` — спільна з Dragon Quest Wars.
  - Повтори з корпусу: `+hex-grid-render`, `+move-then-attack`, `+recruit-defeated`, `+game-master`, `+zone-capture-hold`, `+damage-type-resistances`, `+run-modifiers`, `+run-meta-carry`, `+encounter-choice`, `+boss-fight`.

## Пропозиції до словників
- `+trigger:aggro` — ворог перейшов у стан атаки (його вдарили або він помітив ціль).
- `+cond:aggroed` — ворог в агро (Berserk робить це завжди).
- `+effect:recruit` — переможений ворог стає фігурою екіпажу (Inkshade, Pit People).
- `+window:exploration-room` — кімната корабля поза боєм із перемикачами й головоломками; `+window:unit-reward` — вибір 1 з 2 нових фігур після бою.
- `+feature:challenge-modifiers` — набір окремих перемикачів складності на забіг; `+feature:monocrew-run` — забіг одним видом фігур із гарантованими нагородами.
- `+card:victory-tile-hold` · `+card:lose-run-recruits` · `+card:random-deploy-hand`.

## Джерела
- ⭐ [Steam: Inkshade](https://store.steampowered.com/app/3141310/Inkshade/) — опис: тактика деревʼяних мініатюр проти гейммайстра, забіги різні, класи з головоломок і дослідження, вербування переможених ворогів; дата, розробник, тег «Hex Grid».
- [Turn Based Lovers: огляд](https://turnbasedlovers.com/review/inkshade-impressions/) — порядок ходу, undo руху, стати, перемога знищенням чи клітиною перемоги, вибір 1 з 2 рекрутів, гілляста мапа, стіл апгрейдів, втрата рекрутів при поразці, випадкова вибірка фігур.
- [Gaming Furever: огляд](https://gamingfurever.com/?p=14172) — програшний перший бій, приховані мініатюри на кораблі, рідкісні вміння, засідки, головоломки й лампа.
- [Steam News (API)](https://api.steampowered.com/ISteamNews/GetNewsForApp/v2/?appid=3141310&count=20&maxlength=3000) — челенджі, Monomanipulation, Journey of the Vagabond, hex site, Starseer, атаки за HP, лінія видимості, агро босів, автосейв.
- YouTube: пошук «Inkshade gameplay».

## Непевне
- (?) Гексова сітка — лише тег Steam і сніпет огляду Final Boss (сторінка віддала 404); на скріншотах не перевірено.
- (?) Вербування: Steam каже «recruiting fallen foes», Turn Based Lovers — «вибір 1 з 2 нових фігур після бою»; чи це ті самі переможені вороги — не підтверджено.
- (?) Як працює агро звичайних ворогів і засідки з тіні; ліміт ходів для бонусу за швидку перемогу.
- (?) Чи дослідження корабля — від першої особи; які саме класи фігур є (знайдено лише Starseer).
- (?) WebSearch: 1 запит на гру; сторінки Final Boss і ModDB не відкрились.
