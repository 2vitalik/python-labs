---
id: star-up-merge
written: template
kind: new
name_ua: "Три копії → вища зірка"
zone: entities/legality
games: 9
coin: bronze
coin_seen: {"bronze": 1}
---
# Три копії → вища зірка

## Суть
Три копії → вища зірка. Один описаний варіант — «бронза → срібло → золото → діамант». Відокрем перевірку дозволеного ходу від зміни поля. Для забороненого ходу позиція перед спробою та після неї має збігатися.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| За яких умов дві фігури зливаються | бронза → срібло → золото → діамант · Три копії → вища зірка · Злиття копій у сильнішу форму (star-up) + приховані рецепти пар | `falling-match/monsters-ate-my-condo` · `tower-lanes/teamfight-tactics` · `hidden-deduction/necrosweeper` |

Для чернетки можна взяти вісь «за яких умов дві фігури зливаються».

## Приклади
1. **Monsters Ate My Condo** (`falling-match/monsters-ate-my-condo`) — Бронза → срібло → золото → діамант. [Джерело](<https://en.wikipedia.org/wiki/Monsters_Ate_My_Condo>)
2. **Teamfight Tactics (TFT)** (`tower-lanes/teamfight-tactics`) — Три копії → вища зірка. [Джерело](<https://en.wikipedia.org/wiki/Teamfight_Tactics>)
3. **Necrosweeper** (`hidden-deduction/necrosweeper`) — Злиття копій у сильнішу форму (star-up) + приховані рецепти пар. [Джерело](<https://studio-ahn.itch.io/necrosweeper>)
4. **Battle Chef Brigade** (`falling-match/battle-chef-brigade`) — Три однакові самоцвіти в ряд або стовпець зливаються в один самоцвіт наступного рівня (1 → 2 → 3); що більше самоцвітів 3-го рівня потрібного смаку, то вища оцінка суддів. [Джерело](<https://en.wikipedia.org/wiki/Battle_Chef_Brigade>)
5. **Dota Auto Chess** · **Для першого прототипу** (`tower-lanes/dota-auto-chess`) — Три однакові фігури зливаються в 2★, три 2★ — у 3★; раси й класи дають синергії за кількістю. [Джерело](<https://en.wikipedia.org/wiki/Dota_Auto_Chess>)

## Ціна
Запропонована ціна — 🥉. У файлах ігор — 🥉 1. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`tile-merge` — Дві однакові плитки, що зʼїхались, стають однією з подвоєним значенням (2 + 2 = 4 у 2048), різні — стоять поруч.

## Непевне
—

## Чернетка картки
```yaml
- star-up-merge: "🥉 Три копії → вища зірка ✍️ — Три копії → вища зірка."
```
