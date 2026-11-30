---
id: shop-preview
written: template
kind: catalog
name_ua: "Превʼю товару"
zone: game-logic/economy
games: 8
coin: tin
coin_seen: {}
---
# Превʼю товару

## Суть
Біля товару в магазині видно, що саме дасть покупка, ще до неї: «Броня 2 → 3», «Швидкість +10 %», порівняння з тим, що вже маєш. Сам магазин — «Магазин між рівнями», вітрина з цінами й балансом — «Вікно магазину».

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Які операції доступні в крамниці | опис символу до вибору · магазин з трейтами · книга заклинань за SP | `build-sim/luck-be-a-landlord` · `tower-lanes/teamfight-tactics` · `roguelike/rift-wizard` |

У каталозі слотів немає. Для обговорення можна взяти вісь «які операції доступні в крамниці».

## Приклади
1. **Luck be a Landlord** (`build-sim/luck-be-a-landlord`) — Хід = один спін (кнопка); після нього — фаза розрахунку (символи по черзі тригерять ефекти, анімація монет) і фаза вибору. [Джерело](<https://gamepretty.com/luck-be-a-landlord-symbol-item-guide/>)
2. **Teamfight Tactics (TFT)** (`tower-lanes/teamfight-tactics`) — Магазин з трейтами. [Джерело](<https://en.wikipedia.org/wiki/Teamfight_Tactics>)
3. **Rift Wizard** (`roguelike/rift-wizard`) — Книга заклинань за SP. [Джерело](<https://store.steampowered.com/app/1271280/>)
4. **Pixel Miner** (`dig-gravity/pixel-miner`) — Магазин з описом ефекту. [Джерело](<https://store.steampowered.com/app/4809600>)
5. **Super Auto Pets** · **Для першого прототипу** (`tower-lanes/super-auto-pets`) — Вітрина з описом здібностей. [Джерело](<https://en.wikipedia.org/wiki/Super_Auto_Pets>)

## Ціна
Каталог — 🌳. Окремої оцінки, однозначно прив’язаної до цієї механіки, у вибірці не знайдено.

## Сусіди
`shop-between-levels` — Між рівнями гравець витрачає зароблене на постійні покращення — щонайменше два різні (швидкість, броня, нова зброя), — і вони діють на всіх наступних рівнях, а невитрачене переходить далі.

## Непевне
—
