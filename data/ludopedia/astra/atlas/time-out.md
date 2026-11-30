---
id: time-out
written: template
kind: catalog
name_ua: "Вичерпано час"
zone: game-logic/lose
games: 181
coin: wood
coin_seen: {"tin": 1}
---
# Вичерпано час

## Суть
Час рівня вийшов (лічильник «час» дійшов до 0) — мінус життя чи поразка (Frogger, Boulder Dash); відлік видно на екрані. Скільки секунд — параметр заявки; кара замість поразки — ще й «Карателі замість програшу по часу», час на один хід у партії — «Таймер ходу».

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Умова або наслідок правила | кара · таймер місії · 2 хв у Mr. Who's Den | `maze-arcade/bomberman` · `tactics/xcom` · `falling-match/pokemon-trozei` |

У картці вже є `limit` (Ліміт).

## Приклади
1. **Bomberman** (`maze-arcade/bomberman`) — Таймер, що не вбиває, а «спускає собак» (Pontan) — м'яка кара замість time-out. [Джерело](<https://en.wikipedia.org/wiki/Super_Bomberman>)
2. **XCOM: Enemy Unknown / XCOM 2** (`tactics/xcom`) — Таймер місії. [Джерело](<https://en.wikipedia.org/wiki/XCOM:_Enemy_Unknown>)
3. **Pokémon Trozei! (Pokémon Link!)** (`falling-match/pokemon-trozei`) — Who's Den (2 хв, рідкісні покемони, вхід за Prize Coin), mode-versus і mode-coop бездротово. [Джерело](<https://en.wikipedia.org/wiki/Pok%C3%A9mon_Trozei!>)
4. **Log!cal** (`connect-rotate/logical`) — Real-time: кульки котяться тунелями; окремий таймер-смужка на кульку в подавальному тунелі й пісочний годинник рівня (є не на всіх рівнях). [Джерело](<https://www.c64-wiki.com/wiki/Log!cal>)
5. **Piping Hot** · **Для першого прототипу** (`connect-rotate/piping-hot`) — Фронт води, що просувається по зʼєднаних трубах після таймера. [Джерело](<https://store.steampowered.com/app/1168160/Piping_Hot/>)

## Ціна
Каталог — ☘️. У файлах ігор — 🌳 1. У знайдених окремих оцінках цієї монетки немає.

## Сусіди
`timeout-punisher` — Вичерпаний час рівня не закінчує гру, а випускає сильних ворогів-карателів, від яких треба встигнути до виходу (Pontan у Bomberman).

## Непевне
—
