---
id: swipe-gestures
written: template
kind: catalog
name_ua: "Жести мишею чи пальцем"
zone: interface/input
games: 84
coin: tin
coin_seen: {}
---
# Жести мишею чи пальцем

## Суть
Хід жестом: тягнеш у бік — гра визначає напрям за порогом; клавіші не потрібні. Що рухається від жесту (усе поле в 2048) — властивість поля «Хід рухає все поле», лінія, яку ведеш пальцем, — «Малюю шлях».

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Спосіб керування | клавіатура · миша · дотик | `grid-platformer/gunbrick` · `thinky/spring-falls` · `falling-match/2048` |
| Що бачить або робить гравець | Покроково: хід = один свайп; між ходами часу нема (ні таймера, ні тиску) · свайп униз · тач і миша | `falling-match/2048` · `thinky/spring-falls` · `push-slide/club-soko` |

У каталозі слотів немає. Для обговорення можна взяти вісь «спосіб керування».

## Приклади
1. **2048 (+ Threes як предок)** (`falling-match/2048`) — Покроково: хід = один свайп; між ходами часу нема (ні таймера, ні тиску). [Джерело](<https://play2048.co>)
2. **Spring Falls** (`thinky/spring-falls`) — Миша: клік і drag униз по гексу, що торкається води; на телефоні — свайп пальцем. [Джерело](<https://store.steampowered.com/app/1040550/Spring_Falls/>)
3. **Club Soko** (`push-slide/club-soko`) — Тач і миша. [Джерело](<https://store.steampowered.com/app/3346410/Club_Soko/>)
4. **Gunbrick (Gunbrick: Reloaded)** (`grid-platformer/gunbrick`) — Перекат свайпом/клавішами. [Джерело](<https://egmnow.com/gunbrick-reloaded-review/>)
5. **Euclidean Skies** · **Для першого прототипу** (`thinky/euclidean-skies`) — Lands / iOS: тап по сусідній клітині — крок; свайп по зрізу — обертання. [Джерело](<https://store.steampowered.com/app/983980/Euclidean_Skies/>)

## Ціна
Каталог — 🌳. Окремої оцінки, однозначно прив’язаної до цієї механіки, у вибірці не знайдено.

## Сусіди
`path-drawing` — Flow Free, Cosmic Express, LYNE, Puzzle & Dragons: шлях по сусідніх клітинах.

## Непевне
—
