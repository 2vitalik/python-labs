import { bandOf } from './defensePlan.js'

// the grade for the labs in words (T545): the chain of its count, what the student may still do and — `liveOf` — what the
// coins of this minute would give. The number itself comes counted (app/api/labs_grade.py); one whose facts moved on since
// comes without the chain
const PASS = 60, TOP = 100
const WAY = { demo: 'без захисту', async: 'асинхронний захист', online: 'онлайн-захист' }
export const signed = (n) => (n < 0 ? `−${-n}` : n ? `+${n}` : '0')
// the colour of a grade, as the teacher's table paints it (core/ui/tablePaint.js); the styles — LabsGrade.vue
export const toneOf = (n) => `lg-${n >= 90 ? 'top' : n >= 75 ? 'good' : n >= PASS ? 'pass' : 'low'}`
export const formatOf = (g) => (g.word ? 'слово викладача' : g.nodemo ? 'без відеодемки' : g.defended && g.way !== 'online' ? 'після захисту' : WAY[g.way] || '')

// why the grade did not move by the whole balance
export function heldOf(g) {
  if (g.base === undefined || g.count - g.base === g.balance) return ''
  if (g.balance > 0) return 'Більше 100 не буває'
  if (g.defended) return 'Оцінку після захисту мінус не зменшує'
  return g.count === PASS ? 'Нижче 60 оцінка вже не опускається' : 'Мінус покрив запас монеток понад стелю'
}

const missedOf = ({ missed: m }) => (m.length ? `пропущено: ${m.length > 1 ? 'лаби' : 'лаба'} ${m.join(', ')}` : 'вчасно 4 з 4')

// → [{ icon, name, say, value, tone }]; `free` — a ceiling over the coins: it cuts nothing off
export function chainOf(g) {
  if (g.base === undefined) return []
  const free = g.cap >= g.coins
  const from = g.defended ? [{ icon: '🎓', name: g.way === 'online' ? 'Після онлайн-захисту' : 'Після захисту', say: 'оцінка викладача', value: g.base, tone: toneOf(g.base) }]
    : [{ icon: '🪙', name: 'Монетки', say: 'заявлене у «Моїй грі»', value: g.coins, tone: toneOf(g.coins) },
      { icon: '🎓', name: 'Стеля', say: `${WAY[g.way] || 'захист'}${free ? ' · не обмежує' : ''}`, value: g.cap, tone: free ? 'zero' : toneOf(g.cap) }]
  return [...from,
    { icon: '⏱', name: 'Дедлайни', say: missedOf(g), value: signed(g.balance), tone: g.balance > 0 ? 'plus' : g.balance < 0 ? 'minus' : 'zero' },
    { icon: '', name: 'Разом', say: '', value: `= ${g.count}`, tone: toneOf(g.count) },
    g.nodemo && { icon: '🎬', name: 'Без відеодемки', say: 'вона обовʼязкова', value: g.grade, tone: toneOf(g.grade) },
    g.word && { icon: '✍️', name: 'Слово викладача', say: '', value: g.grade, tone: toneOf(g.grade) }].filter(Boolean)
}

// the formula of labs_grade.py `count`
export function count(coins, cap, balance) {
  const got = Math.min(TOP, cap + Math.max(0, balance), coins + balance)
  return Math.min(cap, coins) >= PASS ? Math.max(got, PASS) : got
}

// the coins have changed since the count → the number and the ways by the coins of now; null — nothing to add
export function liveOf(g, coins) {
  if (g.base === undefined || g.defended || g.word || coins === null || coins === g.coins) return null
  const full = count(coins, g.cap, g.balance), lifted = count(coins, bandOf('async')[1], g.balance), bare = g.way === 'demo'
  const nodemo = bare && !g.demo && full > PASS
  return { coins, grade: nodemo ? PASS : full, nodemo,
    ways: [nodemo && { way: 'demo', grade: full }, bare && lifted > full && { way: 'async', grade: lifted }].filter(Boolean) }
}

const WITH = { demo: { icon: '🎬', say: 'З відеодемкою', upto: '' }, async: { icon: '🎥', say: 'З асинхронним захистом', upto: 'до' } }
export const waysOf = (ways) => ways.map((w) => ({ ...WITH[w.way], grade: w.grade, tone: toneOf(w.grade) }))
// no defense, and one would not lift the number: the coins hold it, not the ceiling
export const stuckOf = (g, ways) => g.base !== undefined && !g.defended && !g.word && g.way === 'demo' && !ways.some((w) => w.way === 'async')
