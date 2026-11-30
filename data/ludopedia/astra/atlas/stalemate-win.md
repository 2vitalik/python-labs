---
id: stalemate-win
written: template
kind: new
name_ua: "Пат як перемога"
zone: game-logic/win
games: 6
coin: wood
coin_seen: {"wood": 2}
---
# Пат як перемога

## Суть
Пат як перемога. Один описаний варіант — «перемога, коли поле заблоковане». Після дії, здатної завершити гру, перевір умову на оновленому полі. Для тесту візьми позицію за один хід до перемоги.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Яку кінцеву конфігурацію перевіряють | перемога, коли поле заблоковане · Пат як перемога · Пат = перемога запатованого | `push-slide/mendel-palace` · `chess-abstract/chaturanga-shatranj` · `chess-abstract/chess-rule-twists` |

Для чернетки можна взяти вісь «яку кінцеву конфігурацію перевіряють».

## Приклади
1. **Mendel Palace (Quinty)** (`push-slide/mendel-palace`) — Stalemate-перемога: «усі плитки заблоковані» як друга умова. [Джерело](<https://en.wikipedia.org/wiki/Mendel_Palace>)
2. **Chaturanga / Shatranj (Чатуранга / Шатрандж)** (`chess-abstract/chaturanga-shatranj`) — Пат дає перемогу (окремо від draw, щоб таблиця результатів була даними). [Джерело](<https://en.wikipedia.org/wiki/Shatranj>)
3. **Шахи з твістом правил (Duck, Kung-Fu, Quantum, Kriegspiel/Dark, Alice, Avalanche, Hostage)** (`chess-abstract/chess-rule-twists`) — Пат = перемога запатованого. [Джерело](<https://www.chess.com/terms/duck-chess>)
4. **Duck Chess (Качині шахи)** (`chess-abstract/duck-chess`) — Прибрати шах: перемога за взяттям короля, пат = перемога запатованого — ; але тоді перевірка no_moves має враховувати ходи під удар. [Джерело](<https://www.chess.com/terms/duck-chess>)
5. **Шахи без країв — циліндричні (Cylinder) і кругові (Circular / Byzantine)** · **Для першого прототипу** (`chess-abstract/wraparound-chess`) — Історичні правила: пат-перемога, голий король, знищення заблокованих пішаків. [Джерело](<https://en.wikipedia.org/wiki/Circular_chess>)

## Ціна
Запропонована ціна — ☘️. У файлах ігор — ☘️ 2. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`king-capture-win` — Перемога взяттям короля (без шаху).

## Непевне
—

## Чернетка картки
```yaml
- stalemate-win: "☘️ Пат як перемога ✍️ — Пат як перемога."
```
