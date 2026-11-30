---
id: profile-stats
written: template
kind: catalog
name_ua: "Статистика профілю"
zone: interface/results
games: 47
coin: tin
coin_seen: {}
---
# Статистика профілю

## Суть
Гра рахує партії за весь час — щонайменше три показники: зіграно, виграно, відсоток, найдовша серія, середній час — і сама зберігає їх між запусками; показати можна будь-де, окремий екран — «Вікно статистики». Найкращий результат — «Рекорд»; статистику, яку рахує й зберігає сервер, — «Профіль гравця на сервері» (лаба 5).

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Які дані спроби доступні після завершення | статистика · Stats-window / profile-window: партій, перемог, середній бал за хід, найкраще слово · історія результатів в акаунті | `word-number/wordle` · `word-number/scrabble` · `hidden-deduction/clues-by-sam` |

У каталозі слотів немає. Для обговорення можна взяти вісь «які дані спроби доступні після завершення».

## Приклади
1. **Wordle** (`word-number/wordle`) — Статистика. [Джерело](<https://en.wikipedia.org/wiki/Wordle>)
2. **Scrabble (цифрові версії; Words With Friends)** (`word-number/scrabble`) — Stats-window / profile-window: партій, перемог, середній бал за хід, найкраще слово. [Джерело](<https://en.wikipedia.org/wiki/Scrabble>)
3. **Clues by Sam** (`hidden-deduction/clues-by-sam`) — Profile-window (акаунт): історія результатів, пазли поточного й минулого тижня. [Джерело](<https://cluesbysam.com/>)
4. **Mine Bombers** (`dig-gravity/mine-bombers`) — Profile-window / stats-window — екран імен: список гравців (створити, видалити, активувати), статистика вибраного (скарби, смерті) і графік середнього успіху з гри в гру (v3.1). [Джерело](<https://www.dosgames.com/game/mine-bombers>)
5. **Tales of Maj'Eyal** · **Для першого прототипу** (`roguelike/tales-of-maj-eyal`) — Achievements-window, онлайн-профіль (profile-stats), чат у грі; end-screen. [Джерело](<https://en.wikipedia.org/wiki/Tales_of_Maj%27Eyal>)

## Ціна
Каталог — 🌳. Окремої оцінки, однозначно прив’язаної до цієї механіки, у вибірці не знайдено.

## Сусіди
`score-records` — Гра памʼятає найкращий результат (очки, час, ходи) — на всю гру чи на кожен рівень, це одна картка, — показує поруч із поточним і каже, коли побито.

## Непевне
—
