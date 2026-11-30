---
id: move-counter
written: template
kind: catalog
name_ua: "Лічильник ходів"
zone: interface/hud
games: 42
coin: wood
coin_seen: {}
---
# Лічильник ходів

## Суть
Ходи (за потреби окремо поштовхи) на ігровому екрані; рахуються лише ходи, що відбулись. Ліміт, після якого рівень провалено, — «Ліміт ходів на рівень», зірки за ходи — «Зірки за рівень».

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Яку величину показують і коли вона змінюється | ), лічильники значків-котів і жетонів-лапок, кнопка Restart · спліти чекпойнтів проти особистого рекорду ( · лічильник серії | `push-slide/lost-in-cheese` · `thinky/gridracer` · `chess-abstract/multi-move-chess` |

У каталозі слотів немає. Для обговорення можна взяти вісь «яку величину показують і коли вона змінюється».

## Приклади
1. **Lost in Cheese** (`push-slide/lost-in-cheese`) — Game-screen — рівень; HUD: смуга перекатів з трьома порогами-значками (par-moves + move-counter), лічильники значків-котів і жетонів-лапок, кнопка Restart. [Джерело](<https://store.steampowered.com/app/2341100/Lost_in_Cheese/>)
2. **GridRacer** (`thinky/gridracer`) — Game-screen: трек, болід, move-counter, спліти чекпойнтів проти особистого рекорду (split-times). [Джерело](<https://jackkutilek.itch.io/gridracer>)
3. **Шахи з серіями ходів (Marseillais, Progressive)** (`chess-abstract/multi-move-chess`) — Лічильник серії — скільки одиничних ходів лишилось у поточній серії. [Джерело](<https://en.wikipedia.org/wiki/Marseillais_chess>)
4. **Lights Out** (`connect-rotate/lights-out`) — Game-screen (цифрова версія): поле, move-counter, кнопка нової гри, restart-button. [Джерело](<https://en.wikipedia.org/wiki/Lights_Out_(game)>)
5. **Makruk (Макрук, тайські шахи)** · **Для першого прототипу** (`chess-abstract/makruk`) — Лічильник рахунку — вмикає слабша сторона; досягнуто ліміту — нічия. [Джерело](<https://en.wikipedia.org/wiki/Makruk>)

## Ціна
Каталог — ☘️. Окремої оцінки, однозначно прив’язаної до цієї механіки, у вибірці не знайдено.

## Сусіди
`move-limit` — На рівень дано N ходів.

## Непевне
—
