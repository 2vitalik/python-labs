---
id: inventory-items
written: template
kind: catalog
name_ua: "Застосування предмета"
zone: entities/state
games: 265
coin: bronze
coin_seen: {}
---
# Застосування предмета

## Суть
Ввід — клавіша чи вибір у вікні інвентаря — застосовує предмет із запасу: він діє (зілля лікує, сувій відкриває мапу) і витрачається; щонайменше два види з різною дією. Ключ, що спрацьовує сам при дотику дверей, — «Ключ і двері», бомба на клітині із запасом-патронами — «Бомба із запалом».

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Що може нести гравець і де залишити | сумка біперів · гранати/аптечки · заряди make-break із застосуванням | `program-robots/karel` · `tactics/xcom` · `maze-arcade/entombed` |

У каталозі слотів немає. Для обговорення можна взяти вісь «що може нести гравець і де залишити».

## Приклади
1. **Karel the Robot (Reeborg's World)** (`program-robots/karel`) — Сумка біперів — джерело для put; порожня → помилка. [Джерело](<https://reeborg.ca/reeborg.html>)
2. **XCOM: Enemy Unknown / XCOM 2** (`tactics/xcom`) — Гранати/аптечки. [Джерело](<https://en.wikipedia.org/wiki/XCOM:_Enemy_Unknown>)
3. **Entombed** (`maze-arcade/entombed`) — Заряди make-break із застосуванням. [Джерело](<https://en.wikipedia.org/wiki/Entombed_(1983_video_game)>)
4. **Dig Dug: Digging Strike** (`dig-gravity/dig-dug-digging-strike`) — Магніт · годинник · рукавиця — предмети під землею: притягнути / зупинити час / вистрілити рукавицею по ворогу. [Джерело](<https://en.wikipedia.org/wiki/Dig_Dug:_Digging_Strike>)
5. **Motherload** · **Для першого прототипу** (`dig-gravity/motherload`) — Клавіші предметів: вибухівка, запасне паливо, нанороботи, телепорти. [Джерело](<https://store.steampowered.com/app/269110/Super_Motherload/>)

## Ціна
Каталог — 🥉. Окремої оцінки, однозначно прив’язаної до цієї механіки, у вибірці не знайдено.

## Сусіди
`bomb-fuse` — Ввід кладе бомбу на клітину під гравцем, і за N тіків вона вибухає (сам вибух — «Вибух заданої форми»).

## Непевне
—
