---
id: save-multi-slot
written: template
kind: catalog
name_ua: "Кілька слотів збереження"
zone: game-logic/save
games: 60
coin: tin
coin_seen: {}
---
# Кілька слотів збереження

## Суть
Поверх «Збереження в один слот»: сейвів кілька, у кожного дата й рівень, гравець обирає, який завантажити чи перезаписати. Список слотів на екрані — вікно «Збереження і завантаження».

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Який стан зберігають і коли його завантажують | кілька персонажів у теці SaveGame · кілька ігор у процесі · файли на диску | `roguelike/gearhead` · `word-number/fill-in` · `grid-platformer/imogen` |

У каталозі слотів немає. Для обговорення можна взяти вісь «який стан зберігають і коли його завантажують».

## Приклади
1. **GearHead (GearHead: Arena)** (`roguelike/gearhead`) — Save-multi-slot — кілька персонажів у теці SaveGame; готові персонажі автора для старту. [Джерело](<https://www.roguebasin.com/index.php/GearHead>)
2. **Fill-In (Kriss Kross, Word Fit)** (`word-number/fill-in`) — Save-slots: обмежена кількість ігор у процесі; щоб почати нову, треба завершити або видалити стару. [Джерело](<https://en.wikipedia.org/wiki/Fill-In_(puzzle)>)
3. **Imogen** (`grid-platformer/imogen`) — Save-slots: ім'я файла до 7 літер/цифр, окремий відформатований диск. [Джерело](<https://en.wikipedia.org/wiki/Imogen_(video_game)>)
4. **We Are Gum** (`push-slide/we-are-gum`) — Save-slots: меню слотів збереження з видаленням (патч 1.0.0.8). [Джерело](<https://store.steampowered.com/app/4105470/>)
5. **U.V.S. Nirmana** · **Для першого прототипу** (`program-robots/uvs-nirmana`) — Слоти дизайнів на пазл із буфером вирізати / копіювати / вставити. [Джерело](<https://store.steampowered.com/app/2536720/UVS_Nirmana/>)

## Ціна
Каталог — 🌳. Окремої оцінки, однозначно прив’язаної до цієї механіки, у вибірці не знайдено.

## Сусіди
`save-game` — Вийшов посеред рівня — потім продовжуєш з того самого місця.

## Непевне
—
