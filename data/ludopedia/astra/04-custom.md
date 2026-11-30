# Що автори дописують у правилах вручну

У секціях правил знайдено **20,590** входжень `custom` із текстом у лапках у **1,937** іграх. У шапках і пропозиціях аналогічний запис не враховано. Ще 6 позначень мають інший синтаксис або непарні лапки і не входять до знаменника.

За словами й конструкціями у фразі розпізнано 5,862 входжень. У 14,728 випадках форма запиту потребує читання вручну. Одна фраза може вимагати одразу лічильника, області й квантора, тому підсумки рядків перетинаються.

| Чого потребує запис | Входжень | Ігор | КОЛИ | ЯКЩО | ТО | Без маркера |
|---|---:|---:|---:|---:|---:|---:|
| Усі, жоден, хоча б один | 1511 | 921 | 283 | 353 | 818 | 57 |
| Сусідство, відстань і напрямок | 1191 | 768 | 81 | 525 | 538 | 47 |
| Послідовність, порядок, історія | 741 | 511 | 129 | 179 | 410 | 23 |
| Ресурс, інвентар і ціна | 517 | 316 | 71 | 87 | 350 | 9 |
| Випадковість і вибір | 511 | 323 | 47 | 32 | 416 | 16 |
| Область, зона, належність | 504 | 307 | 72 | 220 | 202 | 10 |
| Шлях, зв’язність, досяжність | 501 | 346 | 78 | 169 | 240 | 14 |
| Стан, режим або фаза | 451 | 314 | 63 | 91 | 293 | 4 |
| Кількість, поріг, лічильник | 420 | 339 | 52 | 120 | 213 | 35 |
| Сума, мінімум, максимум, формула | 345 | 259 | 12 | 100 | 204 | 29 |
| Візерунок на полі | 261 | 208 | 35 | 129 | 84 | 13 |
| Таймер і тривалість | 96 | 90 | 22 | 4 | 68 | 2 |

## Усі, жоден, хоча б один

Множина сутностей, квантор і вкладена умова.

- ТО «усі плитки, що втратили звʼязок з кабіною пілота, відпадають» · [`board-digital/galaxy-trucker`](../games/board-digital/galaxy-trucker.md).
- ЯКЩО «усі клітини форми предмета лягають на вільні клітини рюкзака» · [`build-sim/backpack-hero`](../games/build-sim/backpack-hero.md).
- ТО «кожен таємно записує, хто грає яким кольором (або «вільний»)» · [`hidden-deduction/top-secret-spies`](../games/hidden-deduction/top-secret-spies.md).

## Сусідство, відстань і напрямок

Відносна позиція, метрика відстані та множина сусідів.

- ЯКЩО «прилягає ортогонально до вже покладеної плитки (крім першої)» · [`board-digital/barenpark`](../games/board-digital/barenpark.md).
- без маркера «дві частинки не можуть бути на одній ланці в одному напрямку» · [`build-sim/lattice-gas-hpp-fhp`](../games/build-sim/lattice-gas-hpp-fhp.md).
- ЯКЩО «edges_match — цифри на дотичних ребрах сусідніх плиток рівні» · [`falling-match/tetravex`](../games/falling-match/tetravex.md).

## Послідовність, порядок, історія

Історія подій або впорядковані фази одного ходу.

- ТО «порядок ходу перевертається — першими купують ті, хто позаду» · [`build-sim/mule`](../games/build-sim/mule.md).
- ТО «потрібні два рухи одним вектором: пасивний, потім агресивний» · [`chess-abstract/shobu`](../games/chess-abstract/shobu.md).
- ТО «літера ходу дописується в історію; велика — якщо був поштовх» · [`thinky/forever-wonder-colour`](../games/thinky/forever-wonder-colour.md).

## Ресурс, інвентар і ціна

Джерело ресурсу, величина витрати та дія при нестачі.

