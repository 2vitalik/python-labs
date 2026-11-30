---
id: track-budget
written: template
kind: new
name_ua: "Ліміт елементів, які ставить гравець"
zone: game-logic/constraints
games: 5
coin: wood
coin_seen: {"wood": 1}
---
# Ліміт елементів, які ставить гравець

## Суть
Ліміт елементів, які ставить гравець. Запиши перевірку як функцію від стану поля. Підготуй дві схожі позиції, в одній з яких порушено рівно одну умову.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Що саме обмежено та як це рахується | Ліміт елементів, які ставить гравець · ліміт плиток · Окремий бюджет лінії в кожного з кількох акторів | `connect-rotate/railbound` · `build-sim/mini-motorways` · `connect-rotate/feed-all-monsters` |

Для чернетки можна взяти вісь «що саме обмежено та як це рахується».

## Приклади
1. **Railbound** (`connect-rotate/railbound`) — Ліміт елементів, які ставить гравець. [Джерело](<https://en.wikipedia.org/wiki/Railbound>)
2. **Mini Motorways** (`build-sim/mini-motorways`) — Місто росте випадково, ліміт дорожніх плиток і щотижневий вибір із двох апгрейдів змушують перебудовувати мережу; переповнена будівля запускає таймер — коли він заповнився, гра скінчена. [Джерело](<https://en.wikipedia.org/wiki/Mini_Motorways>)
3. **Feed All Monsters** (`connect-rotate/feed-all-monsters`) — Окремий бюджет лінії в кожного з кількох акторів. [Джерело](<https://store.steampowered.com/app/1597720/Feed_All_Monsters/>)
4. **Trainyard** (`connect-rotate/trainyard`) — З Railbound. [Джерело](<https://trainyard.ca/>)
5. **Tiny Connections** · **Для першого прототипу** (`connect-rotate/tiny-connections`) — Real-time: будинки зʼявляються з часом; кнопка-годинник ставить паузу (лише на «normal»), утримання — прискорює час (зі слів розробника в App Store). [Джерело](<https://store.steampowered.com/app/2736650/Tiny_Connections/>)

## Ціна
Запропонована ціна — ☘️. У файлах ігор — ☘️ 1. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`no-crossing-edges` — Зʼєднання не перетинаються.

## Непевне
—

## Чернетка картки
```yaml
- track-budget: "☘️ Ліміт елементів, які ставить гравець ✍️ — Ліміт елементів, які ставить гравець."
```
