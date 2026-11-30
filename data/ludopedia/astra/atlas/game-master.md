---
id: game-master
written: template
kind: new
name_ua: "Сторона-майстер з прихованою мапою"
zone: game-logic/opponent
games: 5
coin: silver
coin_seen: {"silver": 1}
---
# Сторона-майстер з прихованою мапою

## Суть
Сторона-майстер з прихованою мапою. Визнач, які дії може подати кожен учасник і в якій черзі їх застосовують до спільної позиції.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Що показано | підсвітка · текст | `tactics/inkshade` · `hidden-deduction/labyrinth-paper-and-pencil` |
| Умова або наслідок правила | Сторона-майстер з прихованою мапою · Програма-ведучий: таємна карта, обробка ходу й текстовий звіт замість картинки · Застосунок замість гравця-ведучого | `tactics/heroquest-space-hulk` · `hidden-deduction/labyrinth-paper-and-pencil` · `tactics/descent-journeys-in-the-dark` |

Для чернетки можна взяти вісь «що показано».

## Приклади
1. **HeroQuest + Space Hulk (настільні данжен-кроулери на сітці)** (`tactics/heroquest-space-hulk`) — Сторона-майстер з прихованою мапою. [Джерело](<https://en.wikipedia.org/wiki/HeroQuest>)
2. **Лабіринт (паперова гра з ведучим; цифрова Labirinth)** (`hidden-deduction/labyrinth-paper-and-pencil`) — Програма-ведучий: таємна карта, обробка ходу й текстовий звіт замість картинки (гарна задача на розділення стану й подання). [Джерело](<https://en.wikipedia.org/wiki/Labyrinth_(paper-and-pencil_game)>)
3. **Descent: Journeys in the Dark** (`tactics/descent-journeys-in-the-dark`) — Застосунок замість гравця-ведучого. [Джерело](<https://en.wikipedia.org/wiki/Descent:_Journeys_in_the_Dark>)
4. **Inkshade** (`tactics/inkshade`) — Game-screen — стіл з гексовим полем; HUD: стат-панель фігури (HP, рух, шкода, дальність, опори), підсвітка руху й дальності, кнопка кінця ходу, репліки гейммайстра. [Джерело](<https://store.steampowered.com/app/3141310/Inkshade/>)
5. **Space Crusade** · **Для першого прототипу** (`tactics/space-crusade`) — На відміну від HeroQuest (кооператив проти майстра) і Space Hulk (дуель Термінатори × Генокради, див. heroquest-space-hulk), десантники тут суперники між собою: перемагає той, хто набрав найбільше очок за вбивства й місію, а втрати свого загону — мінус очки. [Джерело](<https://en.wikipedia.org/wiki/Space_Crusade>)

## Ціна
Запропонована ціна — 🥈. У файлах ігор — 🥈 1. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`asymmetric-sides` — Сторони з різними силами й цілями.

## Непевне
—

## Чернетка картки
```yaml
- game-master: "🥈 Сторона-майстер з прихованою мапою ✍️ — Сторона-майстер з прихованою мапою."
```