- ТО «замінити 4 карти ринку на 4 верхні з колоди, старі — під низ» · [`board-digital/new-york-1901`](../games/board-digital/new-york-1901.md).
- ТО «ціна вище — сильніше й більший шанс, але більше spell points» · [`roguelike/bloodwych`](../games/roguelike/bloodwych.md).
- ТО «trigger tile_drawn: зняти верхню плитку з перемішаної колоди» · [`tower-lanes/isle-of-arrows`](../games/tower-lanes/isle-of-arrows.md).

## Випадковість і вибір

Множина варіантів, їхні ваги та момент вибору.

- ТО «flip_back — верхня плитка підкидається назад угору конвеєром» · [`falling-match/klax`](../games/falling-match/klax.md).
- ТО «seed з дати (Daily Shuffle) або випадковий (Random Shuffle)» · [`board-digital/tiny-islands`](../games/board-digital/tiny-islands.md).
- ТО «розкидати nfish риб і nsharks акул у випадкові вільні клітини» · [`build-sim/wa-tor`](../games/build-sim/wa-tor.md).

## Область, зона, належність

Вибір області та перевірка належності клітини або фігури.

- ТО «душа шукає зону своєї долі за тенетом (Рай / Пекло / обидва)» · [`build-sim/afterlife`](../games/build-sim/afterlife.md).
- ЯКЩО «група утворює повний прямокутник (дірки всередині дозволені)» · [`falling-match/quarth`](../games/falling-match/quarth.md).
- ЯКЩО «клітинок області, яких око не бачить по 4 прямих до межі, ≠ N» · [`pencil-logic/deddoanguru`](../games/pencil-logic/deddoanguru.md).

## Шлях, зв’язність, досяжність

Початок, кінець, правило сусідства і дозволені переходи.

- ТО «фрукт обирає шлях до виходу через інший тунель, підстрибуючи» · [`maze-arcade/ms-pac-man`](../games/maze-arcade/ms-pac-man.md).
- ТО «вписати розвʼязок і, якщо є, шлях розвʼязання у список ходів» · [`pencil-logic/trilogik`](../games/pencil-logic/trilogik.md).
- ТО «рух за полем потоку до ядра; шлях шукає слабко захищені місця» · [`build-sim/mindustry`](../games/build-sim/mindustry.md).

## Стан, режим або фаза

Мітка стану, дозволений перехід та момент його застосування.

- ТО «активні кроки → у пул на наступний хід, пригнічені губляться» · [`tactics/unity-of-command`](../games/tactics/unity-of-command.md).
- ТО «висота клітин довкола курсора ±1 рівень (режим raise / lower)» · [`build-sim/simearth`](../games/build-sim/simearth.md).
- ТО «активним стає гравець, чий пішак найдалі позаду на треку часу» · [`hidden-deduction/the-search-for-planet-x`](../games/hidden-deduction/the-search-for-planet-x.md).

## Кількість, поріг, лічильник

Іменований лічильник, оператор порівняння і поріг.

- ЯКЩО «утворює дірку з непарною кількістю червоних чи чорних входів» · [`connect-rotate/tantrix`](../games/connect-rotate/tantrix.md).
- без маркера «кількість мін, що лишились, — головна підказка деяких рівнів» · [`hidden-deduction/minesweeper-dimensions`](../games/hidden-deduction/minesweeper-dimensions.md).
- без маркера «max(4, round(base + mult · кількість_клітин)) за категорією» · [`build-sim/patternsight`](../games/build-sim/patternsight.md).

## Сума, мінімум, максимум, формула

Агрегація, порівняння й джерела числових параметрів.

- ТО «сума цінностей діамантів цього кольору, що дивляться на чип» · [`board-digital/carat`](../games/board-digital/carat.md).
- ЯКЩО «сума вільних клітинок до упору в обидва боки вздовж осі ≠ N» · [`pencil-logic/tren`](../games/pencil-logic/tren.md).
- ТО «стос стає зверху свого: висота = сума, тип = нова верхня фішка» · [`chess-abstract/tzaar`](../games/chess-abstract/tzaar.md).

