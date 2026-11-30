---
id: connected-group-pop
written: template
kind: new
name_ua: "Зникнення зв’язної групи однакових плиток"
zone: entities/interact
games: 21
coin: tin
coin_seen: {"tin": 2}
---
# Зникнення зв’язної групи однакових плиток

## Суть
Від обраної клітини знайди зв’язну групу потрібного типу. Прибери її, якщо розмір досяг порога, а вже потім застосуй правила осідання поля.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Яка група зникає | Цикл «падіння → групи → лопання → осідання» до стабілізації з лічильником кроків · Слоти {min: 4, adjacency: 4} · Кубик — у звʼязній групі ≥ min однакових → лопається за тап; падає | `falling-match/puyo-puyo` · `dig-gravity/mr-driller` · `falling-match/toon-blast` |

Для чернетки можна взяти вісь «яка група зникає».

## Приклади
1. **Puyo Puyo (Пуйо Пуйо)** (`falling-match/puyo-puyo`) — Цикл «падіння → групи → лопання → осідання» до стабілізації з лічильником кроків (стан-машина фаз + анімація по кроках). [Джерело](<https://en.wikipedia.org/wiki/Puyo_Puyo>)
2. **Mr. Driller** (`dig-gravity/mr-driller`) — Слоти {min: 4, adjacency: 4}. [Джерело](<https://en.wikipedia.org/wiki/Mr._Driller>)
3. **Toon Blast** (`falling-match/toon-blast`) — Кубик — у звʼязній групі ≥ min однакових → лопається за тап; падає. [Джерело](<https://www.pocketgamer.com/toon-blast/toon-blast-cheats-tips-and-tricks/>)
4. **Stickets** (`falling-match/stickets`) — Коли три або більше блоків одного кольору стикаються, групу можна тапнути — вона зникає й звільняє місце. [Джерело](<https://www.148apps.com/reviews/stickets-review/>)
5. **Triple Town** · **Для першого прототипу** (`falling-match/triple-town`) — ⏳ підтверджую (Puyo), тут слоти {min: 3, adjacency: 4, result: next_tier}. [Джерело](<https://en.wikipedia.org/wiki/Triple_Town>)

## Ціна
Запропонована ціна — 🌳. У файлах ігор — 🌳 2. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`line-match-clear` — Після кожного ходу гра шукає ряди з N однакових — по горизонталі, вертикалі, за потреби й діагоналі — і прибирає їх (Lines — 5 кульок, Dr.

## Непевне
—

## Чернетка картки
```yaml
- connected-group-pop: "🌳 Зникнення зв’язної групи однакових плиток ✍️ — Від обраної клітини знайди зв’язну групу потрібного типу."
```
