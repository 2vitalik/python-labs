---
id: picture-reveal
written: template
kind: new
name_ua: "Розвʼязок дає картинку"
zone: interface/render
games: 9
coin: wood
coin_seen: {"wood": 4}
---
# Розвʼязок дає картинку

## Суть
Розвʼязок дає картинку. Один описаний варіант — «Малюнок-нагорода після розвʼязання». Для першої реалізації відтвори дію з останнього прикладу й перевір результат на одному ході.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Що приховано і яка дія це відкриває | Малюнок-нагорода після розвʼязання · Захоплене відкриває картинку · спільна з Pictobits, Gals Panic | `pencil-logic/nonogram` · `maze-arcade/gals-panic` · `falling-match/megapanel` |

Для чернетки можна взяти вісь «що приховано і яка дія це відкриває».

## Приклади
1. **Nonogram (Японський кросворд, Picross, Griddlers, Hanjie)** (`pencil-logic/nonogram`) — Помилка коштує час, а не життя; +feature:try-it-out — тимчасовий шар припущень (Picross DS); +feature:picture-reveal — малюнок-нагорода. [Джерело](<https://en.wikipedia.org/wiki/Nonogram>)
2. **Gals Panic** (`maze-arcade/gals-panic`) — Прямокутне поле-картинка: тло + силует (маска клітин, що рахуються до цілі); незахоплене приховане, захоплене — відкрите. [Джерело](<https://en.wikipedia.org/wiki/Gals_Panic>)
3. **Megapanel (メガパネル)** (`falling-match/megapanel`) — Спільна з Pictobits, Gals Panic. [Джерело](<https://ja.wikipedia.org/wiki/メガパネル>)
4. **Amazing Penguin (Osawagase! Penguin Boy)** (`maze-arcade/amazing-penguin`) — Панель — переворот, коли на межах не лишилось печаток; деякі після перевороту відкривають шматок картинки. [Джерело](<https://ja.wikipedia.org/wiki/%E3%81%8A%E3%81%95%E3%82%8F%E3%81%8C%E3%81%9B!_%E3%83%9A%E3%83%B3%E3%82%AE%E3%83%B3BOY>)
5. **Tilepaint (タイルペイント, Tairupeinto)** · **Для першого прототипу** (`pencil-logic/tilepaint`) — Nikoli додає: готовий розвʼязок малює силует предмета. [Джерело](<https://www.nikoli.co.jp/en/puzzles/tilepaint/>)

## Ціна
Запропонована ціна — ☘️. У файлах ігор — ☘️ 4. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`reveal-solution` — Показати розвʼязок ціною балу.

## Непевне
—

## Чернетка картки
```yaml
- picture-reveal: "☘️ Розвʼязок дає картинку ✍️ — Розвʼязок дає картинку."
```
