---
id: metric-histograms
written: template
kind: new
name_ua: "Гістограма метрик спільноти"
zone: interface/results
games: 20
coin: bronze
coin_seen: {"tin": 1, "bronze": 3}
---
# Гістограма метрик спільноти

## Суть
Збери виміри кількох розв’язків, розклади значення по інтервалах і покажи кількість у кожному. Окремою позначкою можна виділити результат гравця.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Що відкладають на осі гістограми | Метрики розвʼязку й розподіл спільноти · End-screen / metric-histograms: метрики розвʼязку · Гістограма багатства, крива Лоренца і Джині (сортування, накопичені суми) | `program-robots/word-factori` · `connect-rotate/octopticom` · `build-sim/sugarscape` |

Для чернетки можна взяти вісь «що відкладають на осі гістограми».

## Приклади
1. **Word Factori** (`program-robots/word-factori`) — Метрики розвʼязку й розподіл спільноти. [Джерело](<https://store.steampowered.com/app/2072840/Word_Factori/>)
2. **OCTOPTICOM** (`connect-rotate/octopticom`) — End-screen / metric-histograms: метрики розвʼязку; у 3D — гістограми до 5 метрик і лідерборди друзів. [Джерело](<https://store.steampowered.com/app/943190/OCTOPTICOM/>)
3. **Sugarscape (Цукрова земля)** (`build-sim/sugarscape`) — Гістограма багатства, крива Лоренца і Джині (сортування, накопичені суми). [Джерело](<https://ccl.northwestern.edu/netlogo/models/Sugarscape3WealthDistribution>)
4. **Opus Magnum** (`program-robots/opus-magnum`) — End-screen + metric-histograms: три гістограми з позицією гравця серед друзів/усіх; кнопки «записати GIF», «далі». [Джерело](<https://en.wikipedia.org/wiki/Opus_Magnum_(video_game)>)
5. **EXAPUNKS** · **Для першого прототипу** (`program-robots/exapunks`) — End-screen з metric-histograms (cycles/size/activity) і друзями. [Джерело](<https://en.wikipedia.org/wiki/Exapunks>)

## Ціна
Запропонована ціна — 🥉. У файлах ігор — 🌳 1 · 🥉 3. Серед оцінок є така сама монетка. Для порівняння варто однаково зафіксувати параметр «що відкладають на осі гістограми».

## Сусіди
`solution-metrics` — Після виконання розв’язку збережи його виміри окремо, наприклад кількість кроків та довжину програми.

## Непевне
—

## Чернетка картки
```yaml
- metric-histograms: "🥉 Гістограма метрик спільноти ✍️ — Збери виміри кількох розв’язків, розклади значення по інтервалах і покажи кількість у кожному."
```
