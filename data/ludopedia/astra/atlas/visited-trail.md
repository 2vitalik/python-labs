---
id: visited-trail
written: template
kind: catalog
name_ua: "Слід пройдених клітин"
zone: entities/move
games: 31
coin: wood
coin_seen: {"wood": 2}
---
# Слід пройдених клітин

## Суть
Клітини, які гравець пройшов, лишаються позначеними слідом — видно, де він уже був (Mined-Out); на пізніх рівнях слід може зникати.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Що залишається на пройденній клітині | застовплені секції · слід слизу · Слід пройдених клітин | `grid-platformer/miner-2049er` · `thinky/dr-jelly-and-mr-slime` · `hidden-deduction/mined-out` |

У каталозі слотів немає. Для обговорення можна взяти вісь «що залишається на пройденній клітині».

## Приклади
1. **Miner 2049er** (`grid-platformer/miner-2049er`) — Платформер-«фарбувальник»: кожна секція каркаса, по якій пройшов Bounty Bob, стає суцільною; станцію пройдено, коли застовплено всі секції. [Джерело](<https://en.wikipedia.org/wiki/Miner_2049er>)
2. **Dr Jelly and Mr Slime** (`thinky/dr-jelly-and-mr-slime`) — Ступивши на зілля, він стає Mr Slime: слиз проходить крізь ці стіни й лишає за собою слід на кожній клітині. [Джерело](<https://thinkycollective.itch.io/dr-jelly-and-mr-slime>)
3. **Mined-Out** (`hidden-deduction/mined-out`) — Невидима міна + слід пройдених клітин + replay шляху — два шари клітини і список кроків як дані. [Джерело](<https://en.wikipedia.org/wiki/Mined-Out>)
4. **Evil Eye** (`push-slide/evil-eye`) — Слід крові — запис кожного ходу гравця; у рівнях з кажаном — 16 ходів з номерами фаз. [Джерело](<https://iamshyguy.itch.io/evil-eye>)
5. **Make Trax (Crush Roller)** · **Для першого прототипу** (`maze-arcade/make-trax`) — Пофарбовані клітини. [Джерело](<https://en.wikipedia.org/wiki/Make_Trax>)

## Ціна
Каталог — ☘️. У файлах ігор — ☘️ 2. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`trail-wall` — Після переміщення лиши позаду непрохідну клітину.

## Непевне
—
