---
id: countdown-tile
written: template
kind: new
name_ua: "Плитка з лічильником ходів"
zone: entities/state
games: 7
coin: tin
coin_seen: {"tin": 1}
---
# Плитка з лічильником ходів

## Суть
Плитка з лічильником ходів. Один описаний варіант — «кнопка з лічильником ходів». Запиши початкове значення властивості й подію, після якої воно змінюється. Для перевірки порівняй стан сутності до і після цієї події.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Що показано | число · шкала | `falling-match/bejeweled` · `falling-match/gyromancer` |
| Об’єкт і його поведінка | Плитка з лічильником ходів · кнопка з лічильником ходів · Game-screen (бій): поле, HP і портрети обох монстрів, шкала гравця, шкала… | `falling-match/bejeweled` · `thinky/paklyx` · `falling-match/gyromancer` |

Для чернетки можна взяти вісь «що показано».

## Приклади
1. **Bejeweled (1–3, Twist)** (`falling-match/bejeweled`) — Плитка з лічильником ходів. [Джерело](<https://en.wikipedia.org/wiki/Bejeweled_3>)
2. **Paklyx** (`thinky/paklyx`) — Кнопка з лічильником ходів. [Джерело](<https://store.steampowered.com/app/4199860/Paklyx/>)
3. **Gyromancer** (`falling-match/gyromancer`) — Game-screen (бій): поле, HP і портрети обох монстрів, шкала гравця, шкала ворога, лічильники на черепах (countdown-on-tile). [Джерело](<https://en.wikipedia.org/wiki/Gyromancer>)
4. **Lava and Aqua** (`thinky/lava-and-aqua`) — Плита-перемикач, натиснута, поки на ній гравець або блок — ; стіна з лічильником ходів. [Джерело](<https://rob1221.itch.io/lava-and-aqua>)
5. **Monsters Ate My Condo** · **Для першого прототипу** (`falling-match/monsters-ate-my-condo`) — Монстри-приймачі зі смаком і лічильником гніву, обмін монстра після збігу. [Джерело](<https://en.wikipedia.org/wiki/Monsters_Ate_My_Condo>)

## Ціна
Запропонована ціна — 🌳. У файлах ігор — 🌳 1. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`tile-rotate` — Infinity Loop, Net, Dorfromantik: плитка має орієнтацію, поворот — хід або підготовка ходу.

## Непевне
—

## Чернетка картки
```yaml
- countdown-tile: "🌳 Плитка з лічильником ходів ✍️ — Плитка з лічильником ходів."
```
