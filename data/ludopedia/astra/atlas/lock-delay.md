---
id: lock-delay
written: template
kind: new
name_ua: "Затримка фіксації"
zone: entities/state
games: 5
coin: bronze
coin_seen: {"bronze": 1}
---
# Затримка фіксації

## Суть
Затримка фіксації. Запиши початкове значення властивості й подію, після якої воно змінюється. Для перевірки порівняй стан сутності до і після цієї події.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Скільки часу минає до спрацьовування | Затримка фіксації · Game-screen: склянка, next-queue, hold, ghost-piece, очки, множник з індикатором затримки, «Best… · У версіях для PS2, PC і GBA рух або поворот дозволяє відкладати фіксацію фігури | `falling-match/tetris` · `hidden-deduction/tetrisweeper` · `falling-match/tetris-worlds` |

Для чернетки можна взяти вісь «скільки часу минає до спрацьовування».

## Приклади
1. **Tetris (Тетрис, Tetris Guideline)** (`falling-match/tetris`) — Lock delay з move reset і лімітом 15 (таймер + лічильник + найнижчий ряд; легко зламати «вічну» фігуру). [Джерело](<https://tetris.wiki/Tetris_Guideline>)
2. **Tetrisweeper** (`hidden-deduction/tetrisweeper`) — Game-screen: склянка, next-queue, hold, ghost-piece, очки, множник з індикатором затримки, «Best Today», опційно — індикатор lock delay і превʼю на 4 тайли. [Джерело](<https://kertisjones.itch.io/tetrisweeper>)
3. **Tetris Worlds (режими-варіанти)** (`falling-match/tetris-worlds`) — У версіях для PS2, PC і GBA рух або поворот дозволяє відкладати фіксацію фігури. Годинник самого раунду продовжує йти. [Джерело](<https://tetris.wiki/Tetris_Worlds>)
4. **Drop Duchy** (`falling-match/drop-duchy`) — Падіння тетроміно з резервом, трьома наступними й затримкою фіксації (класика, але повна). [Джерело](<https://store.steampowered.com/app/2525310/>)
5. **Tetris The Grand Master (TGM)** · **Для першого прототипу** (`falling-match/tetris-the-grand-master`) — Сталий хендлінг на всю гру: ARE 30 кадрів, DAS 16, lock delay 30, затримка зчищення 41 кадр. [Джерело](<https://tetris.wiki/Tetris_The_Grand_Master>)

## Ціна
Запропонована ціна — 🥉. У файлах ігор — 🥉 1. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`hold-piece` — Відкласти фігуру.

## Непевне
—

## Чернетка картки
```yaml
- lock-delay: "🥉 Затримка фіксації ✍️ — Затримка фіксації."
```
