---
id: territory-capture
written: template
kind: new
name_ua: "Захоплення території контуром"
zone: game-logic/win
games: 20
coin: silver
coin_seen: {"silver": 1}
---
# Захоплення території контуром

## Суть
Після замикання межі визнач, які клітини потрапили всередину, й онови їхнього власника. На сітці це зручно перевіряти обходом від зовнішньої межі.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Коли ділянка змінює власника | Захоплення території контуром · Спільна з territory-іграми · Розробники називали натхненням Gwent, баланс Marvel Snap і захоплення території зі Splatoon | `maze-arcade/tron-light-cycles` · `tactics/dreamblade` · `tower-lanes/queens-blood` |

Для чернетки можна взяти вісь «коли ділянка змінює власника».

## Приклади
1. **Tron Light Cycles (Світлові мотоцикли) і нащадки** (`maze-arcade/tron-light-cycles`) — Захоплення території контуром. [Джерело](<https://en.wikipedia.org/wiki/Tron_(video_game)>)
2. **Dreamblade** (`tactics/dreamblade`) — Спільна з territory-іграми. [Джерело](<https://en.wikipedia.org/wiki/Dreamblade>)
3. **Queen's Blood** (`tower-lanes/queens-blood`) — Розробники називали натхненням Gwent, баланс Marvel Snap і захоплення території зі Splatoon. [Джерело](<https://en.wikipedia.org/wiki/Queen's_Blood>)
4. **Patternsight** (`build-sim/patternsight`) — Шари клітини: живий/мертвий · фракція · ідентифікатор патерна · камінь · власник території (бітове поле в одному числі). [Джерело](<https://programersi.itch.io/patternsight>)
5. **Paper.io (Пейпер-іо) і Paper.io 2** · **Для першого прототипу** (`maze-arcade/paper-io`) — Територія — безпечна для власника; можна перефарбувати, обвівши. [Джерело](<https://www.crazygames.com/game/paper-io-2>)

## Ціна
Запропонована ціна — 🥈. У файлах ігор — 🥈 1. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`connectivity-check` — Гра перевіряє, що всі острови, труби чи фігури складають одну звʼязну мережу (обхід BFS чи заливка), і без цього не зараховує розвʼязок (Hashi, Net, Nurikabe).

## Непевне
—

## Чернетка картки
```yaml
- territory-capture: "🥈 Захоплення території контуром ✍️ — Після замикання межі визнач, які клітини потрапили всередину, й онови їхнього власника."
```
