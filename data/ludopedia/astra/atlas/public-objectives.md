---
id: public-objectives
written: template
kind: new
name_ua: "Відкриті цілі для всіх гравців"
zone: game-logic/score
games: 11
coin: bronze
coin_seen: {"bronze": 1}
---
# Відкриті цілі для всіх гравців

## Суть
Зроби умови отримання винагороди видимими всім учасникам. Після зміни поля перевір, хто з учасників виконав умову і чи можна зарахувати її повторно.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Хто може виконати спільну ціль | 10 публічних цілей як плагіни-оцінювачі вікна (ряди/стовпці/набори/діагональні ланцюжки) · Прихована інформація: рука й колода кожного таємні, скид відкритий · Match-setup: 2–4 гравці, 1 або 2 спільні цілі (перша гра), AI | `board-digital/sagrada` · `tactics/combat-commander-europe` · `board-digital/my-shelfie` |

Для чернетки можна взяти вісь «хто може виконати спільну ціль».

## Приклади
1. **Sagrada (Саграда)** (`board-digital/sagrada`) — 10 публічних цілей як плагіни-оцінювачі вікна (ряди/стовпці/набори/діагональні ланцюжки) — за набір, Color Diagonals окремо (компоненти за діагональною суміжністю). [Джерело](<https://www.ultraboardgames.com/sagrada/game-rules.php>)
2. **Combat Commander: Europe** (`tactics/combat-commander-europe`) — Прихована інформація: рука й колода кожного таємні, скид відкритий; частина цілей — секретні фішки. [Джерело](<https://www.gmtgames.com/p-1028-combat-commander-europemed-20th-anniversary-edition.aspx>)
3. **My Shelfie** (`board-digital/my-shelfie`) — Match-setup: 2–4 гравці, 1 або 2 спільні цілі (перша гра), AI. [Джерело](<https://en.boardgamearena.com/gamepanel?game=myshelfie>)
4. **Next Station: London** (`board-digital/next-station-london`) — Lobby-window / match-setup: 1–4 гравці, модулі (спільні цілі, сили олівців), Solo Daily Challenge. [Джерело](<https://rulespal.com/next-station-london/rulebook>)
5. **Welcome To… (Ласкаво просимо до…)** · **Для першого прототипу** (`board-digital/welcome-to`) — Ціль-карта поза полем (план міста, спільні цілі Next Station). [Джерело](<https://www.ultraboardgames.com/welcome-to/game-rules.php>)

## Ціна
Запропонована ціна — 🥉. У файлах ігор — 🥉 1. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`secret-objective` — Зберігай ціль разом з її власником.

## Непевне
—

## Чернетка картки
```yaml
- public-objectives: "🥉 Відкриті цілі для всіх гравців ✍️ — Зроби умови отримання винагороди видимими всім учасникам."
```
