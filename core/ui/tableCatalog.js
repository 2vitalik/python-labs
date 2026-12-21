import { words } from './pick.js'
import { plural } from './plural.js'
import { norm } from './search.js'
import { catRank } from './tableCols.js'
import { abs } from './tableViews.js'

// the catalog of /table columns as the panel «Колонки» and the one-column pick show it (T470 §7), without Vue — a smoke in
// Node checks it: what a search looks through and why a row was found, the sections in order, a family on a line, the
// minor columns at a section's tail; and what the form of one's own column asks of the others
export const SRC = { auto: 'авто', hand: 'вручну', ai: 'ШІ' }

const answers = (c) => Object.values(c.options || {}).map((o) => (typeof o === 'string' ? o : o?.text || ''))

// every word of the query somewhere in the column, else null. The row shows its name and about, the words marked there;
// a word found elsewhere is said in `why`: { said: 'відповідь', text: 'вчасно' } · { said: 'ключ', text: 'lab.late', code: true }
export function match(c, qs) {
  let why = null
  for (const w of qs) {
    const has = (s) => norm(s ?? '').includes(w)
    if ([c.name, c.about, c.icon].some(has)) continue
    const answer = answers(c).find(has)
    const key = [c.id, c.key].find(has)
    const at = has(c.word) ? { said: 'заголовок', text: c.short }
      : has(c.title) ? { said: 'повна назва', text: c.title }
      : answer ? { said: 'відповідь', text: answer }
      : key ? { said: 'ключ', text: key, code: true } : null
    if (!at) return null
    why ||= at
  }
  return { why }
}
export const hit = (c, q) => !!match(c, words(q))

// the sections in the catalog's order (catRank), the columns of each as they come
export function bySection(cols) {
  const out = new Map()
  for (const c of cols) out.set(c.cat, [...(out.get(c.cat) || []), c])
  return [...out].map(([cat, list]) => ({ cat, cols: list })).sort((a, b) => catRank(a.cat) - catRank(b.cat))
}

// like columns together, where the first of them comes; the first leads
export function families(list) {
  const rows = []
  const at = {}
  for (const c of list) {
    if (c.fam && c.fam in at) rows[at[c.fam]].push(c)
    else {
      if (c.fam) at[c.fam] = rows.length
      rows.push([c])
    }
  }
  return rows
}

// what the catalog shows: the columns the query finds, of the source picked, by sections — in each the main families first,
// the minor ones and those empty on this site (`off`) behind its tail link. A family stands open by itself while a column
// of it but the first is shown; a search, and a source picked, show all they find at once, main first, no tail.
// → [{ cat, n, lead: [fam], tail: [fam], minor }], fam — { key, cols (with `why`), auto }
export function catalog(cols, { q = '', src = '', quiet = () => false, shown = () => false } = {}) {
  const qs = words(q)
  const found = cols.flatMap((c) => {
    const m = (!src || c.src === src) && match(c, qs)
    return m ? [{ ...c, why: m.why }] : []
  })
  const minor = (c) => !!c.off || quiet(c)
  const fams = (list) => families(list).map((f) => ({ key: f[0].key, cols: f, auto: qs.length ? f.length > 1 : f.slice(1).some(shown) }))
  return bySection(found).map(({ cat, cols: list }) => {
    const main = list.filter((c) => !minor(c))
    const rest = list.filter(minor)
    return qs.length || src ? { cat, n: list.length, lead: fams([...main, ...rest]), tail: [], minor: 0 }
      : { cat, n: list.length, lead: fams(main), tail: fams(rest), minor: rest.length }
  })
}

export const usedText = (n) => (n ? `у ${n} ${plural(n, 'виді', 'видах', 'видах')}` : 'ще ніде')

// the column a lab's `twin` names is of the same lab
export const twinOf = (c, byKey) => (c.twin && byKey[abs(c.twin, c.lab)]) || null

// one's own column (T470 §5): a header that already wears that icon — not of this very field — is said in the form, saving
// goes on; ✈ and ✈️ are one icon
const bare = (s) => String(s ?? '').replace(/\uFE0F/g, '').trim()
export const iconTaken = (cols, emoji, key = '') => (bare(emoji) && cols.find((c) => bare(c.icon) === bare(emoji) && c.fam !== `f.${key}`)) || null

// the dates an own checkmark may watch for «є нове»: not a lab's (which lab?), not one's own
export const watchable = (cols) => cols.filter((c) => c.type === 'date' && !c.lab && !c.own)
