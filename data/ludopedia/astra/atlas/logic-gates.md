---
id: logic-gates
written: template
kind: new
name_ua: "Логічні вентилі з клітин"
zone: entities/move
games: 8
coin: bronze
coin_seen: {"bronze": 1}
---
# Логічні вентилі з клітин

## Суть
Логічні вентилі з клітин. Один описаний варіант — «живлення як звʼязність дротів». Побудуй маленьке поле з краєм і перешкодою. Один виклик правила має повертати наступну позицію сутності для кожного з цих випадків.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Спосіб перевірки | пошук у ширину · лічильник | `build-sim/core-keeper` · `program-robots/virtual-circuit-board` |
| Об’єкт і його поведінка | живлення як звʼязність дротів · Подієвий симулятор вентилів з лічильником активних входів · Логічні вентилі з клітин | `build-sim/core-keeper` · `program-robots/virtual-circuit-board` · `build-sim/minecraft-redstone` |

Для чернетки можна взяти вісь «спосіб перевірки».

## Приклади
1. **Core Keeper — сітковий шар (копання, ферма, автоматизація)** (`build-sim/core-keeper`) — Мережа живлення: компонента звʼязності дротів від генератора (BFS при кожній зміні) — ; логічні вентилі з затримкою. [Джерело](<https://en.wikipedia.org/wiki/Core_Keeper>)
2. **Virtual Circuit Board (VCB)** (`program-robots/virtual-circuit-board`) — Подієвий симулятор вентилів з лічильником активних входів (AND як «скільки ще бракує»). [Джерело](<https://store.steampowered.com/app/1885690/>)
3. **Minecraft — редстоун** (`build-sim/minecraft-redstone`) — Репітер-діод із затримкою 1–4 і факел-NOT: на них уже будуються вентилі AND/OR/XOR (подієва модель з чергою запланованих оновлень). [Джерело](<https://en.wikipedia.org/wiki/Minecraft>)
4. **Turing Complete** (`program-robots/turing-complete`) — Вентилі AND, NAND, NOR, NOT, OR, XNOR, XOR, 3-pin AND/OR — булева функція. [Джерело](<https://store.steampowered.com/app/1444480/Turing_Complete/>)
5. **Factory Town** · **Для першого прототипу** (`build-sim/factory-town`) — Логічні блоки як граф із 1/0 і числами: тумблер, булеві, лічильник, таймер, засувка-тригер, Delta. [Джерело](<https://store.steampowered.com/app/860890/Factory_Town/>)

## Ціна
Запропонована ціна — 🥉. У файлах ігор — 🥉 1. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`visited-trail` — Клітини, які гравець пройшов, лишаються позначеними слідом — видно, де він уже був (Mined-Out).

## Непевне
—

## Чернетка картки
```yaml
- logic-gates: "🥉 Логічні вентилі з клітин ✍️ — Логічні вентилі з клітин."
```
