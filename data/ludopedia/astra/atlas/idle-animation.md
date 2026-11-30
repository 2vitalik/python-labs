---
id: idle-animation
written: template
kind: catalog
name_ua: "Анімація очікування"
zone: interface/graphics
games: 6
coin: tin
coin_seen: {}
---
# Анімація очікування

## Суть
Сутності, що стоять на місці, «живуть»: спрайт по таймеру, а не за ходами, перемикає 2–4 кадри — моргання, покачування, дихання (рослини PvZ); свій цикл кадрів щонайменше у двох типів сутностей. Плавний рух між клітинами — «Анімація руху».

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Яка подія запускає зміну зображення | патч · мешканці · DadHog засинає | `grid-platformer/amazoo` · `thinky/fish-fillets` · `push-slide/prickle` |

У каталозі слотів немає. Для обговорення можна взяти вісь «яка подія запускає зміну зображення».

## Приклади
1. **AmaZoo** (`grid-platformer/amazoo`) — Патч. [Джерело](<https://store.steampowered.com/app/3066360/AmaZoo/>)
2. **Fish Fillets** (`thinky/fish-fillets`) — Мешканці. [Джерело](<https://en.wikipedia.org/wiki/Fish_Fillets>)
3. **Prickle (Sunbird Studio)** (`push-slide/prickle`) — DadHog засинає. [Джерело](<https://store.steampowered.com/app/2759760/>)
4. **Clover's Quadrants** (`thinky/clovers-quadrants`) — Символи погойдуються. [Джерело](<https://store.steampowered.com/app/3191170/Clovers_Quadrants/>)
5. **Secure** · **Для першого прототипу** (`thinky/secure`) — Дихання. [Джерело](<https://toombler.itch.io/secure>)

## Ціна
Каталог — 🌳. Окремої оцінки, однозначно прив’язаної до цієї механіки, у вибірці не знайдено.

## Сусіди
`movement-animation` — Сутності не перескакують з клітини в клітину, а плавно їдуть через проміжні положення — щонайменше чотири кадри на крок (плитки 2048, ящик у Sokoban, танк).

## Непевне
—
