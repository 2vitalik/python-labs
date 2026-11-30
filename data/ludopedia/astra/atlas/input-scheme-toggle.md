---
id: input-scheme-toggle
written: template
kind: new
name_ua: "Схема вводу: дві кнопки / одна кнопка-цикл"
zone: interface/input
games: 14
coin: wood
coin_seen: {"wood": 1}
---
# Схема вводу: дві кнопки / одна кнопка-цикл

## Суть
Схема вводу: дві кнопки / одна кнопка-цикл. Один описаний варіант — «перемикач стіна/маркер». Перетвори дію гравця на команду з потрібними параметрами. Перевір результат на конкретній позиції, зокрема біля краю поля.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Що допомагає гравцеві вибрати наступну дію | перемикач стіна/маркер · Tatham Preferences: перепризначити, яка кнопка миші що робить (+input-scheme-toggle) · кнопка = колір / цикл | `pencil-logic/logic-bombs` · `pencil-logic/kuromasu` · `pencil-logic/yin-yang` |

Для чернетки можна взяти вісь «що допомагає гравцеві вибрати наступну дію».

## Приклади
1. **Logic Bombs** (`pencil-logic/logic-bombs`) — Миша: клік по клітині ставить стіну або маркер; для гри однією кнопкою (категорія «Mouse Only Option») кнопка в правому нижньому куті перемикає, що ставить клік — стіну чи маркер. [Джерело](<https://store.steampowered.com/app/3816700/Logic_Bombs/>)
2. **Kuromasu (Kurodoko, Range) + Cave (Bag)** (`pencil-logic/kuromasu`) — Tatham Preferences: перепризначити, яка кнопка миші що робить (+input-scheme-toggle). [Джерело](<https://en.wikipedia.org/wiki/Kuromasu>)
3. **Yin-Yang (Інь-Ян, Shiromaru-Kuromaru)** (`pencil-logic/yin-yang`) — Кнопка = колір / цикл. [Джерело](<https://erikdemaine.org/fonts/yinyang/>)
4. **Hitori (Хіторі, Singles)** (`pencil-logic/hitori`) — Схема вводу: дві кнопки / одна кнопка-цикл. [Джерело](<https://en.wikipedia.org/wiki/Hitori>)
5. **Light Up (Akari, Бідзюцукан)** · **Для першого прототипу** (`pencil-logic/light-up`) — Мітка, що блокує лампу (guarded input), — приклад валідації вводу. [Джерело](<https://en.wikipedia.org/wiki/Light_Up_(puzzle)>)

## Ціна
Запропонована ціна — ☘️. У файлах ігор — ☘️ 1. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`cell-shade-toggle` — Дія над клітиною змінює її позначку.

## Непевне
—

## Чернетка картки
```yaml
- input-scheme-toggle: "☘️ Схема вводу: дві кнопки / одна кнопка-цикл ✍️ — Схема вводу: дві кнопки / одна кнопка-цикл."
```
