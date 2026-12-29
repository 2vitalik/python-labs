import { vocab } from './catalog.js'
import { bandOf } from './defensePlan.js'
import { count, signed } from './labsGrade.js'
import { est, planOf } from './tableEst.js'

// /table, «🔄 Змінилось» (T548): the grade for the labs as the count of T541 left it — `fin-calc`, with the coins `dl-bare`
// and the ceiling `dl-cap` it stood on — against what the same formula gives this minute: the coins claimed now, the ceiling
// of the way of defense, the teacher's grade after one. Empty — nothing moved since the count. A recount
// (.dev/.drafts/T545/recount.sh --go) brings the fields up to date, and the cell goes empty again
const TOP = 100
const KIND = { grade: { emoji: '🔴', text: 'оцінка вже інша', color: 'red' },
               hand: { emoji: '✍️', text: 'вручну, рахунок інший', color: 'orange' },
               same: { emoji: '🟡', text: 'оцінка та сама', color: 'yellow' } }
const f = (s, key) => s.fields[key] ?? null
const told = (s) => s.grade?.value ?? s.grade?.told ?? null  // the teacher's grade after a defense, sent or not
const say = (n) => n ?? '—'

// what the count would give now: { grade, coins, cap }, after a defense — { grade, told }; null — no coins to count
function fresh(s) {
  const bonus = 4 - 2 * f(s, 'dl-n-soft'), t = told(s), e = est(s), cap = bandOf(planOf(s))[1]  // a deadline met is +1, missed −1
  if (t !== null) return { grade: Math.min(TOP, t + Math.max(0, bonus)), told: t }
  return 'bare' in e ? { grade: count(e.bare, cap, bonus), coins: e.bare, cap } : null
}

// { delta, was, now, kind, why, hand } of a row; null — the count stands, or there is nothing to compare with yet
export function moved(s) {
  est(s)  // /table opened straight has no scale yet: this asks for it
  if (!vocab.value.grade || f(s, 'dl-n-soft') === null) return null
  const was = f(s, 'fin-calc'), got = fresh(s), now = got?.grade ?? null, word = f(s, 'fin-lab')
  const parts = got?.cap ? [['🪙 монетки', f(s, 'dl-bare'), got.coins], ['🎓 стеля', f(s, 'dl-cap'), got.cap]] : []
  const why = was === null ? [] : parts.filter(([, a, b]) => a !== b).map(([name, a, b]) => `${name} ${say(a)} → ${b}`)
  if (was === now && !why.length) return null
  if (got?.told != null && was !== now) why.push(`🎖 після захисту ${got.told}`)
  else if (was === null) why.push('рахунку ще не було, а монетки вже є')
  if (now === null) why.push('монеток уже нема')
  const hand = word !== null && word !== was ? word : null
  return { delta: (now ?? 0) - (was ?? 0), was, now, why, hand, kind: was === now ? 'same' : hand === null ? 'grade' : 'hand' }
}

const text = (m) => (m.was === null ? 'нова' : m.now === null ? 'нема' : signed(m.delta))
const under = (m) => [m.kind === 'same' ? m.why.join(' · ') : `${say(m.was)} → ${say(m.now)}`, m.hand !== null && `✍️ ${m.hand}`].filter(Boolean).join(' · ')
const hint = (m) => [`за рахунком ${say(m.was)}, зараз формула дає ${say(m.now)}`, ...m.why,
  m.hand !== null && `✍️ у «Лабах вручну» стоїть ${m.hand} — твоє число лишається, доки сам не зміниш`,
  'перерахунок оцінок оновить число, і клітинка спорожніє'].filter(Boolean).join('\n')

const C = (key, type, name, short, get, about, more) => ({ key, type, name, title: name, short, get, about, fam: 'fin', ...more })
export const MOVED_COLS = [
  C('moved', 'number', 'Оцінка змінилась після рахунку', '🔄 Змінилось', (s) => moved(s)?.delta,
    'Оцінка за лаби вже не та, що порахована: після рахунку студент заявив чи зняв монетки, змінився шлях захисту або оцінка після нього. '
    + 'Велике — на скільки зміниться число: 0 — монетки чи стеля інші, а оцінка та сама; «нова» — рахунку ще не було; під ним — було → стане, '
    + '✍️ — у «Лабах вручну» стоїть твоє число. Порожньо — нічого не змінилось. Число оновлює перерахунок оцінок, після нього клітинка порожніє',
    { sum: false, paint: 'move', show: (v, s) => text(moved(s)), sub: (s) => (moved(s) ? under(moved(s)) : ''), hint: (s) => moved(s) && hint(moved(s)),
      link: (s) => moved(s) && `/students/${s.nick}` }),
  C('moved.kind', 'enum', 'Що змінилось після рахунку', '🔄 Що саме', (s) => moved(s)?.kind,
    'Чим нинішній стан відрізняється від порахованого: оцінка вже інша; число стоїть вручну, а рахунок під ним змінився; монетки чи стеля інші, а оцінка та сама',
    { options: KIND }),
]
