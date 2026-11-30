---
id: pocket
written: template
kind: catalog
name_ua: "Рука/взяті фігури"
zone: interface/hud
games: 61
coin: tin
coin_seen: {}
---
# Рука/взяті фігури

## Суть
Сьоґі, Crazyhouse, Hive: панель фігур поза полем. Виведи значення з поточного стану гри. Після ходу оновлюй його з того самого джерела, з якого правила читають позицію.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Що показано | число · підсвітка | `chess-abstract/boop` · `connect-rotate/metro-iron-horse` |
| Що бачить або робить гравець | ), +ui:resource-pools · пул кожного гравця (окремо кошенята й коти), лічильник котів у резерві · рука: істоти / легенди / флер | `tower-lanes/callers-bane` · `chess-abstract/boop` · `board-digital/tash-kalar` |

У каталозі слотів немає. Для обговорення можна взяти вісь «що показано».

## Приклади
1. **Caller's Bane (Scrolls)** (`tower-lanes/callers-bane`) — ), +ui:resource-pools (поточне/max Energy, Order, Growth, Decay), +ui:countdown-badge на кожному юніті, +ui:hourglass-button, таймер ходу. [Джерело](<https://en.wikipedia.org/wiki/Caller's_Bane>)
2. **boop.** (`chess-abstract/boop`) — Пул кожного гравця (окремо кошенята й коти), лічильник котів у резерві. [Джерело](<https://desktopgames.com.ua/games/7985/boop_rules_eng.pdf>)
3. **Tash-Kalar: Arena of Legends** (`board-digital/tash-kalar`) — Прихована інформація: рука (3 істоти, 2 легенди, 1 флер) і колода; поле — відкрите. [Джерело](<https://en.boardgamearena.com/gamepanel?game=tashkalar>)
4. **Metro (Iron Horse)** (`connect-rotate/metro-iron-horse`) — У цифровій версії рука з 1 плиткою (pocket), кнопка «взяти іншу», клік по клітині; підсвітка легальних клітин і path-preview — довжина кожного маршруту, що закриється. [Джерело](<https://en.wikipedia.org/wiki/Metro_(board_game)>)
5. **Capablanca chess (шахи Капабланки) і сімʼя 10×8** · **Для першого прототипу** (`chess-abstract/capablanca-chess`) — Рука (Seirawan) — фігури поза дошкою, вводяться на звільнене поле. [Джерело](<https://en.wikipedia.org/wiki/Capablanca_Chess>)

## Ціна
Каталог — 🌳. Окремої оцінки, однозначно прив’язаної до цієї механіки, у вибірці не знайдено.

## Сусіди
`selection-highlight` — Обрана фігура чи клітина виділена рамкою або кольором і лишається виділеною, коли мишка чи курсор ідуть далі, — доки не зробиш хід, не скасуєш вибір чи не обереш іншу.

## Непевне
Каталог позначає цю картку як архівну.
