---
id: destructible-blocks
written: template
kind: catalog
name_ua: "Руйновані блоки"
zone: entities/interact
games: 153
coin: wood
coin_seen: {"wood": 3}
---
# Руйновані блоки

## Суть
Блок зникає від вибуху чи пострілу, а на його місці лишається те, що задано слотом: нічого, предмет, вихід (схований під блоком) чи підлога (цегла в Bomberman і Battle City).

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Що лишає · слот `drops` | none／item／exit | `maze-arcade/bomberman` |
| Об’єкт і його поведінка | укриття руйнується · Руйновані блоки · внутрішні стіни, земля під вибухом | `tactics/xcom` · `maze-arcade/bomberman` · `dig-gravity/dot-valley` |

У картці вже є `drops` (Що лишає). Серед тегів є кандидати у слоти: «Блок з міцністю» (6). [Повний перелік і частоти](../01-tail.md).

## Приклади
1. **XCOM: Enemy Unknown / XCOM 2** (`tactics/xcom`) — Укриття низьке — руйнується шкодою середовищу. [Джерело](<https://en.wikipedia.org/wiki/XCOM:_Enemy_Unknown>)
2. **Bomberman** (`maze-arcade/bomberman`) — Бомбермен ходить лабіринтом із нерухомих колон і руйнованих блоків і ставить бомби, що за кілька секунд вибухають хрестом. [Джерело](<https://en.wikipedia.org/wiki/Super_Bomberman>)
3. **Dot Valley** (`dig-gravity/dot-valley`) — Внутрішні стіни, земля під вибухом. [Джерело](<http://www.onlinespiele.de/ANLEIT3.HTM>)
4. **Babble Royale** (`word-number/babble-royale`) — Бомба: BFS на 3 кроки від усіх плиток активного слова, руйнує лише сірі. [Джерело](<https://store.steampowered.com/app/1759440/Babble_Royale/>)
5. **Stoneshard** · **Для першого прототипу** (`roguelike/stoneshard`) — Ящик, двері, бочка — ламаються; злам завжди шумить. [Джерело](<https://stoneshard.com/wiki/Injuries_%26_Pain>)

## Ціна
Каталог — ☘️. У файлах ігор — ☘️ 3. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`place-block` — Поставити блок у клітину.

## Непевне
—
