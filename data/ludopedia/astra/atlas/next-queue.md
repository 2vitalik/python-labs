---
id: next-queue
written: template
kind: catalog
name_ua: "Черга наступних фігур/плиток"
zone: interface/hud
games: 42
coin: wood
coin_seen: {"wood": 4}
---
# Черга наступних фігур/плиток

## Суть
Поруч з полем видно одну чи кілька наступних фігур або кольорів, що зʼявляться (next у Tetris, превʼю кульок у Lines).

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Яку величину показують і коли вона змінюється | Черга наступних · ), дві клумби гравця, планшет з двома треками (+ui:color-tracks), запас котів і горщиків · витягнута фішка | `falling-match/puyo-puyo` · `board-digital/cottage-garden` · `chess-abstract/entropy` |

У каталозі слотів немає. Для обговорення можна взяти вісь «яку величину показують і коли вона змінюється».

## Приклади
1. **Puyo Puyo (Пуйо Пуйо)** (`falling-match/puyo-puyo`) — Черга next — джерело наступних пар. [Джерело](<https://en.wikipedia.org/wiki/Puyo_Puyo>)
2. **Tetris (Тетрис, Tetris Guideline)** (`falling-match/tetris`) — Активна в слот, з слота (або з черги) нова фігура згори», set_state(hold, used); знімається при наступному локу. [Джерело](<https://tetris.wiki/Tetris_Guideline>)
3. **Cottage Garden (Сільський сад)** (`board-digital/cottage-garden`) — ), дві клумби гравця, планшет з двома треками (+ui:color-tracks), запас котів і горщиків. [Джерело](<https://www.ultraboardgames.com/cottage-garden/game-rules.php>)
4. **Entropy (Ентропія)** (`chess-abstract/entropy`) — У цифровій версії Хаос: показ витягнутої фішки (next-queue) + клік по порожній клітині (cursor-place). [Джерело](<https://en.wikipedia.org/wiki/Entropy_(board_game)>)
5. **Sandtrix (Sandtrix+)** · **Для першого прототипу** (`falling-match/sandtrix`) — Next-превʼю — показує форму й колір наступної (збільшена з 1.1). [Джерело](<https://msky-dev.itch.io/sandtrix>)

## Ціна
Каталог — ☘️. У файлах ігор — ☘️ 4. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`telegraph-marker` — Перед ходом ворога на полі позначено, куди він вдарить чи піде наступного ходу, — гравець встигає відійти (Into the Breach).

## Непевне
—
