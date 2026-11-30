---
id: deck-builder
written: template
kind: new
name_ua: "Збирання ігрової колоди"
zone: interface/menus
games: 31
coin: bronze
coin_seen: {"bronze": 2}
---
# Збирання ігрової колоди

## Суть
Гравець змінює склад колоди, з якої надалі приходитимуть карти. Відокрем постійний склад від тимчасового розподілу між рукою, колодою та скиданням.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Як гравець змінює склад колоди | Збірка колоди з колекції · Редактор колоди з колекції з лімітами копій · Deck-builder — екран колоди (≥ 15 карт); тут же вхід другого гравця (START) | `tactics/faeria` · `board-digital/culdcept` · `dig-gravity/teztlotzl` |

Для чернетки можна взяти вісь «як гравець змінює склад колоди».

## Приклади
1. **Faeria** (`tactics/faeria`) — Збірка колоди з колекції. [Джерело](<https://en.wikipedia.org/wiki/Faeria>)
2. **Culdcept** (`board-digital/culdcept`) — Редактор колоди з колекції з лімітами копій. [Джерело](<https://ja.wikipedia.org/wiki/カルドセプト>)
3. **Teztlotzl** (`dig-gravity/teztlotzl`) — Deck-builder — екран колоди (≥ 15 карт); тут же вхід другого гравця (START). [Джерело](<https://petri-dish-games.itch.io/teztlotzl>)
4. **Artifact** (`tower-lanes/artifact`) — Deck-builder (custom-window): 5 героїв, основна колода (≥ 40 карт, ≤ 3 копії), колода предметів; codex-window колекції. [Джерело](<https://en.wikipedia.org/wiki/Artifact_(video_game)>)
5. **The Elder Scrolls: Legends** · **Для першого прототипу** (`tower-lanes/elder-scrolls-legends`) — Три), двоатрибутні карти — лише в колоді свого класу. [Джерело](<https://en.wikipedia.org/wiki/The_Elder_Scrolls:_Legends>)

## Ціна
Запропонована ціна — 🥉. У файлах ігор — 🥉 2. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`deck-draw` — Коли правило вимагає добору, перенеси карту з колоди до руки гравця.

## Непевне
—

## Чернетка картки
```yaml
- deck-builder: "🥉 Збирання ігрової колоди ✍️ — Гравець змінює склад колоди, з якої надалі приходитимуть карти."
```
