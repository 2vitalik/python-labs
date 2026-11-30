---
id: bench-and-board
written: template
kind: new
name_ua: "Лава і поле з лімітом"
zone: entities/state
games: 5
coin: tin
coin_seen: {"tin": 1}
---
# Лава і поле з лімітом

## Суть
Лава і поле з лімітом. Запиши початкове значення властивості й подію, після якої воно змінюється. Для перевірки порівняй стан сутності до і після цієї події.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Де зберігаються фігури до виходу на поле | Лава і поле з лімітом · Поза полем у кожного: лава · Game-screen: гексова арена, лава | `tower-lanes/teamfight-tactics` · `chess-abstract/pokemon-duel` · `tower-lanes/merge-tactics` |

Для чернетки можна взяти вісь «де зберігаються фігури до виходу на поле».

## Приклади
1. **Teamfight Tactics (TFT)** (`tower-lanes/teamfight-tactics`) — Лава (bench) — склад юнітів поза боєм; не воюють. [Джерело](<https://en.wikipedia.org/wiki/Teamfight_Tactics>)
2. **Pokémon Duel (Pokémon Comaster)** (`chess-abstract/pokemon-duel`) — Поза полем у кожного: лава (6 фігур на старті), Покемон-центр (ПЦ, ≤ 2 фігури), зона «вилучених до кінця дуелі» (прокляття), рука пластин. [Джерело](<https://en.wikipedia.org/wiki/Pok%C3%A9mon_Duel>)
3. **Merge Tactics (Clash Royale)** (`tower-lanes/merge-tactics`) — Game-screen: гексова арена, лава (bench), магазин, trait-tracker (custom-ui: активні трейти з порогами), еліксир, портрети 4 гравців з HP. [Джерело](<https://supercell.com/en/games/clashroyale/blog/release-notes/merge-tactics-season-11-november-changes/>)
4. **Dota Auto Chess** (`tower-lanes/dota-auto-chess`) — Лава — запас фігур поза боєм. [Джерело](<https://en.wikipedia.org/wiki/Dota_Auto_Chess>)
5. **Dota Underlords** · **Для першого прототипу** (`tower-lanes/dota-underlords`) — Ядро те саме: купуєш героїв, тримаєш у запасі або ставиш на квадратну дошку 8×8, три однакові зливаються в сильнішого, альянси дають бонуси, бій іде сам. [Джерело](<https://en.wikipedia.org/wiki/Dota_Underlords>)

## Ціна
Запропонована ціна — 🌳. У файлах ігор — 🌳 1. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`unit-xp-skills` — Сутність отримує досвід за дії — перемоги, зібране, пройдене — і на порогах досвіду переходить на новий рівень з новим умінням, а не лише з більшими числами.

## Непевне
—

## Чернетка картки
```yaml
- bench-and-board: "🌳 Лава і поле з лімітом ✍️ — Лава і поле з лімітом."
```
