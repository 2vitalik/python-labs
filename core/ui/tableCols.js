import { site } from './site.js'
import { lab } from './tableColsLab.js'
import { fields, siteCols } from './tableColsOwn.js'
import { polls } from './tableColsPoll.js'
import { col, profile, repo } from './tableColsProfile.js'
import { abs, index } from './tableViews.js'

// the columns of /table (T240, T315 §3, T470): where a row's facts come from and how they read; the page picks and orders them.
// The shape of a column — tableColsProfile.js; the catalog the server reads is built from these (core/ui/tools/catalog.mjs)
export function columns(data) {
  const labs = data.labs.map((l) => l.n)
  return finish([...profile(), ...(site.repos ? repo() : []), ...labs.flatMap(lab), ...polls(data.polls), ...siteCols(), ...fields(data.fields, labs)])
}

// the sections of the catalog in order: the site's list, else the platform's; one's own last, the unknown just before them
const CATS = () => ['Профіль', 'Лаба', site.students.page || 'Сайт', 'Захист', 'Telegram', 'Репозиторій', 'Перевірки', 'Опитування']
export function catRank(cat) {
  const list = (site.table?.cats || CATS()).filter((c) => c !== 'Свої')
  return cat === 'Свої' ? list.length + 1 : list.includes(cat) ? list.indexOf(cat) : list.length
}

// «🏁 Вклався» → the icon over the word in a header; no icon (a poll, «Студент») — the word alone
export function words(short) {
  const [head, ...rest] = String(short ?? '').split(' ')
  return rest.length && !/[\p{L}\p{N}]/u.test(head) ? { icon: head, word: rest.join(' ') } : { icon: '', word: String(short ?? '') }
}

// a composite cell's parts (§4): keys to columns, a lab's said of the column's own lab; a key with no column drops out
function parts(cell, n, byKey) {
  const one = (p) => (typeof p === 'function' ? p : byKey[abs(p, n)])
  return Object.fromEntries(Object.entries(cell).map(([k, p]) => [k, Array.isArray(p) ? p.map(one).filter(Boolean) : one(p)])
    .filter(([, p]) => (Array.isArray(p) ? p.length : p)))
}
const later = (a, b) => !!a && !!b && new Date(a) > new Date(b)
// an own checkmark that watches a date (§5): set, and the date is newer than the mark — and a column of its own, to filter by
function watch(c, w) {
  c.watch = w
  c.news = (r) => c.get(r) === true && later(w.get(r), c.stamp(r)?.at)
  return col(`${c.key}.new`, c.cat, 'bool', `${c.field.title}: є нове`, `🆕 Нове: ${c.field.title}`, c.news,
    `Після позначки зʼявилось нове: дата в колонці „${w.name}“ пізніша за галочку`, { fam: c.fam, src: 'auto' })
}

// what columns() adds once all are made (T470 §1): the header's icon and word, a composite cell's parts, an own column's
// stamp { at, by } (row.stamps by the cell's name, as row.fields), «є нове» of an own checkmark that watches a date
export function finish(cols) {
  const out = cols.map((c) => ({ src: 'auto', ...c, ...(c.own ? { stamp: (r) => r.stamps?.[c.key.slice(2)] || null } : {}) }))
  const byKey = index(out)
  return out.flatMap((c) => {
    if (c.cell) c.parts = parts(c.cell, c.lab, byKey)
    const w = c.own && c.type === 'bool' && !c.lab && byKey[c.field.watch]
    return w ? [c, watch(c, w)] : [c]
  }).map((c) => Object.assign(c, words(c.short)))
}

// the lab a view speaks of when it does not say: the one whose deadline is nearest to now
export function nearestLab(labs) {
  const at = (l) => Math.min(...l.deadlines.map((d) => Math.abs(new Date(d.at) - Date.now())), Infinity)
  return [...labs].sort((a, b) => at(a) - at(b))[0]?.n || 1
}
