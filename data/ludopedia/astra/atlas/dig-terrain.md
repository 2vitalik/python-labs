---
id: dig-terrain
written: template
kind: catalog
name_ua: "Копання: земля → порожня клітина"
zone: entities/interact
games: 76
coin: wood
coin_seen: {"wood": 1}
---
# Копання: земля → порожня клітина

## Суть
Аватар заходить на клітину землі — земля зникає, лишається порожній тунель, яким можуть ходити й падати інші (Boulder Dash, Dig Dug). Сама земля не падає й не штовхається.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Який стан має клітина після взаємодії | басер/копач · Копання землі · укус: дерево → порожньо (але тут решта падає) | `dig-gravity/lemmings` · `dig-gravity/boulder-dash` · `thinky/woodworm` |

У каталозі слотів немає. Для обговорення можна взяти вісь «який стан має клітина після взаємодії».

## Приклади
1. **Lemmings** (`dig-gravity/lemmings`) — Будівник: сходинки з цеглин зі стопом за трьома умовами — ; басер/шахтар/копач — одна механіка «вигризти форму в напрямку» з трьома векторами — за сімʼю. [Джерело](<https://en.wikipedia.org/wiki/Lemmings_(video_game)>)
2. **Boulder Dash** (`dig-gravity/boulder-dash`) — Копання землі. [Джерело](<https://en.wikipedia.org/wiki/Boulder_Dash_(video_game)>)
3. **Woodworm** (`thinky/woodworm`) — Укус: дерево → порожньо (але тут решта падає). [Джерело](<https://spratt.itch.io/woodworm-classic>)
4. **SteamWorld Build** (`build-sim/steamworld-build`) — Скеля шахти — позначена клітина → шахтар прокопує прохід. [Джерело](<https://en.wikipedia.org/wiki/SteamWorld_Build>)
5. **Space Panic** · **Для першого прототипу** (`grid-platformer/space-panic`) — Клітина платформи: ціла / яма (вирита) / яма з прибульцем. [Джерело](<https://en.wikipedia.org/wiki/Space_Panic>)

## Ціна
Каталог — ☘️. У файлах ігор — ☘️ 1. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`dig-hole` — Ввід риє яму в цеглі збоку-знизу від аватара: клітина на час стає порожньою, і ворог у неї провалюється (Lode Runner).

## Непевне
—
