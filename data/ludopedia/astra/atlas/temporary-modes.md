---
id: temporary-modes
written: template
kind: catalog
name_ua: "Тимчасові режими"
zone: entities/state
games: 134
coin: bronze
coin_seen: {"wood": 2, "tin": 2}
---
# Тимчасові режими

## Суть
Бонус чи подія вмикає стан на N тіків, що міняє правило взаємодії: Пакман їсть привидів, танк зі щитом не гине, заморожені вороги стоять; потім стан спадає сам (Pac-Man, Battle City). Більша швидкість чи шкода на час — ще не ця картка. Скільки триває — параметр «Тривалість»; стани зі стеками, що діють щотіку, — «Статуси зі стеками й тіком».

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Яке значення змінюється та що запускає перехід | вогонь, лід, щит, дим, кислота · Freeze-куля: глобальний тимчасовий стан усіх ворогів (temporary-modes) · Tribe/Noise/фінальна форма | `tactics/into-the-breach` · `maze-arcade/qbert` · `tower-lanes/mega-man-star-force` |

У каталозі слотів немає. Для обговорення можна взяти вісь «яке значення змінюється та що запускає перехід».

## Приклади
1. **Into the Breach** (`tactics/into-the-breach`) — Поле 8×8 квадратних клітин, ізометричний рендер; кожна клітина — тип місцевості (земля, гора, вода, ліс, пісок, лід, кислота, лава, прірва, будівля) + можливий юніт + можливий статус клітини (вогонь, дим, кислотна калюжа). [Джерело](<https://www.ludo.guide/guide/into-the-breach/game-mechanics>)
2. **Q*bert** (`maze-arcade/qbert`) — Freeze-куля: глобальний тимчасовий стан усіх ворогів (temporary-modes). [Джерело](<https://en.wikipedia.org/wiki/Q*bert>)
3. **Mega Man Star Force (Ryuusei no Rockman)** (`tower-lanes/mega-man-star-force`) — Шкала Noise з трьома порогами (форма / бонус / фінальна форма на 3 ходи з ресетом). [Джерело](<https://en.wikipedia.org/wiki/Mega_Man_Star_Force>)
4. **Bookworm Adventures** (`word-number/bookworm-adventures`) — Самоцвіти з ефектами в слові (лікування, підпал, ослаблення, множник). [Джерело](<https://en.wikipedia.org/wiki/Bookworm_Adventures>)
5. **Chew Man Fu (Be Ball)** · **Для першого прототипу** (`push-slide/chew-man-fu`) — Color Change — усі кулі на час однакового кольору й властивостей. [Джерело](<https://en.wikipedia.org/wiki/Chew_Man_Fu>)

## Ціна
Каталог — 🥉. У файлах ігор — ☘️ 2 · 🌳 2. У знайдених окремих оцінках цієї монетки немає.

## Сусіди
`status-effects` — Отрута, горіння, заморозка: стан зі стеками — повторне накладання додає стеки, а не лише оновлює таймер.

## Непевне
—
