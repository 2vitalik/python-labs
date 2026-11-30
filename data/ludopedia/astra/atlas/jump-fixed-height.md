---
id: jump-fixed-height
written: template
kind: new
name_ua: "Стрибок на N клітин"
zone: entities/move
games: 6
coin: tin
coin_seen: {"tin": 2}
---
# Стрибок на N клітин

## Суть
Стрибок на N клітин. Один описаний варіант — «Стрибок на N клітин угору/дугою». Побудуй маленьке поле з краєм і перешкодою. Один виклик правила має повертати наступну позицію сутності для кожного з цих випадків.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Що задає довжину переміщення | Стрибок на N клітин угору/дугою · 1 клітина · Стрибок на N клітин | `grid-platformer/kings-valley` · `dig-gravity/subterrarium` · `grid-platformer/kings-valley-2` |

Для чернетки можна взяти вісь «що задає довжину переміщення».

## Приклади
1. **King's Valley** (`grid-platformer/kings-valley`) — Стрибок на N клітин (прямо / дугою). [Джерело](<https://ja.wikipedia.org/wiki/王家の谷_(ゲーム)>)
2. **Subterrarium** (`dig-gravity/subterrarium`) — 1 клітина. [Джерело](<https://slimefriend.itch.io/subterrarium>)
3. **King's Valley II: The Seal of El Giza** (`grid-platformer/kings-valley-2`) — Стрибок на N клітин. [Джерело](<https://ja.wikipedia.org/wiki/王家の谷_エルギーザの封印>)
4. **Magicube** (`grid-platformer/magicube`) — Час реальний: чарівник ходить по 1 px за кадр, стрибок підіймає приблизно на 1¼ клітини; блоки й куб завжди стоять у клітинах сітки, рух і падіння — анімовані (з коду демо). [Джерело](<https://store.steampowered.com/app/2216120/Magicube/>)
5. **Ahoist Cratey** · **Для першого прототипу** (`grid-platformer/ahoist-cratey`) — Падіння — по 1 клітині за тік до опори; опора — стіна, ящик, інший пірат, клітка ліфта. [Джерело](<https://thinkycollective.itch.io/ahoist-cratey>)

## Ціна
Запропонована ціна — 🌳. У файлах ігор — 🌳 2. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`visited-trail` — Клітини, які гравець пройшов, лишаються позначеними слідом — видно, де він уже був (Mined-Out).

## Непевне
—

## Чернетка картки
```yaml
- jump-fixed-height: "🌳 Стрибок на N клітин ✍️ — Стрибок на N клітин."
```
