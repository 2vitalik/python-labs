---
id: reset-zone
written: template
kind: new
name_ua: "Скидання зони, а не рівня"
zone: levels/progression
games: 5
coin: silver
coin_seen: {"silver": 1}
---
# Скидання зони, а не рівня

## Суть
Скидання зони, а не рівня. Один описаний варіант — «є з A Monster's Expedition». Збережи умову переходу та дані, що переходять у наступний етап. Перевір стан на останньому ході одного етапу й першому ході наступного.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Що зберігається після зміни рівня або сезону | Скидання зони, а не рівня · R скидає лише регіон гравця, обʼєкти повертаються в рідний регіон · Скидання кімнати — вийти й повернутися (стан кімнати відновлюється) | `thinky/a-monsters-expedition` · `push-slide/conveyor-confusion` · `dig-gravity/mole-mania` |

Для чернетки можна взяти вісь «що зберігається після зміни рівня або сезону».

## Приклади
1. **A Monster's Expedition** (`thinky/a-monsters-expedition`) — Undo ∞ і reset-zone (скидання частини світу, а не всього) — ключова фіча дизайну, хвалена рецензентами. [Джерело](<https://en.wikipedia.org/wiki/A_Monster%27s_Expedition>)
2. **Conveyor Con-fusion** (`push-slide/conveyor-confusion`) — R скидає лише регіон гравця, обʼєкти повертаються в рідний регіон. [Джерело](<https://thinkycollective.itch.io/conveyor-confusion>)
3. **Mole Mania** (`dig-gravity/mole-mania`) — Скидання кімнати — вийти й повернутися (стан кімнати відновлюється). [Джерело](<https://en.wikipedia.org/wiki/Mole_Mania>)
4. **Isles of Sea and Sky** (`thinky/isles-of-sea-and-sky`) — Є з A Monster's Expedition. [Джерело](<https://store.steampowered.com/app/1233070/Isles_of_Sea_and_Sky/>)
5. **RPG dungeon puzzle rooms (Pokémon, Zelda, Golden Sun, Lufia II)** · **Для першого прототипу** (`push-slide/rpg-dungeon-puzzle-rooms`) — Room-reset — скидання кімнати при виході замість undo; деякі пазли «запамʼятовують» розвʼязання (відкриті двері лишаються). [Джерело](<https://en.wikipedia.org/wiki/Lufia_II:_Rise_of_the_Sinistrals>)

## Ціна
Запропонована ціна — 🥈. У файлах ігор — 🥈 1. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`secret-area` — Прихована ділянка рівня.

## Непевне
—

## Чернетка картки
```yaml
- reset-zone: "🥈 Скидання зони, а не рівня ✍️ — Скидання зони, а не рівня."
```
