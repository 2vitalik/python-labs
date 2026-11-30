---
id: vision-cone
written: template
kind: new
name_ua: "Конус зору з периферією"
zone: entities/state
games: 6
coin: bronze
coin_seen: {"bronze": 3}
---
# Конус зору з периферією

## Суть
Конус зору з периферією. Один описаний варіант — «Дуга зору перед сутністю з радіусом». Запиши початкове значення властивості й подію, після якої воно змінюється. Для перевірки порівняй стан сутності до і після цієї події.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Які клітини видно з позиції спостерігача | Дуга зору перед сутністю з радіусом · Сектор огляду від напрямку погляду · конуси вартових, розмір за Heat | `hidden-deduction/nuns-on-the-run` · `tactics/laser-squad` · `tactics/hard-west` |

Для чернетки можна взяти вісь «які клітини видно з позиції спостерігача».

## Приклади
1. **Nuns on the Run** (`hidden-deduction/nuns-on-the-run`) — Дуга зору перед сутністю з радіусом. [Джерело](<https://mind-maze.uk/nuns-on-the-run/rules/notr-rules.pdf>)
2. **Rebelstar / Laser Squad** (`tactics/laser-squad`) — Сектор огляду 90° від напрямку погляду + туман (кут + raycast). [Джерело](<https://en.wikipedia.org/wiki/Laser_Squad>)
3. **Hard West** (`tactics/hard-west`) — Вартовий (стелс-фаза) — нерухомий; конус = Heat зброї. [Джерело](<https://en.wikipedia.org/wiki/Hard_West>)
4. **Invisible, Inc.** (`tactics/invisible-inc`) — Конус зору з периферією (noticed vs seen) і станами охоронця patrol → noticed → searching → alerted (FSM + видимість). [Джерело](<https://store.steampowered.com/app/243970/Invisible_Inc/>)
5. **RoboSport** · **Для першого прототипу** (`tactics/robosport`) — Прапор (Capture the Flag) — видно лише зі скану ≤8 клітин; падає, якщо носія знищено. [Джерело](<https://en.wikipedia.org/wiki/RoboSport>)

## Ціна
Запропонована ціна — 🥉. У файлах ігор — 🥉 3. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`status-effects` — Отрута, горіння, заморозка: стан зі стеками — повторне накладання додає стеки, а не лише оновлює таймер.

## Непевне
—

## Чернетка картки
```yaml
- vision-cone: "🥉 Конус зору з периферією ✍️ — Конус зору з периферією."
```
