---
id: overwatch
written: template
kind: new
name_ua: "Реакційний постріл/засідка"
zone: entities/combat
games: 7
coin: tin
coin_seen: {"tin": 1, "bronze": 1}
---
# Реакційний постріл/засідка

## Суть
Реакційний постріл/засідка. Один описаний варіант — «Реакційний постріл по руху». Спершу задай позиції учасників і відтвори один удар. Перевір його наслідок окремо для цілі в зоні дії та поза нею.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Яка дія суперника запускає відповідь | Реакційний постріл по руху · Реакційний постріл/засідка · Ворог зробив крок у полі зору (overwatch) | `tactics/xcom` · `tactics/invisible-inc` · `tactics/fort-triumph` |

Для чернетки можна взяти вісь «яка дія суперника запускає відповідь».

## Приклади
1. **XCOM: Enemy Unknown / XCOM 2** (`tactics/xcom`) — Реакційний постріл по руху. [Джерело](<https://en.wikipedia.org/wiki/XCOM:_Enemy_Unknown>)
2. **Invisible, Inc.** (`tactics/invisible-inc`) — Реакційний постріл/засідка. [Джерело](<https://store.steampowered.com/app/243970/Invisible_Inc/>)
3. **Fort Triumph** (`tactics/fort-triumph`) — Ворог зробив крок у полі зору (overwatch). [Джерело](<https://store.steampowered.com/app/612570>)
4. **HeroQuest + Space Hulk (настільні данжен-кроулери на сітці)** (`tactics/heroquest-space-hulk`) — Термінатор має таймер на хід і приховані командні очки, а overwatch стріляє в ході суперника. [Джерело](<https://en.wikipedia.org/wiki/HeroQuest>)
5. **Mutant Year Zero: Road to Eden** · **Для першого прототипу** (`tactics/mutant-year-zero`) — Розділення загону й розставлення засідки поза боєм. [Джерело](<https://en.wikipedia.org/wiki/Mutant_Year_Zero:_Road_to_Eden>)

## Ціна
Запропонована ціна — 🌳. У файлах ігор — 🌳 1 · 🥉 1. Серед оцінок є така сама монетка. Для порівняння варто однаково зафіксувати параметр «яка дія суперника запускає відповідь».

## Сусіди
`projectile-shot` — Стрілець породжує снаряд у бік погляду.

## Непевне
—

## Чернетка картки
```yaml
- overwatch: "🌳 Реакційний постріл/засідка ✍️ — Реакційний постріл/засідка."
```
