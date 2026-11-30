---
id: highlights
written: template
kind: catalog
name_ua: "Підсвітки на полі"
zone: interface/hud
games: 15
coin: tin
coin_seen: {}
---
# Підсвітки на полі

## Суть
Сімʼя підсвіток на полі: виділена клітина, легальні ходи, конфлікти, останній хід, досяжні клітини, зона ураження, намір ворога, шлях. Кожна підсвітка — окрема заявка зі своїм кольором чи знаком: дві, що на полі виглядають однаково, рахуються за одну. Правило, яке підсвітка показує, платить своя картка.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Геометрія | ряд або стовпець · радіус | `board-digital/teenyshire` · `push-slide/conveyor-confusion` |
| Що бачить або робить гравець | стрілки можливих зсувів навколо фокусника · бомби в радіусі · клітини й сусідів, що їй дали очки, і число на кожній клітині | `thinky/magiciban` · `push-slide/conveyor-confusion` · `board-digital/teenyshire` |

У каталозі слотів немає. Для обговорення можна взяти вісь «геометрія».

## Приклади
1. **Magiciban** (`thinky/magiciban`) — Game-screen: поле без HUD; highlights — стрілки можливих зсувів навколо фокусника. [Джерело](<https://auroriax.itch.io/magiciban>)
2. **Conveyor Con-fusion** (`push-slide/conveyor-confusion`) — Бомби: підрив у радіусі 3 від гравця, хрест, ланцюг через тік. [Джерело](<https://thinkycollective.itch.io/conveyor-confusion>)
3. **TeenyShire** (`board-digital/teenyshire`) — На полі: обведені клітини дозволеного рядка/стовпця (legal-move-highlight), popup-text +N/−N на клітинах після ходу; у фінальному підрахунку — highlights клітини й сусідів, що їй дали очки, і число на кожній клітині. [Джерело](<https://dr-d-king.itch.io/teenyshire>)
4. **Bombe** (`hidden-deduction/bombe`) — Підсвітка секторів і виведених клітин. [Джерело](<https://store.steampowered.com/app/2262930/>)
5. **Tiny Islands** · **Для першого прототипу** (`board-digital/tiny-islands`) — Пульсація придатних клітин і клітин типу при підрахунку. [Джерело](<https://dr-d-king.itch.io/tiny-islands>)

## Ціна
Каталог — 🌳. Окремої оцінки, однозначно прив’язаної до цієї механіки, у вибірці не знайдено.

## Сусіди
`legal-move-highlight` — Обрав фігуру — підсвічуються всі клітини, куди вона може піти за правилами (шахи, шашки.

## Непевне
—
