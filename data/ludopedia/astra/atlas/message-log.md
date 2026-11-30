---
id: message-log
written: template
kind: catalog
name_ua: "Журнал подій"
zone: interface/hud
games: 47
coin: tin
coin_seen: {}
---
# Журнал подій

## Суть
Список під чи біля поля, куди гра пише, що сталось: «Ви зʼїли яблуко», «Щур кусає» (роглайки); видно щонайменше три останні записи, новий додається, найстаріший зсувається. Один рядок, що лише міняється, — ще не журнал; текст над клітиною — «Спливний текст над клітиною»; самі повідомлення пишуть правила ефектом «повідомлення».

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Які дії або факти лишаються видимими | пострілів і пробиттів · лог фан-клієнта · угорі | `tactics/steel-panthers` · `tower-lanes/solforge` · `roguelike/hack` |

У каталозі слотів немає. Для обговорення можна взяти вісь «які дії або факти лишаються видимими».

## Приклади
1. **Steel Panthers** (`tactics/steel-panthers`) — Game-screen: гекс-мапа, вікно юніта (екіпаж, броня, постріли, придушення, досвід, мораль), message-log пострілів і пробиттів. [Джерело](<https://en.wikipedia.org/wiki/Steel_Panthers>)
2. **SolForge** (`tower-lanes/solforge`) — Tutorial-window, end-screen; фан-клієнт: налаштування бота (Metamind, Savant, Wurm) і пріоритетів AI. [Джерело](<https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/232450/manuals/SolForgeRulesV10.pdf>)
3. **Hack** (`roguelike/hack`) — Game-screen: ASCII-поле, message-log угорі, status-line унизу: «Level 1 Hp 15(15) Ac 9 Str 16 Exp 1». [Джерело](<https://en.wikipedia.org/wiki/Hack_(video_game)>)
4. **Quarries of Scred 2** (`dig-gravity/quarries-of-scred-2`) — End-screen (GAME OVER): тип матчу (TEAM LDS), час матчу, склад команд, message-log останніх смертей, команда-переможець; коментатор Crabbens: «Now we wait for the judges to calculate the scores». [Джерело](<https://darkestkale.itch.io/quarries-of-scred-2>)
5. **Reconnaissance Blind Chess (RBC)** · **Для першого прототипу** (`hidden-deduction/reconnaissance-blind-chess`) — Арбітр — приймає запит ходу, модифікує або відхиляє, розсилає приватні повідомлення. [Джерело](<https://rbc.jhuapl.edu/gameRules>)

## Ціна
Каталог — 🌳. Окремої оцінки, однозначно прив’язаної до цієї механіки, у вибірці не знайдено.

## Сусіди
`popup-text` — Над клітиною події на мить спливає текст — «+100», «Combo ×3», шкода — і зникає.

## Непевне
—
