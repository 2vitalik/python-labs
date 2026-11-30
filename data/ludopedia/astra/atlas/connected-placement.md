---
id: connected-placement
written: template
kind: new
name_ua: "Нова частина торкається своєї"
zone: entities/legality
games: 27
coin: wood
coin_seen: {"wood": 2}
---
# Нова частина торкається своєї

## Суть
Перед додаванням нової частини перевір її сусідів. Правило гри визначає, до якої вже викладеної частини вона має прилягати.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| До чого має прилягати нова фігура | Ребро торкається своєї дороги, поселення або міста · Ділянки як union-find поверх тайлів із внутрішніми зʼєднаннями (дороги, міста, поля · Нова частина торкається ребром свого домену/підземелля | `board-digital/catan` · `board-digital/carcassonne` · `tactics/dungeon-dice-monsters` |

Для чернетки можна взяти вісь «до чого має прилягати нова фігура».

## Приклади
1. **Catan** (`board-digital/catan`) — Ребро торкається своєї дороги, поселення або міста. [Джерело](<https://en.wikipedia.org/wiki/Catan>)
2. **Carcassonne (Каркасон)** (`board-digital/carcassonne`) — Ділянки як union-find поверх тайлів із внутрішніми зʼєднаннями (дороги, міста, поля — три окремі графи; поле — вершини «пів-країв») (поле — найскладніша частина). [Джерело](<https://en.wikipedia.org/wiki/Carcassonne_(board_game)>)
3. **Yu-Gi-Oh! Dungeon Dice Monsters** (`tactics/dungeon-dice-monsters`) — Нова частина торкається ребром свого домену/підземелля; connected перевіряє звʼязність множини, а не дотик нової частини. [Джерело](<https://en.wikipedia.org/wiki/Dungeon_Dice_Monsters>)
4. **Sumoku** (`word-number/sumoku`) — Гравці викладають числові плитки зі своєї руки в спільну кросвордоподібну структуру в центрі столу. [Джерело](<https://www.ultraboardgames.com/sumoku/game-rules.php>)
5. **Through the Desert (Крізь пустелю)** · **Для першого прототипу** (`board-digital/through-the-desert`) — Placement-screen (кандидат): фаза розстановки вершників. [Джерело](<https://www.ultraboardgames.com/through-the-desert/game-rules.php>)

## Ціна
Запропонована ціна — ☘️. У файлах ігор — ☘️ 2. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`connectivity-check` — Гра перевіряє, що всі острови, труби чи фігури складають одну звʼязну мережу (обхід BFS чи заливка), і без цього не зараховує розвʼязок (Hashi, Net, Nurikabe).

## Непевне
—

## Чернетка картки
```yaml
- connected-placement: "☘️ Нова частина торкається своєї ✍️ — Перед додаванням нової частини перевір її сусідів."
```
