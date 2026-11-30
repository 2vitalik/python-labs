---
id: lit-from-source
written: template
kind: new
name_ua: "Підсвітка живлених від джерела"
zone: interface/hud
games: 5
coin: tin
coin_seen: {"tin": 3}
---
# Підсвітка живлених від джерела

## Суть
Підсвітка живлених від джерела. Один описаний варіант — «Caves: освітлені плитки». Виведи значення з поточного стану гри. Після ходу оновлюй його з того самого джерела, з якого правила читають позицію.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Які дії або факти лишаються видимими | Caves: освітлені плитки · Підсвітка підключених до джерела · Підсвітка живлених від джерела | `push-slide/slider` · `connect-rotate/infinity-loop` · `connect-rotate/electric-box` |

Для чернетки можна взяти вісь «які дії або факти лишаються видимими».

## Приклади
1. **Slider** (`push-slide/slider`) — Джерело світла (Caves) — освітлює шматки; ціль — усі плитки освітлені. [Джерело](<https://randomerz.itch.io/slider>)
2. **Infinity Loop + Net (Tatham)** (`connect-rotate/infinity-loop`) — Центральна плитка-джерело — у Net від неї «світяться» підключені плитки. [Джерело](<https://www.chiark.greenend.org.uk/~sgtatham/puzzles/js/net.html>)
3. **Zenji** (`connect-rotate/zenji`) — Підсвітка підключених до джерела. [Джерело](<https://en.wikipedia.org/wiki/Zenji_(video_game)>)
4. **Electric Box (+ Lazors)** (`connect-rotate/electric-box`) — Підсвітка живлених від джерела. [Джерело](<https://www.kongregate.com/en/games/TwinkleStarGames/electric-box>)
5. **Plumber / Pipes / Water Connect (мобільний жанр)** · **Для першого прототипу** (`connect-rotate/plumber-pipe-rotation`) — Перевірка після кожного тапу: BFS від джерела по сусідах, у яких порти збігаються з обох боків; приймач у компоненті → перемога. [Джерело](<https://phaser.io/news/2018/01/plumber>)

## Ціна
Запропонована ціна — 🌳. У файлах ігор — 🌳 3. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`legal-move-highlight` — Обрав фігуру — підсвічуються всі клітини, куди вона може піти за правилами (шахи, шашки.

## Непевне
—

## Чернетка картки
```yaml
- lit-from-source: "🌳 Підсвітка живлених від джерела ✍️ — Підсвітка живлених від джерела."
```
