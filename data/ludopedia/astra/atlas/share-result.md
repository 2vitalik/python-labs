---
id: share-result
written: template
kind: catalog
name_ua: "Поділитись результатом"
zone: interface/results
games: 31
coin: tin
coin_seen: {"wood": 1}
---
# Поділитись результатом

## Суть
Після гри результат копіюється в буфер обміну готовим текстом для чату: назва гри, підсумок і картинка партії — сітка емодзі чи рядок спроб (Wordle). Лише число очок — не ця картка; рядок, з якого позицію можна відновити, — «Стан гри як рядок-код».

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Які дані спроби доступні після завершення | Поширення результату емодзі-сіткою · текстова емодзі-сітка з датою й очками · Kickoff League 🏆⭐ (дата) | `word-number/wordle` · `board-digital/teenyshire` · `thinky/kickoff-league` |

У каталозі слотів немає. Для обговорення можна взяти вісь «які дані спроби доступні після завершення».

## Приклади
1. **Wordle** (`word-number/wordle`) — Share-result: копіювання в буфер тексту «Wordle 196 4/6» + рядки емодзі 🟩🟨⬛ (⬜ у світлій темі) — патерн кольорів без літер. [Джерело](<https://en.wikipedia.org/wiki/Wordle>)
2. **TeenyShire** (`board-digital/teenyshire`) — Share-result: текстова емодзі-сітка з датою й очками. [Джерело](<https://dr-d-king.itch.io/teenyshire>)
3. **Kickoff League** (`thinky/kickoff-league`) — Share-result: рядок «Kickoff League 🏆⭐ (дата)» + по рядку на гол з ⚽ за кожен удар і ⭐ за ідеальний; час — якщо все ідеально і швидко. [Джерело](<https://www.producthunt.com/products/kickoff-league>)
4. **Loopy River (Inkwell Games)** (`pencil-logic/inkwell-loopy-river`) — Share-result з посиланням на сайт; вбудовування в MathJams (/games/loopy-river/mathjams, *.puzzles.mathjam.run). [Джерело](<https://dailygamestoplay.com/games/loopy-river-inkwell-games>)
5. **Alphabear** · **Для першого прототипу** (`word-number/alphabear`) — Share-result: картинка з ведмедем і «дурними» фразами зі слів партії. [Джерело](<https://en.wikipedia.org/wiki/Alphabear>)

## Ціна
Каталог — 🌳. У файлах ігор — ☘️ 1. У знайдених окремих оцінках цієї монетки немає.

## Сусіди
`state-string` — Поточну позицію можна скопіювати рядком (Sokoban RLE, 36 символів Rush Hour) і вставити назад — гра відновлюється.

## Непевне
—
