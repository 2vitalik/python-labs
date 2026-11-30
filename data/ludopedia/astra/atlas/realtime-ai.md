---
id: realtime-ai
written: template
kind: catalog
name_ua: "AI в реальному часі"
zone: entities/move
games: 41
coin: gold
coin_seen: {"gold": 2}
---
# AI в реальному часі

## Суть
Сутність-суперник у реальному часі сама обирає, куди повернути, щоб вижити довше за гравця: оцінює вільний простір заливкою і дивиться на кілька кроків уперед з урахуванням ходів гравця (minimax чи поділ поля) — змійка-бот у Snake, мотоцикл у Tron; сама заливка без погляду вперед — ще не ця картка. Хід за цілу сторону в покроковій грі — «AI-суперник».

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Як перетворюються команди руху | Жовта, Tan і некеровані лінії · червоні, Terminator · робот Boardspace | `maze-arcade/snafu` · `build-sim/simant` · `chess-abstract/tamsk` |

У каталозі слотів немає. Для обговорення можна взяти вісь «як перетворюються команди руху».

## Приклади
1. **Snafu (Intellivision)** (`maze-arcade/snafu`) — Жовта і Tan-лінії (Trap) — у частині варіацій — до 4 ліній на екрані. [Джерело](<https://en.wikipedia.org/wiki/Snafu_(video_game)>)
2. **SimAnt** (`build-sim/simant`) — Red Terminator — ініціатор червоних: шукає їжу й вербує проти чорних; загинув — випадкова червона займає місце. [Джерело](<https://en.wikipedia.org/wiki/SimAnt>)
3. **TAMSK** (`chess-abstract/tamsk`) — Main-menu / lobby-window (Boardspace): кімнати, суперник людина або робот. [Джерело](<https://www.gipf.com/tamsk/rules/rules.html>)
4. **King's Bounty: The Legend (King's Bounty. Легенда о рыцаре)** (`tactics/kings-bounty-the-legend`) — Армії на мапі. [Джерело](<https://en.wikipedia.org/wiki/King%27s_Bounty:_The_Legend>)
5. **Hyper Chinese Chess (即时象棋：旧棋新弈, сянці в реальному часі)** · **Для першого прототипу** (`chess-abstract/hyper-chinese-chess`) — AI в реальному часі, що планує серію ходів під накопичені AP. [Джерело](<https://store.steampowered.com/app/4059530/>)

## Ціна
Каталог — 🥇. У файлах ігор — 🥇 2. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`ai-opponent` — Компʼютер грає за цілу сторону в покроковій грі — шахи, шашки, хрестики-нулики, реверсі: щоходу обирає один хід серед усіх дозволених.

## Непевне
—
