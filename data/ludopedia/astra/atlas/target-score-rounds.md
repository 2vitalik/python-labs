---
id: target-score-rounds
written: template
kind: new
name_ua: "Раунд: набрати ціль за N ходів"
zone: game-logic/win
games: 5
coin: wood
coin_seen: {"wood": 1}
---
# Раунд: набрати ціль за N ходів

## Суть
Раунд: набрати ціль за N ходів. Після дії, здатної завершити гру, перевір умову на оновленому полі. Для тесту візьми позицію за один хід до перемоги.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Який підсумок дає перемогу або наступну мету | За обмежену кількість ходів гравець накопичує атаку, множить її на Mult і порівнює результат з… · Раунд: набрати ціль за N ходів · Ціль раунду поруч із сумою | `board-digital/dicevaders` · `word-number/wordatro` · `word-number/beyond-words` |

Для чернетки можна взяти вісь «який підсумок дає перемогу або наступну мету».

## Приклади
1. **Dicevaders** (`board-digital/dicevaders`) — За обмежену кількість ходів гравець накопичує атаку, множить її на Mult і порівнює результат з обороною пілота. [Джерело](<https://store.steampowered.com/app/3917700/Dicevaders/>)
2. **Wordatro!** (`word-number/wordatro`) — Ціль рівня поруч із поточним рахунком. [Джерело](<https://store.steampowered.com/app/3140120/Wordatro>)
3. **Beyond Words** (`word-number/beyond-words`) — Ціль раунду поруч із сумою. [Джерело](<https://store.steampowered.com/app/3823370/Beyond_Words/>)
4. **Cursed Words** (`word-number/cursed-words`) — Ціль зустрічі поруч із рахунком. [Джерело](<https://store.steampowered.com/app/3856460/>)
5. **Watchword** · **Для першого прототипу** (`word-number/watchword`) — За кілька раундів треба набрати ціль випробування (trial), яке ускладнює Вартовий (Watchguard) зі своїм правилом. [Джерело](<https://store.steampowered.com/app/2906730/Watchword/>)

## Ціна
Запропонована ціна — ☘️. У файлах ігор — ☘️ 1. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`turn-limit-score` — Очки за обмежену кількість ходів.

## Непевне
—

## Чернетка картки
```yaml
- target-score-rounds: "☘️ Раунд: набрати ціль за N ходів ✍️ — Раунд: набрати ціль за N ходів."
```
