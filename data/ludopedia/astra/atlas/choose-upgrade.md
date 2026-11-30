---
id: choose-upgrade
written: template
kind: new
name_ua: "Вибір 1 з N активів за період"
zone: game-logic/economy
games: 9
coin: wood
coin_seen: {"wood": 2}
---
# Вибір 1 з N активів за період

## Суть
Вибір 1 з N активів за період. Один описаний варіант — «Періодичний вибір 1 з 2 апгрейдів». Виконай одну операцію на відомому балансі. Перевір її ціну, новий залишок і випадок, коли ресурсів бракує.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Які поліпшення доступні в момент вибору | Вибір 1 з N активів за період · Періодичний вибір 1 з 2 апгрейдів · Upgrade-window: апгрейд карти — змінити форму, вписати руну, додати ключове слово | `connect-rotate/mini-metro` · `build-sim/mini-motorways` · `board-digital/moonsigil-atlas` |

Для чернетки можна взяти вісь «які поліпшення доступні в момент вибору».

## Приклади
1. **Mini Metro** (`connect-rotate/mini-metro`) — Choose-upgrade (custom-window): щонеділі — локомотив + вибір одного з двох активів. [Джерело](<https://en.wikipedia.org/wiki/Mini_Metro_(video_game)>)
2. **Mini Motorways** (`build-sim/mini-motorways`) — Щотижневий вибір 1 з 2 апгрейдів з гарантованим спецінструментом. [Джерело](<https://en.wikipedia.org/wiki/Mini_Motorways>)
3. **Moonsigil Atlas** (`board-digital/moonsigil-atlas`) — Upgrade-window: апгрейд карти — змінити форму, вписати руну, додати ключове слово. [Джерело](<https://store.steampowered.com/app/3284290/Moonsigil_Atlas/>)
4. **The Bazaar** (`tower-lanes/the-bazaar`) — Upgrade-window — вибір бонусу за рівень; end-screen — підсумок забігу (кількість перемог, нагорода). [Джерело](<https://loadlastsave.substack.com/p/the-bazaar-review>)
5. **Against the Storm** · **Для першого прототипу** (`build-sim/against-the-storm`) — Upgrade-window: вибір cornerstone / нагороди ордера (choose). [Джерело](<https://store.steampowered.com/app/1336490>)

## Ціна
Запропонована ціна — ☘️. У файлах ігор — ☘️ 2. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`shop-buyback` — Куплене можна продати назад за частину ціни (скажімо, половину): предмет зникає, його дія знімається, валюта повертається.

## Непевне
—

## Чернетка картки
```yaml
- choose-upgrade: "☘️ Вибір 1 з N активів за період ✍️ — Вибір 1 з N активів за період."
```
