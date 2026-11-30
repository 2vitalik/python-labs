---
id: card-keywords
written: template
kind: new
name_ua: "Ключові слова як тригери"
zone: entities/state
games: 10
coin: silver
coin_seen: {"silver": 1}
---
# Ключові слова як тригери

## Суть
Карта з ключовим словом посилається на спільне правило, наприклад «спрацювати при появі» або «дозволити атаку одразу». Збережи набір слів на карті та перевіряй їх у момент відповідної події.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Яку подію змінює слово на карті | Коли викликано міньйона з Opening Gambit, його ефект спрацьовує одразу. · Якщо істота з Breakthrough перемагає в бою, надлишок шкоди дістається ворожому героєві. · Позначка First дає бонус першій розіграній карті ходу | `tactics/duelyst` · `tower-lanes/elder-scrolls-legends` · `tactics/death-howl` |

Для чернетки можна взяти вісь «яку подію змінює слово на карті».

## Приклади
1. **Duelyst** (`tactics/duelyst`) — Коли викликано міньйона з Opening Gambit, його ефект спрацьовує одразу. [Джерело](<https://en.wikipedia.org/wiki/Duelyst>)
2. **The Elder Scrolls: Legends** (`tower-lanes/elder-scrolls-legends`) — Якщо істота з Breakthrough перемагає в бою, надлишок шкоди дістається ворожому героєві. [Джерело](<https://en.wikipedia.org/wiki/The_Elder_Scrolls:_Legends>)
3. **Death Howl** (`tactics/death-howl`) — Позначка First дає бонус першій розіграній карті ходу. Пересування героя до розіграшу зберігає цей бонус. [Джерело](<https://www.screenhype.co.uk/how-to-play-death-howl-a-beginners-guide/>)
4. **Moonsigil Atlas** (`board-digital/moonsigil-atlas`) — Карта Singularity накопичує ключові слова й руни, а потім застосовує їх за один хід. [Джерело](<https://store.steampowered.com/app/3284290/Moonsigil_Atlas/>)
5. **Cross Blitz** · **Для першого прототипу** (`tower-lanes/cross-blitz`) — Міньйон зі Swiftstrike атакує вже в той хід, коли його зіграли. [Джерело](<https://en.wikipedia.org/wiki/Cross_Blitz>)

## Ціна
Запропонована ціна — 🥈. У файлах ігор — 🥈 1. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`card-collection` — Колекція карт гравця.

## Непевне
—

## Чернетка картки
```yaml
- card-keywords: "🥈 Ключові слова як тригери ✍️ — Карта з ключовим словом посилається на спільне правило, наприклад «спрацювати при появі» або «дозволити атаку одразу»."
```
