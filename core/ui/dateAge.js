import { plural } from './plural.js'

// how old a date reads (T533): a date column says which way it counts. `age: 'fresh'` — the newer the better, counted from
// today (a visit, a commit, a message); `age: (row) => iso` — the earlier the better, counted from that date of the row (a
// deadline). Five steps: 0 — fine … 4 — bad; `word` goes to the hover
const DAY = 864e5
const FRESH = [7, 14, 30, 60]  // days ago: a week · two · a month · two months · older
const LATE = [0, 3, 7, 14]  // days past the deadline: in time · three days · a week · two · more
const step = (n, marks) => { const i = marks.findIndex((m) => n <= m); return i < 0 ? marks.length : i }
const days = (n) => `${n} ${plural(n, 'день', 'дні', 'днів')}`

export function age(col, row, v, now = Date.now()) {
  if (!col.age || !v) return null
  if (col.age === 'fresh') {
    const n = Math.floor((now - new Date(v)) / DAY)
    return n < 0 ? null : { step: step(n, FRESH), word: n ? `${days(n)} тому` : 'менше доби тому' }
  }
  const due = col.age(row)
  if (!due) return null
  const n = (new Date(v) - new Date(due)) / DAY  // a fraction too: an hour late is late
  const early = Math.floor(-n)
  if (n <= 0) return { step: 0, word: early ? `за ${days(early)} до строку` : 'в останню добу до строку' }
  const late = Math.ceil(n)  // a started day counts, as in the site's «days late»
  return { step: step(late, LATE), word: n < 1 ? 'менше доби після строку' : `на ${days(late)} пізніше строку` }
}
