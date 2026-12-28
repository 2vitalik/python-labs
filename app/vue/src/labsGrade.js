import { bandOf } from './defensePlan.js'

// the grade for the labs in words (T545): the chain of its count, what the student may still do and what
// has come since the count (`nowOf`). The number itself comes counted (app/api/labs_grade.py); one whose facts moved on since
// comes without the chain
const PASS = 60, TOP = 100
const WAY = { demo: 'без захисту', async: 'асинхронний захист', online: 'онлайн-захист' }
export const signed = (n) => (n < 0 ? `−${-n}` : n ? `+${n}` : '0')
// the colour of a grade, as the teacher's table paints it (core/ui/tablePaint.js); the styles — LabsGrade.vue
export const toneOf = (n) => `lg-${n >= 90 ? 'top' : n >= 75 ? 'good' : n >= PASS ? 'pass' : 'low'}`
export const formatOf = (g) => (g.word ? 'слово викладача' : g.nodemo ? 'без відеодемки' : g.defended && g.way !== 'online' ? 'після захисту' : WAY[g.way] || '')

// where the plain sum of the chain is not the number: a rule stepped in
export function ruleOf(g) {
  if (g.defended) return g.balance < 0 ? 'Оцінку після захисту мінус не зменшує' : g.base + g.balance > TOP ? 'Більше 100 не буває' : ''
  const sum = Math.min(g.cap + Math.max(0, g.balance), g.coins + g.balance)
  return g.count > sum ? 'Нижче 60 оцінка вже не опускається' : g.count < sum ? 'Більше 100 не буває' : ''
}

const missedOf = ({ missed: m }) => (m.length ? `пропущено: ${m.length > 1 ? 'лаби' : 'лаба'} ${m.join(',\u00a0')}` : 'вчасно 4 з 4')

// → [{ icon, name, say, value, tone }] in the order of the count: a minus is taken from the coins, then the ceiling cuts; a plus
// goes over the ceiling. `free` — a ceiling over the coins: it cuts nothing off
export function chainOf(g) {
  const free = g.cap >= g.coins + Math.min(0, g.balance)
  const due = { icon: '⏱', name: 'Дедлайни', say: missedOf(g), value: signed(g.balance), tone: g.balance > 0 ? 'plus' : g.balance < 0 ? 'minus' : 'zero' }
  const cap = { icon: '🎓', name: 'Стеля', say: `${WAY[g.way] || 'захист'}${free ? ' · не обмежує' : ''}`, value: g.cap, tone: free ? 'zero' : toneOf(g.cap) }
  const steps = g.defended ? [{ icon: '🎓', name: g.way === 'online' ? 'Після онлайн-захисту' : 'Після захисту', say: 'оцінка викладача', value: g.base, tone: toneOf(g.base) }, due]
    : [{ icon: '🪙', name: 'Монетки', say: 'заявлене у «Моїй грі»', value: g.coins, tone: toneOf(g.coins) }, ...(g.balance < 0 ? [due, cap] : [cap, due])]
  return [...steps,
    { icon: '', name: 'Разом', say: '', value: `= ${g.count}`, tone: toneOf(g.count) },
    g.nodemo && { icon: '🎬', name: 'Без відеодемки', say: 'вона обовʼязкова', value: g.grade, tone: toneOf(g.grade) },
    g.word && { icon: '✍️', name: 'Слово викладача', say: '', value: g.grade, tone: toneOf(g.grade) }].filter(Boolean)
}

// the formula of labs_grade.py `count`
export function count(coins, cap, balance) {
  const got = Math.min(TOP, cap + Math.max(0, balance), coins + balance)
  return Math.min(cap, coins) >= PASS ? Math.max(got, PASS) : got
}

// the block at this minute → { ways: what is left to hand in, stuck: a defense would not lift the number — the coins hold it,
// news: what came after the count, the coins (`coins` — of now) or a defense (g.held), and the grade it may give; null — nothing }
export function nowOf(g, coins) {
  if (g.base === undefined || g.defended || g.word) return { ways: [], stuck: false, news: null }
  const moved = coins !== null && coins !== g.coins, bare = g.way === 'demo', tape = g.held === 'record'
  const full = moved ? count(coins, g.cap, g.balance) : g.count
  const lifted = !bare ? full : moved ? count(coins, bandOf('async')[1], g.balance) : g.ways.find((w) => w.way === 'async')?.grade ?? full
  const nodemo = moved ? bare && !g.demo && full > PASS : g.nodemo
  const grade = tape ? lifted : g.held ? null : nodemo ? PASS : full  // a talk held: its grade is the teacher's to say
  return { stuck: bare && !g.held && lifted <= full,
    ways: g.held ? [] : [nodemo && { way: 'demo', grade: full }, lifted > full && { way: 'async', grade: lifted }].filter(Boolean),
    news: moved || g.held ? { coins: moved ? coins : null, was: g.coins, tape, held: !!g.held, nodemo, grade } : null }
}

const WITH = { demo: { icon: '🎬', say: 'З відеодемкою', upto: '' }, async: { icon: '🎥', say: 'З асинхронним захистом', upto: 'до' } }
export const waysOf = (ways) => ways.map((w) => ({ ...WITH[w.way], grade: w.grade, tone: toneOf(w.grade) }))