## Візерунок на полі

Форма, система координат і допустимі перетворення.

- ТО «обвести найлівіше вільне значення цього типу в рядку памʼяток» · [`board-digital/trails-of-tucana`](../games/board-digital/trails-of-tucana.md).
- ЯКЩО «у таблиці імпульсів для швидкості корабля є число в рядку N» · [`tactics/star-fleet-battles`](../games/tactics/star-fleet-battles.md).
- ТО «намалювати пляшку 4×3 від клітини-мітки, виставити checkpoint» · [`thinky/elephant-in-a-bottle`](../games/thinky/elephant-in-a-bottle.md).

## Таймер і тривалість

Вибір годинника, момент запуску і подія завершення.

- ТО «густий швидкий потік зірок, ворога нема, кілька секунд» · [`falling-match/dungeon-hearts`](../games/falling-match/dungeon-hearts.md).
- КОЛИ «ходи вичерпано або таймер = 0, або гравець підтвердив» · [`push-slide/paper-mario-the-origami-king`](../games/push-slide/paper-mario-the-origami-king.md).
- КОЛИ «trigger turn_timer_end: таймер перестановки вичерпано» · [`tower-lanes/crystal-defenders-vanguard-storm`](../games/tower-lanes/crystal-defenders-vanguard-storm.md).

## Часті формулювання поза групами

| Формулювання | Входжень | Ігор | Один приклад |
|---|---:|---:|---|
| пазл не розвʼязано | 28 | 11 | [`pencil-logic/evolmino`](../games/pencil-logic/evolmino.md) |
| кінець раунду | 16 | 13 | [`board-digital/isle-of-skye`](../games/board-digital/isle-of-skye.md) |
| стрибок | 16 | 16 | [`chess-abstract/checkers-variants`](../games/chess-abstract/checkers-variants.md) |
| початок раунду | 13 | 10 | [`board-digital/the-castles-of-burgundy`](../games/board-digital/the-castles-of-burgundy.md) |
| lock | 12 | 8 | [`falling-match/blockout`](../games/falling-match/blockout.md) |
| атака | 10 | 9 | [`grid-platformer/pushmo-world-stretchmo`](../games/grid-platformer/pushmo-world-stretchmo.md) |
| ефект карти | 10 | 10 | [`board-digital/moonsigil-atlas`](../games/board-digital/moonsigil-atlas.md) |
| розпізнано кімнату | 10 | 1 | [`build-sim/dragon-quest-builders-rooms`](../games/build-sim/dragon-quest-builders-rooms.md) |
| бій виграно | 9 | 9 | [`chess-abstract/ouroboros-king`](../games/chess-abstract/ouroboros-king.md) |
| рівень +1 | 9 | 7 | [`maze-arcade/bombergirl`](../games/maze-arcade/bombergirl.md) |
| влучання | 8 | 8 | [`build-sim/space-haven`](../games/build-sim/space-haven.md) |
| ефект | 8 | 6 | [`roguelike/castle-of-the-winds`](../games/roguelike/castle-of-the-winds.md) |
| повернути скасований хід | 7 | 7 | [`push-slide/bloxpath`](../games/push-slide/bloxpath.md) |
| answer(q, c) | 6 | 1 | [`hidden-deduction/cryptid`](../games/hidden-deduction/cryptid.md) |
| бій | 6 | 5 | [`hidden-deduction/luzhanqi`](../games/hidden-deduction/luzhanqi.md) |

## Як читати частоти

Коротке «усі» може описувати і перемогу, і групове переміщення. Щоб додати поле у форму, варто перевірити не лише частоту слова, а й позицію КОЛИ, ЯКЩО або ТО та те, чи підходить уже наявне слово зі словника. Найменший прототип — квантор над вибраними сутностями з однією умовою і прикладами з різних сімей.
