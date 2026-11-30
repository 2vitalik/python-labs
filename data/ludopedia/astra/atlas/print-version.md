---
id: print-version
written: template
kind: new
name_ua: "Версія для друку"
zone: interface/render
games: 10
coin: tin
coin_seen: {"tin": 1}
---
# Версія для друку

## Суть
Версія для друку. Для першої реалізації відтвори дію з останнього прикладу й перевір результат на одному ході.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Яка частина поля видима і в якому масштабі | Версія для друку · PDF і книжка · Версія для друку (PDF розворотами / буклетом) | `word-number/codeword` · `pencil-logic/rondoku` · `pencil-logic/cert` |

Для чернетки можна взяти вісь «яка частина поля видима і в якому масштабі».

## Приклади
1. **Codeword** (`word-number/codeword`) — Print-view: версія для друку (simplydailypuzzles). [Джерело](<https://simplydailypuzzles.com/daily-codeword/how-to-play.html>)
2. **Rondoku** (`pencil-logic/rondoku`) — Levels-sequential: 70 пазлів «зі зростанням складності»; нове правило (квітки) зʼявляється посеред книжки — у PDF після 11 пазлів. [Джерело](<https://store.steampowered.com/app/3791600/Rondoku/>)
3. **CERT** (`pencil-logic/cert`) — Версія для друку (PDF розворотами / буклетом). [Джерело](<https://tjm35.itch.io/cert>)
4. **12 Word Searches** (`word-number/12-word-searches`) — Версії для екрана й друку (PDF, буклет). [Джерело](<https://playcebo.itch.io/12-word-searches>)
5. **Spiral puzzle (Спіральний кросворд)** · **Для першого прототипу** (`word-number/spiral-puzzle`) — У цифровій версії help-window: пояснення міток a-b і двох напрямів. [Джерело](<https://en.wikipedia.org/wiki/Spiral_puzzle>)

## Ціна
Запропонована ціна — 🌳. У файлах ігор — 🌳 1. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`player-camera` — Мапа більша за екран: видно шматок навколо гравця, і він зсувається, коли гравець іде, не виїжджаючи за краї мапи.

## Непевне
—

## Чернетка картки
```yaml
- print-version: "🌳 Версія для друку ✍️ — Версія для друку."
```
