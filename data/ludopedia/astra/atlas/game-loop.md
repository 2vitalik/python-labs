---
id: game-loop
written: template
kind: catalog
name_ua: "Цикл: ввід → оновлення → вивід"
zone: code/architecture
games: 74
coin: tin
coin_seen: {"bronze": 1}
---
# Цикл: ввід → оновлення → вивід

## Суть
Ігровий цикл розкладено на три кроки — прочитати ввід, оновити стан, намалювати, — кожен своєю функцією чи методом (handle_input, update, render), і вороги з таймерами оновлюються в тому ж update, і в покроковій грі теж. Показати: цикл і три функції. Поверх «Ігровий цикл до виграшу чи програшу» (лаба 1); тіки за годинником — властивість поля «Реальний час».

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Що запускає наступний крок гри | тікає, хід — подія · кадр + підкроки · тіки | `chess-abstract/tamsk` · `program-robots/elevator-saga` · `build-sim/minecraft-redstone` |

У каталозі слотів немає. Для обговорення можна взяти вісь «що запускає наступний крок гри».

## Приклади
1. **TAMSK** (`chess-abstract/tamsk`) — Покроковий двіжок із безперервними годинниками на кожній фігурі: game-loop тікає, хід — подія. [Джерело](<https://www.gipf.com/tamsk/rules/rules.html>)
2. **Elevator Saga** (`program-robots/elevator-saga`) — Час — секунди симуляції: кадр ділиться на підкроки dtMax, update гравця викликається раз за кадр; масштаб часу — кнопки −/+, за замовчуванням ×2. [Джерело](<https://play.elevatorsaga.com/>)
3. **Minecraft — редстоун** (`build-sim/minecraft-redstone`) — Тіки. [Джерело](<https://en.wikipedia.org/wiki/Minecraft>)
4. **Kye** (`push-slide/kye`) — Real-time тіки. [Джерело](<http://www.kye.me.uk/description.html>)
5. **Brian's Brain і Seeds** · **Для першого прототипу** (`build-sim/brians-brain-seeds`) — Тік = покоління; синхронне оновлення з повного старого стану (подвійний буфер). [Джерело](<https://en.wikipedia.org/wiki/Brian%27s_Brain>)

## Ціна
Каталог — 🌳. У файлах ігор — 🥉 1. У знайдених окремих оцінках цієї монетки немає.

## Сусіди
`logic-render-split` — Обовʼязкове в лабі 3.

## Непевне
—
