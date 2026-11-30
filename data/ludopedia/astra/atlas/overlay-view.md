---
id: overlay-view
written: template
kind: new
name_ua: "Оверлей-карта стану клітин (T, O₂)"
zone: interface/render
games: 6
coin: tin
coin_seen: {"tin": 1}
---
# Оверлей-карта стану клітин (T, O₂)

## Суть
Оверлей-карта стану клітин (T, O₂). Для першої реалізації відтвори дію з останнього прикладу й перевір результат на одному ході.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Яка частина поля видима і в якому масштабі | шар дротів · Tab ховає свій шар · Оверлей-карта стану клітин (T, O₂) | `build-sim/shapez` · `connect-rotate/shareflakes` · `build-sim/oxygen-not-included-cells` |

Для чернетки можна взяти вісь «яка частина поля видима і в якому масштабі».

## Приклади
1. **shapez** (`build-sim/shapez`) — Два шари: звичайний (будівлі, конвеєри, предмети) і шар дротів (сигнали); перемикаються, видно один поверх іншого. [Джерело](<https://store.steampowered.com/app/1318690>)
2. **Shareflakes** (`connect-rotate/shareflakes`) — Tab ховає свій шар. [Джерело](<https://irregularhex.itch.io/shareflakes>)
3. **Oxygen Not Included — клітинна фізика (гази, рідини, тепло)** (`build-sim/oxygen-not-included-cells`) — Оверлей-карта стану клітин (T, O₂). [Джерело](<https://store.steampowered.com/app/457140/Oxygen_Not_Included/>)
4. **SimEarth (сітковий шар і Daisyworld)** (`build-sim/simearth`) — Карта планети — прямокутна сітка клітин у пласкій проєкції (у Map Window ще й сферична). [Джерело](<https://archive.org/details/Mac_SimEarth_manual>)
5. **Timberborn** · **Для першого прототипу** (`build-sim/timberborn`) — Оверлей глибини/течії води. [Джерело](<https://en.wikipedia.org/wiki/Timberborn>)

## Ціна
Запропонована ціна — 🌳. У файлах ігор — 🌳 1. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`rotate-view-to-solve` — Обертання камери відкриває приховані проходи.

## Непевне
—

## Чернетка картки
```yaml
- overlay-view: "🌳 Оверлей-карта стану клітин (T, O₂) ✍️ — Оверлей-карта стану клітин (T, O₂)."
```
