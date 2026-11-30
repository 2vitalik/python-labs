---
id: checkmate
written: template
kind: catalog
name_ua: "Мат"
zone: game-logic/win
games: 34
coin: tin
coin_seen: {}
---
# Мат

## Суть
Король під шахом, і жодного ходу, що рятує, нема — гра сама оголошує мат і переможця. Сам шах і пат (шаху нема, ходів нема) — «Шах / пат», заборона ходів, що підставляють короля, — «Заборона ходу під шах».

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Яку кінцеву конфігурацію перевіряють | End-screen (модал/панель результату): «White wins by checkmate • 1-0», зміна рейтингу (+8),… · End-screen: «Sente wins by checkmate / impasse / repetition», зміна рейтингу · Підваріанти: Dark chess (checkmate) — звичайні правила шаху, мета мат | `chess-abstract/chess` · `chess-abstract/shogi` · `hidden-deduction/dark-chess-kriegspiel` |

У каталозі слотів немає. Для обговорення можна взяти вісь «яку кінцеву конфігурацію перевіряють».

## Приклади
1. **Chess (Шахи) — цифрова гра** (`chess-abstract/chess`) — End-screen (модал/панель результату): «White wins by checkmate • 1-0», зміна рейтингу (+8), кнопки Rematch, New opponent, Analysis board. [Джерело](<https://en.wikipedia.org/wiki/Rules_of_chess>)
2. **Shogi (Сьоґі, японські шахи)** (`chess-abstract/shogi`) — End-screen: «Sente wins by checkmate / impasse / repetition», зміна рейтингу. [Джерело](<https://en.wikipedia.org/wiki/Shogi>)
3. **Kriegspiel + Dark Chess (Fog of War; «шахи наосліп із суддею» і «шахи в тумані»)** (`hidden-deduction/dark-chess-kriegspiel`) — Підваріанти: Dark chess (checkmate) — звичайні правила шаху, мета мат. [Джерело](<https://www.chess.com/terms/fog-of-war-chess>)
4. **Shotgun King: The Final Checkmate** (`chess-abstract/shotgun-king`) — Білі фігури ходять за шаховими патернами, мають HP і таймери ходу; мета поверху — вбити білого короля, не отримавши мат. [Джерело](<https://store.steampowered.com/app/1972440>)
5. **Шахи з серіями ходів (Marseillais, Progressive)** · **Для першого прототипу** (`chess-abstract/multi-move-chess`) — End-screen: мат / progressive checkmate / пат / нічия 10 серій. [Джерело](<https://en.wikipedia.org/wiki/Marseillais_chess>)

## Ціна
Каталог — 🌳. Окремої оцінки, однозначно прив’язаної до цієї механіки, у вибірці не знайдено.

## Сусіди
`no-move-into-check` — Гра не приймає хід, після якого свій король під боєм: ні крок короля на бите поле, ні хід звʼязаною фігурою, що відкриває короля.

## Непевне
—
