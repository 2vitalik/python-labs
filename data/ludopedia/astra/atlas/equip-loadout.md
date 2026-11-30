---
id: equip-loadout
written: template
kind: new
name_ua: "Екіпіровка обмеженої кількості пасивних бонусів перед рівнем"
zone: game-logic/economy
games: 11
coin: tin
coin_seen: {"tin": 1}
---
# Екіпіровка обмеженої кількості пасивних бонусів перед рівнем

## Суть
Екіпіровка обмеженої кількості пасивних бонусів перед рівнем. Виконай одну операцію на відомому балансі. Перевір її ціну, новий залишок і випадок, коли ресурсів бракує.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Що змінюється після підбирання предмета | Екіпіровка обмеженої кількості пасивних бонусів перед рівнем · Shop-window — купівля спорядження за гроші з кампанії · Збережені набори спорядження з миттєвою зміною | `word-number/bookworm-adventures` · `falling-match/battle-chef-brigade` · `roguelike/zhp-unlosing-ranger` |

Для чернетки можна взяти вісь «що змінюється після підбирання предмета».

## Приклади
1. **Bookworm Adventures** (`word-number/bookworm-adventures`) — Екіпіровка обмеженої кількості пасивних бонусів перед рівнем. [Джерело](<https://en.wikipedia.org/wiki/Bookworm_Adventures>)
2. **Battle Chef Brigade** (`falling-match/battle-chef-brigade`) — Shop-window — купівля спорядження за гроші з кампанії. [Джерело](<https://en.wikipedia.org/wiki/Battle_Chef_Brigade>)
3. **Z.H.P. Unlosing Ranger VS Darkdeath Evilman** (`roguelike/zhp-unlosing-ranger`) — Збережені набори спорядження з миттєвою зміною. [Джерело](<https://en.wikipedia.org/wiki/Z.H.P._Unlosing_Ranger_VS_Darkdeath_Evilman>)
4. **Metal Gear Acid** (`tactics/metal-gear-acid`) — Карта з трьома режимами (ефект / екіпірування / рух на 3). [Джерело](<https://en.wikipedia.org/wiki/Metal_Gear_Acid>)
5. **Death Howl** · **Для першого прототипу** (`tactics/death-howl`) — Тотем — пасивний бонус на першому ході бою або за подію (вбивство). [Джерело](<https://www.screenhype.co.uk/how-to-play-death-howl-a-beginners-guide/>)

## Ціна
Запропонована ціна — 🌳. У файлах ігор — 🌳 1. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`loadout-select` — Лоадаут перед рівнем.

## Непевне
—

## Чернетка картки
```yaml
- equip-loadout: "🌳 Екіпіровка обмеженої кількості пасивних бонусів перед рівнем ✍️ — Екіпіровка обмеженої кількості пасивних бонусів перед рівнем."
```
