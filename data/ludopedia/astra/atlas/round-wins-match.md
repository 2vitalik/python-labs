---
id: round-wins-match
written: template
kind: new
name_ua: "Матч до N виграних раундів"
zone: game-logic/win
games: 5
coin: wood
coin_seen: {"wood": 2}
---
# Матч до N виграних раундів

## Суть
Матч до N виграних раундів. Один описаний варіант — «матч до двох виграних ігор». Після дії, здатної завершити гру, перевір умову на оновленому полі. Для тесту візьми позицію за один хід до перемоги.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Який підсумок дає перемогу або наступну мету | Матч до N виграних раундів · матч до двох виграних ігор · Матч виграно | `maze-arcade/pac-man-battle-royale` · `word-number/blockbusters` · `word-number/hollywood-squares` |

Для чернетки можна взяти вісь «який підсумок дає перемогу або наступну мету».

## Приклади
1. **Pac-Man Battle Royale** (`maze-arcade/pac-man-battle-royale`) — Переможець матчу — найбільше виграних раундів. [Джерело](<https://en.wikipedia.org/wiki/Pac-Man_Battle_Royale>)
2. **Blockbusters** (`word-number/blockbusters`) — Партія: гра до шляху → матч до двох виграних ігор → бонусний раунд Gold Run на 60 секунд. [Джерело](<https://en.wikipedia.org/wiki/Blockbusters_(British_game_show)>)
3. **Tunneler** (`dig-gravity/tunneler`) — Матч до N виграних раундів. [Джерело](<https://dosgames.com/game/tunneler/>)
4. **Hollywood Squares** (`word-number/hollywood-squares`) — Матч виграно. [Джерело](<https://en.wikipedia.org/wiki/Hollywood_Squares>)
5. **Knight Move** · **Для першого прототипу** (`maze-arcade/knight-move`) — (вже. [Джерело](<https://en.wikipedia.org/wiki/Knight_Move>)

## Ціна
Запропонована ціна — ☘️. У файлах ігор — ☘️ 2. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`multi-round-match` — Матч з раундів до N очок.

## Непевне
—

## Чернетка картки
```yaml
- round-wins-match: "☘️ Матч до N виграних раундів ✍️ — (вже."
```
