---
id: save-game
written: template
kind: catalog
name_ua: "Збереження гри"
zone: game-logic/save
games: 159
coin: silver
coin_seen: {"wood": 1}
---
# Збереження гри

## Суть
Вийшов посеред рівня — потім продовжуєш з того самого місця. Основа — «Збереження в один слот»; поверх неї — «Кілька слотів збереження» й «Автосейв»; рекорди й пройдені рівні — «Збереження рекордів і прогресу».

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Який стан зберігають і коли його завантажують | асинхронні партії живуть між сесіями · Save-game / continue (reenter), без автосейву · у Прапора, +feature:free-build | `word-number/scrabble` · `roguelike/dungeon-master` · `build-sim/dragon-quest-builders-rooms` |

У каталозі слотів немає. Для обговорення можна взяти вісь «який стан зберігають і коли його завантажують».

## Приклади
1. **Scrabble (цифрові версії; Words With Friends)** (`word-number/scrabble`) — Асинхронні партії живуть між сесіями. [Джерело](<https://en.wikipedia.org/wiki/Scrabble>)
2. **Dungeon Master** (`roguelike/dungeon-master`) — Save-game / continue (reenter), без автосейву. [Джерело](<https://en.wikipedia.org/wiki/Dungeon_Master_(video_game)>)
3. **Dragon Quest Builders (rooms)** (`build-sim/dragon-quest-builders-rooms`) — Levels-sequential (4 розділи, кожен з нуля), save-game у Прапора, +feature:free-build (Terra Incognita: острови, Banner of Freedom, обмін рецептами з розділів; на мобільних/PC — нескінченні матеріали, Builder Mode). [Джерело](<https://dragon-quest.org/wiki/Room_Recipes_(Dragon_Quest_Builders)>)
4. **CiniCross** (`pencil-logic/cinicross`) — Збереження забігу наприкінці поверху, крім поверху 0. [Джерело](<https://store.steampowered.com/app/3933120/CiniCross/>)
5. **Ishar: Legend of the Fortress** · **Для першого прототипу** (`roguelike/ishar`) — Save-game за 1000 золота (лише в Ishar 1; в Ishar 2 — безплатно). [Джерело](<https://en.wikipedia.org/wiki/Ishar:_Legend_of_the_Fortress>)

## Ціна
Каталог — 🥈. У файлах ігор — ☘️ 1. У знайдених окремих оцінках цієї монетки немає.

## Сусіди
`save-single-slot` — Стан гри — поле, сутності з їхніми станами, рахунок, життя, рівень, таймери — пишеться у файл, і після перезапуску гра продовжується з того самого місця.

## Непевне
—
