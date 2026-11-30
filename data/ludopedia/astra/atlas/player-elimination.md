---
id: player-elimination
written: template
kind: new
name_ua: "Вибування сторони посеред партії"
zone: game-logic/lose
games: 13
coin: tin
coin_seen: {"tin": 1, "bronze": 1}
---
# Вибування сторони посеред партії

## Суть
Вибування сторони посеред партії. Один описаний варіант — «Вибування без легального ходу, решта грає». Перевір умову поразки відразу після дії, що може її спричинити. Окремий приклад має показати останній стан, у якому ще можна грати.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Який стан завершує участь у грі | Вибування без легального ходу, решта грає · вибування з турніру · Вибування сторони посеред партії | `board-digital/taluva` · `hidden-deduction/boomboombattle` · `chess-abstract/four-player-chess` |

Для чернетки можна взяти вісь «який стан завершує участь у грі».

## Приклади
1. **Taluva (Талува)** (`board-digital/taluva`) — Вибування без легального ходу, решта грає. [Джерело](<https://www.ultraboardgames.com/taluva/game-rules.php>)
2. **BoomBoomBattle** (`hidden-deduction/boomboombattle`) — Гравець вибуває з турніру, гра триває для інших (уже пропонувався). [Джерело](<https://unitendded.itch.io/boomboombattle>)
3. **Four-player chess (шахи на чотирьох)** (`chess-abstract/four-player-chess`) — Вибування сторони посеред партії. [Джерело](<https://en.wikipedia.org/wiki/Four-player_chess>)
4. **Devil Dice (XI)** (`falling-match/devil-dice`) — Wars: останній живий. [Джерело](<https://ja.wikipedia.org/wiki/XI_(ゲーム)>)
5. **Squabble** · **Для першого прототипу** (`word-number/squabble`) — Вибування; місце = кількість живих на цей момент. [Джерело](<https://en.wikipedia.org/wiki/Squabble_(video_game)>)

## Ціна
Запропонована ціна — 🌳. У файлах ігор — 🌳 1 · 🥉 1. Серед оцінок є така сама монетка. Для порівняння варто однаково зафіксувати параметр «який стан завершує участь у грі».

## Сусіди
`player-death` — Життя скінчились (лічильник «життя» = 0) — гра закінчується.

## Непевне
—

## Чернетка картки
```yaml
- player-elimination: "🌳 Вибування сторони посеред партії ✍️ — Вибування сторони посеред партії."
```
