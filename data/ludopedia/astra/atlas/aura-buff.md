---
id: aura-buff
written: template
kind: new
name_ua: "Аура-підсилення сусідів"
zone: entities/state
games: 8
coin: tin
coin_seen: {"tin": 1, "bronze": 1}
---
# Аура-підсилення сусідів

## Суть
Аура-підсилення сусідів. Один описаний варіант — «Сутність посилює інших у зоні (мізок ×2 ATK)». Запиши початкове значення властивості й подію, після якої воно змінюється. Для перевірки порівняй стан сутності до і після цієї події.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| На які сутності діє модифікатор | Сутність посилює інших у зоні (мізок ×2 ATK) · Аура-підсилення сусідів · Маріо — обовʼязковий у загоні; Hero Sight — реакційний постріл; M-Power — аура +шкоди | `roguelike/drod-rpg` · `tower-lanes/desktop-tower-defense` · `tactics/mario-rabbids-kingdom-battle` |

Для чернетки можна взяти вісь «на які сутності діє модифікатор».

## Приклади
1. **DROD RPG: Tendry's Tale (+ DROD RPG 2)** (`roguelike/drod-rpg`) — Сутність посилює інших у зоні (мізок ×2 ATK). [Джерело](<https://store.steampowered.com/app/351330/>)
2. **Desktop Tower Defense** (`tower-lanes/desktop-tower-defense`) — Аура-підсилення сусідів. [Джерело](<https://en.wikipedia.org/wiki/Desktop_Tower_Defense>)
3. **Mario + Rabbids Kingdom Battle** (`tactics/mario-rabbids-kingdom-battle`) — Маріо — обовʼязковий у загоні; Hero Sight — реакційний постріл; M-Power — аура +шкоди. [Джерело](<https://www.mariowiki.com/Mario_%2B_Rabbids_Kingdom_Battle>)
4. **Infinitode 2** (`tower-lanes/infinitode-2`) — Effect buff: підсилення сусідньої вежі. [Джерело](<https://store.steampowered.com/app/937310>)
5. **Random Dice (+ Rush Royale)** · **Для першого прототипу** (`tower-lanes/random-dice`) — Аура: speed атаки сусіда +x%. [Джерело](<https://en.wikipedia.org/wiki/Rush_Royale>)

## Ціна
Запропонована ціна — 🌳. У файлах ігор — 🌳 1 · 🥉 1. Серед оцінок є така сама монетка. Для порівняння варто однаково зафіксувати параметр «на які сутності діє модифікатор».

## Сусіди
`heat-diffusion` — Теплообмін між сусідами.

## Непевне
—

## Чернетка картки
```yaml
- aura-buff: "🌳 Аура-підсилення сусідів ✍️ — Аура-підсилення сусідів."
```
