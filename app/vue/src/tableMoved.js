import { vocab } from './catalog.js'
import { bandOf } from './defensePlan.js'
import { count, signed } from './labsGrade.js'
import { est, planOf } from './tableEst.js'

// /table, «🔄 Змінилось» (T548): the grade for the labs a student was shown at the last recount (`fin-see-n`; the facts it
// stood on — `dl-bare`, `dl-cap`, `fin-how`, `see-flag`) against what a recount would show this minute, by the rules of
// app/api/labs_grade.py `card`: the coins claimed now; the ceiling of a defense held, of a demo alone while one is only
// meant; the pass alone with no demo video; the teacher's grade after a defense. Empty — nothing moved since. A recount
// (.dev/.drafts/T545/recount.sh --go) brings the fields up to date, and the cell goes empty again
const TOP = 100, PASS = 60
const KIND = { grade: { emoji: '🔴', text: 'оцінка вже інша', color: 'red' },
               hand: { emoji: '✍️', text: 'вручну, щось змінилось', color: 'orange' },
               same: { emoji: '🟡', text: 'оцінка та сама', color: 'yellow' } }
const f = (s, key) => s.fields[key] ?? null
const told = (s) => s.grade?.value ?? s.grade?.told ?? null  // the teacher's grade after a defense, sent or not
const say = (n) => n ?? '—'
const demo = (s) => Object.entries(s.game.videos || {}).some(([slot, v]) => slot.startsWith('demo') && v.n)

// a recount now: { grade — the student's number, calc — the count under the ceiling meant, coins, cap }; after a defense —
// { grade, told }; null — no coins to count
function fresh(s) {
  const bonus = 4 - 2 * f(s, 'dl-n-soft'), t = told(s), e = est(s)  // a deadline met is +1, missed −1
  if (t !== null) return { grade: Math.min(TOP, t + Math.max(0, bonus)), told: t }
  if (!('bare' in e)) return null
  const cap = bandOf(planOf(s))[1], bare = bandOf('demo')[1], open = s.way?.fact ? cap : bare
  const seen = count(e.bare, open, bonus)
  return { grade: open === bare && !demo(s) && seen > PASS ? PASS : seen, calc: count(e.bare, cap, bonus), coins: e.bare, cap }
}

// { delta, was, now, kind, why, hand } of a row; null — nothing moved, or there is nothing to compare with yet
export function moved(s) {
  est(s)  // /table opened straight has no scale yet: this asks for it
  if (!vocab.value.grade || f(s, 'dl-n-soft') === null) return null
  const calc = f(s, 'fin-calc'), word = f(s, 'fin-lab'), got = fresh(s)
  const hand = word !== null && word !== calc ? word : null  // the teacher's own number: a recount leaves it
  const was = hand ?? f(s, 'fin-see-n') ?? word ?? calc, now = hand ?? got?.grade ?? null
  const parts = calc !== null && got?.cap ? [['🪙 монетки', f(s, 'dl-bare'), got.coins], ['🎓 стеля', f(s, 'dl-cap'), got.cap]] : []
  const why = parts.filter(([, a, b]) => a !== b).map(([name, a, b]) => `${name} ${say(a)} → ${b}`)
  if (f(s, 'fin-how') === 'plan' && word === null && s.way?.fact) why.push('🎥 захист уже є — був лише намір')
  if ((f(s, 'see-flag') || []).includes('demo') && demo(s)) why.push('🎬 відеодемка зʼявилась')
  if (was === now && !why.length) return null
  if (got?.told != null && was !== now) why.push(`🎖 після захисту ${got.told}`)
  else if (calc === null && got) why.push('рахунку ще не було, а монетки вже є')
  if (calc !== null && !got) why.push('монеток уже нема')
  if (hand !== null && got?.calc != null && got.calc !== calc) why.push(`🧮 рахунок під ним ${say(calc)} → ${got.calc}`)
  return { delta: (now ?? 0) - (was ?? 0), was, now, why, hand, kind: hand !== null ? 'hand' : was === now ? 'same' : 'grade' }
}

const text = (m) => (m.was === null ? 'нова' : m.now === null ? 'нема' : signed(m.delta))
const under = (m) => (m.kind === 'grade' ? `${say(m.was)} → ${say(m.now)}` : [m.hand !== null && `✍️ ${m.hand}`, ...m.why].filter(Boolean).join(' · '))
const hint = (m) => [m.hand === null && `студент бачить ${say(m.was)}, перерахунок дасть ${say(m.now)}`, ...m.why,
  m.hand !== null && `✍️ у «Лабах вручну» стоїть ${m.hand}: перерахунок твоє число лишає, а тимчасові мінімальні 60 знімає, щойно причини нема`,
  'перерахунок оцінок оновить числа, і клітинка спорожніє'].filter(Boolean).join('\n')

const C = (key, type, name, short, get, about, more) => ({ key, type, name, title: name, short, get, about, fam: 'fin', ...more })
export const MOVED_COLS = [
  C('moved', 'number', 'Оцінка змінилась після рахунку', '🔄 Змінилось', (s) => moved(s)?.delta,
    'Оцінка за лаби вже не та, що показав останній перерахунок: після нього студент заявив чи зняв монетки, надіслав відеодемку чи захист, '
    + 'змінився шлях захисту або оцінка після нього. Велике — на скільки зміниться число, яке бачить студент: 0 — факти інші, а оцінка та сама; '
    + '«нова» — оцінки ще не було; під ним — було → стане, ✍️ — у «Лабах вручну» стоїть твоє число. Порожньо — нічого не змінилось. '
    + 'Числа оновлює перерахунок оцінок, після нього клітинка порожніє',
    { sum: false, paint: 'move', show: (v, s) => text(moved(s)), sub: (s) => (moved(s) ? under(moved(s)) : ''), hint: (s) => moved(s) && hint(moved(s)),
      link: (s) => moved(s) && `/students/${s.nick}` }),
  C('moved.kind', 'enum', 'Що змінилось після рахунку', '🔄 Що саме', (s) => moved(s)?.kind,
    'Чим нинішній стан відрізняється від останнього перерахунку: оцінка вже інша; число стоїть вручну, а під ним щось змінилось — '
    + 'монетки, відео чи рахунок; монетки чи стеля інші, а оцінка та сама',
    { options: KIND }),
]
