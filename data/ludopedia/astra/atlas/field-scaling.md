---
id: field-scaling
written: template
kind: catalog
name_ua: "Масштабування поля"
zone: interface/render
games: 77
coin: bronze
coin_seen: {"tin": 1, "bronze": 1}
---
# Масштабування поля

## Суть
Розмір клітини рахується з розміру вікна: тягнеш край чи розгортаєш на весь екран — поле перемальовується цілим і по центру, клітини лишаються квадратними, а клік влучає в ту саму клітину. Зум клавішами чи коліщатком — за бажанням, у цю ж картку; мапа, більша за екран, — «Камера за гравцем».

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Яка частина поля видима і в якому масштабі | необмежена мапа, зум · розміри дошки ttsim · зум, панорама | `board-digital/carcassonne` · `program-robots/turing-tumble` · `pencil-logic/hidden-oxygen` |

У каталозі слотів немає. Для обговорення можна взяти вісь «яка частина поля видима і в якому масштабі».

## Приклади
1. **Carcassonne (Каркасон)** (`board-digital/carcassonne`) — Необмежена мапа, зум. [Джерело](<https://en.wikipedia.org/wiki/Carcassonne_(board_game)>)
2. **Turing Tumble** (`program-robots/turing-tumble`) — У цифровій версії , ttsim) game-screen: дошка + панель інструментів; кнопки розміру дошки (мала/середня/велика), завантаження/вивантаження PNG (піксель = деталь), стан у URL. [Джерело](<https://en.wikipedia.org/wiki/Turing_Tumble>)
3. **Hidden Oxygen** (`pencil-logic/hidden-oxygen`) — Зум і панорама великої сітки (field-scaling). [Джерело](<https://www.crazygames.com/game/hidden-oxygen>)
4. **Bomberman — мультиплеєрні гілки (Dyna Blaster, Saturn Bomberman, Atomic Bomberman, Bomberman Blast)** (`maze-arcade/bomberman-multiplayer-variants`) — Saturn: понад 8 гравців → широка арена, персонажі й блоки дрібніші (масштаб поля залежить від кількості гравців). [Джерело](<https://en.wikipedia.org/wiki/Saturn_Bomberman>)
5. **Liquid War** · **Для першого прототипу** (`dig-gravity/liquid-war`) — Малі мапи збільшуються принаймні до 160×100 (налаштування). [Джерело](<https://en.wikipedia.org/wiki/Liquid_War>)

## Ціна
Каталог — 🥉. У файлах ігор — 🌳 1 · 🥉 1. Серед оцінок є така сама монетка.

## Сусіди
`player-camera` — Мапа більша за екран: видно шматок навколо гравця, і він зсувається, коли гравець іде, не виїжджаючи за краї мапи.

## Непевне
—
