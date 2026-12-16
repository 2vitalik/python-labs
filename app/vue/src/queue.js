import { onBeforeUnmount, onMounted, ref } from 'vue'

import { getQueue } from './api.js'

// the queue to a defense (T448). An hour is counted from the midnight its day began with, so an evening runs on past it:
// 25 — 01:00 of the next date. null in a turn: `start` — any time, `till` — as long as it takes, `best` / `good` — not said
export const FIRST = 8, LAST = 30
export const hh = (h) => `${String(Math.floor(h) % 24).padStart(2, '0')}:${h % 1 ? '30' : '00'}`
export const hoursFrom = (lo, hi, step = 1) => Array.from({ length: Math.floor((hi - lo) / step) + 1 }, (_, i) => lo + i * step)

const at = (date) => new Date(`${date}T12:00`)
const say = (date, how) => at(date).toLocaleDateString('uk-UA', how)
export const dayTitle = (date) => say(date, { weekday: 'long', day: 'numeric', month: 'long' })  // «четвер, 17 грудня»
export const dayShort = (date) => `${say(date, { weekday: 'short' })}, ${say(date, { day: 'numeric', month: 'short' })}`  // «чт, 17 груд.»
export const weekday = (date) => say(date, { weekday: 'long' })
export const dateOf = (date) => say(date, { day: 'numeric', month: 'long' })
export const shift = (date, days) => {
  const d = at(date)
  d.setDate(d.getDate() + days)
  return `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, '0')}-${String(d.getDate()).padStart(2, '0')}`
}
export const near = (date, today) => (date === today ? 'сьогодні' : date === shift(today, 1) ? 'завтра' : '')

// what a day is to a student; the teacher picks one of the four
export const STATES = [
  { key: 'open', text: 'звичайний', hint: 'студенти обирають його вільно' },
  { key: 'hard', text: 'у крайньому разі', hint: 'сірий; хто обере — побачить опис дня як попередження' },
  { key: 'shut', text: 'набір закрито', hint: 'видно, але обрати не можна; хто записався — лишається' },
  { key: 'hidden', text: 'прихований', hint: 'студенти його не бачать' },
]
export const HARD = 'Цього дня захист майже неможливий. Обирай, лише якщо інші дні зовсім ніяк.'  // when the teacher wrote nothing

export const hoursOf = (day) => (day.start !== null && day.end !== null ? `${hh(day.start)} – ${hh(day.end)}`
  : day.start !== null ? `з ${hh(day.start)}` : day.end !== null ? `до ${hh(day.end)}` : '')

// a turn's time in words, a piece each: «з 18:00», «добре б до 21:00», «найпізніше до 23:00»
export function timeWords(t) {
  if ([t.start, t.best, t.good, t.till].every((v) => v === null)) return ['будь-коли й скільки треба']
  return [t.start === null ? 'будь-коли' : `з ${hh(t.start)}`, t.best !== null && t.best !== t.start && `краще з ${hh(t.best)}`,
          t.good !== null && t.good !== t.till && `добре б до ${hh(t.good)}`, t.till === null ? 'скільки треба' : `найпізніше до ${hh(t.till)}`].filter(Boolean)
}

// the hours a day's strips are drawn on, one scale for all its rows: what the teacher and the students named
export function axisOf(day, turns) {
  const named = [day, ...turns].flatMap((x) => [x.start, x.end, x.best, x.good, x.till, x.at]).filter((v) => typeof v === 'number')
  const lo = Math.floor(named.length ? Math.min(...named) : 16)
  const hi = Math.max(Math.ceil(named.length ? Math.max(...named) : 24), lo + 6)
  return { lo, hi }
}

// the queue on the page: every change answers with the whole of it; a page left open through the evening follows along
const EVERY = 45000
export function useQueue() {
  const q = ref(null)
  const error = ref('')
  const busy = ref(false)
  const hold = ref(false)  // a row is in the hand: the list must not change under it
  let n = 0  // changes so far: a look asked before a change must not bring the old queue back after it
  async function load() {
    const was = n, got = await getQueue()
    if (was === n) q.value = got
  }
  async function run(call) {
    n += 1
    busy.value = true
    try {
      q.value = await call
      error.value = ''
      return true
    } catch (e) {
      error.value = e.message
      return false
    } finally {
      busy.value = false
    }
  }
  const follow = () => !document.hidden && !busy.value && !hold.value && load().catch(() => {})
  const timer = setInterval(follow, EVERY)
  onMounted(() => {
    load().catch((e) => (error.value = e.message))
    document.addEventListener('visibilitychange', follow)
  })
  onBeforeUnmount(() => {
    clearInterval(timer)
    document.removeEventListener('visibilitychange', follow)
  })
  return { q, error, busy, hold, run }
}
