---
id: save-single-slot
written: template
kind: catalog
name_ua: "Збереження в один слот"
zone: game-logic/save
games: 21
coin: silver
coin_seen: {}
---
# Збереження в один слот

## Суть
Стан гри — поле, сутності з їхніми станами, рахунок, життя, рівень, таймери — пишеться у файл, і після перезапуску гра продовжується з того самого місця; новий сейв перезаписує старий. Викладач зберігає посеред рівня, закриває гру, відкриває знову — вороги й лічильники там, де були. Код запису — «Стан гри як дані» чи «Двійковий файл: pickle або struct», рахуються окремо.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Який стан зберігають і коли його завантажують | Permadeath + save-and-quit (один сейв, видаляється при завантаженні · тимчасове збереження в бою · код у localStorage | `roguelike/nethack` · `tactics/bahamut-lagoon` · `program-robots/elevator-saga` |

У каталозі слотів немає. Для обговорення можна взяти вісь «який стан зберігають і коли його завантажують».

## Приклади
1. **NetHack** (`roguelike/nethack`) — Permadeath + save-and-quit (один сейв, видаляється при завантаженні; save scumming — чітерство за звичаєм). [Джерело](<https://en.wikipedia.org/wiki/NetHack>)
2. **Bahamut Lagoon** (`tactics/bahamut-lagoon`) — Dialogue-window — сюжет і розмови на кораблі; одне тимчасове збереження під час бою; end-screen / game over з повтором глави. [Джерело](<https://en.wikipedia.org/wiki/Bahamut_Lagoon>)
3. **Elevator Saga** (`program-robots/elevator-saga`) — Код і масштаб часу зберігаються в localStorage браузера. [Джерело](<https://play.elevatorsaga.com/>)
4. **Pokémon overworld puzzles (Gen I–II, лід, валуни Strength, спінери, телепорти)** (`push-slide/pokemon-overworld-puzzles`) — Save-slots → один слот (save-single-slot). [Джерело](<https://www.ludo.guide/guide/pokemon-gold-and-silver/rising-badge-route-44-and-ice-path>)
5. **Hatsune Miku Bomb Squad!** · **Для першого прототипу** (`pencil-logic/hatsune-miku-bomb-squad`) — Save-slots: один слот, Save and Exit; нова гра стирає збереження. [Джерело](<https://mksf-birdup.itch.io/hatsune-miku-bomb-squad>)

## Ціна
Каталог — 🥈. Окремої оцінки, однозначно прив’язаної до цієї механіки, у вибірці не знайдено.

## Сусіди
`save-game` — Вийшов посеред рівня — потім продовжуєш з того самого місця.

## Непевне
—
