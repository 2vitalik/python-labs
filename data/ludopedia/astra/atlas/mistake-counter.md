---
id: mistake-counter
written: template
kind: new
name_ua: "Помилка рахується, а не вбиває"
zone: game-logic/lose
games: 5
coin: wood
coin_seen: {"wood": 1}
---
# Помилка рахується, а не вбиває

## Суть
Помилка рахується, а не вбиває. Перевір умову поразки відразу після дії, що може її спричинити. Окремий приклад має показати останній стан, у якому ще можна грати.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Геометрія | ряд або стовпець · зв’язна область | `hidden-deduction/polimines` · `hidden-deduction/hexcells` |
| Умова або наслідок правила | Помилка рахується, а не вбиває · Лічильник помилок прихований, але в таблиці рекордів помилка йде · Game-screen: поле довільної форми, числа рядків і стовпців, числа сапера на… | `hidden-deduction/hexcells` · `pencil-logic/liquidum` · `hidden-deduction/polimines` |

Для чернетки можна взяти вісь «геометрія».

## Приклади
1. **Hexcells / Hexcells Plus / Hexcells Infinite** (`hidden-deduction/hexcells`) — Пазли ручні, кожен розвʼязний логікою; помилка не вбиває, лише рахується. [Джерело](<https://en.wikipedia.org/wiki/Hexcells>)
2. **Liquidum** (`pencil-logic/liquidum`) — Лічильник помилок прихований, але в таблиці рекордів помилка йде. [Джерело](<https://store.steampowered.com/app/2716690/Liquidum/>)
3. **Polimines / Polimines 2** (`hidden-deduction/polimines`) — Game-screen: поле довільної форми, числа рядків і стовпців, числа сапера на видалених, mistake-counter (P2). [Джерело](<https://store.steampowered.com/app/2328730/>)
4. **Alien Cartographer** (`hidden-deduction/alien-cartographer`) — Гравець підтверджує для клітини пару «будівля + колір»; правильна відповідь відкриває число-підказку, хибна — рахується як помилка, четверта перезапускає рівень. [Джерело](<https://store.steampowered.com/app/3134580/Alien_Cartographer/>)
5. **Patterna** · **Для першого прототипу** (`hidden-deduction/patterna`) — Mode-hardcore: одна помилка — рівень програно. [Джерело](<https://store.steampowered.com/app/503860/>)

## Ціна
Запропонована ціна — ☘️. У файлах ігор — ☘️ 1. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`runtime-error-stop` — Помилка виконання зупиняє програму.

## Непевне
—

## Чернетка картки
```yaml
- mistake-counter: "☘️ Помилка рахується, а не вбиває ✍️ — Помилка рахується, а не вбиває."
```
