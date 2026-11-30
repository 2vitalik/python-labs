---
id: skin-unlock-progression
written: template
kind: new
name_ua: "Скіни відкриваються проходженням"
zone: levels/progression
games: 6
coin: wood
coin_seen: {"wood": 2}
---
# Скіни відкриваються проходженням

## Суть
Скіни відкриваються проходженням. Один описаний варіант — «костюми за проходження». Збережи умову переходу та дані, що переходять у наступний етап. Перевір стан на останньому ході одного етапу й першому ході наступного.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| За якою умовою відкривається наступний рівень | Скіни відкриваються проходженням · костюми за проходження · Levels-sequential + level-unlock за XP (гра відкривається порогом досвіду) | `falling-match/lumines` · `push-slide/cats-love-boxes` · `chess-abstract/chessarama` |

Для чернетки можна взяти вісь «за якою умовою відкривається наступний рівень».

## Приклади
1. **Lumines (Люмінес)** (`falling-match/lumines`) — Unlockables: скіни відкриваються проходженням; theme-select — Single Skin. [Джерело](<https://en.wikipedia.org/wiki/Lumines:_Puzzle_Fusion>)
2. **Cats Love Boxes** (`push-slide/cats-love-boxes`) — Костюми за проходження. [Джерело](<https://store.steampowered.com/app/1961160/Cats_Love_Boxes/>)
3. **Chessarama** (`chess-abstract/chessarama`) — Levels-sequential + level-unlock за XP (гра відкривається порогом досвіду); 100+ пазлів, 100+ челенджів. [Джерело](<https://store.steampowered.com/app/1831830/Chessarama/>)
4. **Trioncube** (`falling-match/trioncube`) — Main-menu: Story · Arcade · Endless · VS · Tutorial · колекція (монети → фони й звуки розбиття). [Джерело](<https://ja.wikipedia.org/wiki/気持ちよさ連鎖パズル_トリオンキューブ>)
5. **Puzzle Scape** · **Для першого прототипу** (`falling-match/puzzle-scape`) — ⏳ підтверджую (Lumines): прибрати всю звʼязну групу кольору. [Джерело](<https://en.wikipedia.org/wiki/Puzzle_Scape>)

## Ціна
Запропонована ціна — ☘️. У файлах ігор — ☘️ 2. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`level-unlock` — У списку рівнів непройдені закриті замком.

## Непевне
—

## Чернетка картки
```yaml
- skin-unlock-progression: "☘️ Скіни відкриваються проходженням ✍️ — ⏳ підтверджую (Lumines)."
```
