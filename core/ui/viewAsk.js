import { filterText } from './tableFilter.js'
import { abs, readState, shown, toSaved, usesLab, without } from './tableViews.js'
import { readWhere } from './tableWhere.js'

// a view by a request in words (T475): the server lays the request out as items — the base, «this lab», columns ±,
// conditions, groups, the order — each with the words it came from; the items taken are laid over the base here, by the
// engine's own functions, into a look as a view keeps it. A family or a brick (polls:…, fields:…, b:…) is named by its
// own name: added or taken away whole, never opened
export const SCRATCH = { cols: '', group: '-' }  // «з нуля»: «Студент» alone, no groups
const SET = /^(polls|fields|b):/
const cond = (a) => ({ id: a.key, spec: String(a.spec), not: !!a.not })
const sig = (r, lab) => r.map((c) => `${c.not ? '!' : ''}${abs(c.id, lab)}=${c.spec}`).join('|')

// is the column already among the state's — opened, or the very family; `lab` — «this lab» now
function there(s, cols, lab, key) {
  const k = abs(key, lab)
  return SET.test(key) ? s.cols.some((x) => abs(x, lab) === k) : shown({ ...s, lab }, cols).some((c) => c.key === k)
}
function column(s, cols, lab, { op, key }) {
  if (op === 'add') return there(s, cols, lab, key) ? s.cols : [...s.cols, key]
  if (SET.test(key)) return s.cols.filter((x) => abs(x, lab) !== abs(key, lab))
  const c = shown({ ...s, lab }, cols).find((x) => x.key === abs(key, lab))
  return c ? without({ ...s, lab }, cols, c.id) : s.cols
}
function filter(w, lab, { op, alts }) {
  if (op === 'add') return w.rows.some((r) => sig(r, lab) === sig(alts.map(cond), lab)) ? w : { ...w, rows: [...w.rows, alts.map(cond)] }
  const gone = (c) => alts.some((a) => abs(a.key, lab) === abs(c.id, lab))
  const rows = w.rows.map((r) => r.filter((c) => !gone(c))).filter((r) => r.length)
  return { any: w.any && !!rows.length, rows }
}

// the look the items taken make of the base (a saved query) — as a view keeps it. `lab` — the number «this lab» is now,
// where the base does not say one: families open by it; the look keeps saying the lab only where it said one or an item does
export function build(base, items, cols, lab = 0, bricks = cols.bricks || {}) {
  const s = readState({}, base, bricks)
  const at = () => s.lab || lab
  for (const i of items) {
    if (i.kind === 'lab') s.lab = Number(i.n) || 0
    else if (i.kind === 'col') s.cols = column(s, cols, at(), i)
    else if (i.kind === 'filter') s.where = filter(s.where, at(), i)
    else if (i.kind === 'group' || i.kind === 'sort') Object.assign(s, { [i.kind]: [...i.keys], of: { ...s.of, [i.kind]: '' } })
  }
  return toSaved(s)
}

// an item that changes nothing on this base: a column already shown, a condition already standing, the groups or the
// order as they are, «this lab» on a view that is of that lab or never speaks of one
export function have(base, item, cols, lab = 0, bricks = cols.bricks || {}) {
  const s = readState({}, base, bricks)
  if (item.kind === 'lab') return !usesLab(s) || s.lab === Number(item.n)
  if (['group', 'sort'].includes(item.kind)) return JSON.stringify(build(base, [item], cols, lab, bricks)) === JSON.stringify(toSaved(s))
  if (item.op !== 'add' || !['col', 'filter'].includes(item.kind)) return false
  return item.kind === 'col' ? there(s, cols, s.lab || lab, item.key) : filter(s.where, s.lab || lab, item) === s.where
}

// the base as the lab item taken turns it: «вже є» is said of the view the items make — a column of lab 3 is not there
// once «this lab» becomes the fourth
export function turned(base, items) {
  const l = items.find((i) => i.kind === 'lab' && i.ok)
  return l ? { ...base, lab: String(l.n) } : base
}

// what the items stand on: { slug, query }. The base item taken and ok — its view: the one open — as on screen, another —
// as saved, «з нуля» — SCRATCH on the view open; not taken — what is on screen. `open` — { slug, query } of the screen;
// `views` — the live ones; a view gone since the answer — the screen too
export function baseOf(items, picked, open, views = []) {
  const b = items.find((i) => i.kind === 'base' && i.ok && picked.includes(i.id))
  if (!b || b.slug === open.slug) return open
  if (!b.slug) return { slug: open.slug, query: SCRATCH }
  const v = views.find((x) => x.slug === b.slug)
  return v ? { slug: v.slug, query: v.query } : open
}

// does a condition added turn «або» because the base joins its conditions that way
export const orJoined = (base, items) => readWhere(base).any && items.some((i) => i.kind === 'filter' && i.op === 'add')

// ticked at the start: checked by the server, found in the request, and the model was sure
export const pre = (i) => i.kind !== 'unknown' && i.ok && i.said && i.sure

// what an item does, in the words of the line of setup; `col(id)` — the column an id names now (the page's own),
// the server's names stand in where there is none
const label = (c) => [c.icon ?? (c.short !== c.name ? c.short : ''), c.name].filter(Boolean).join(' ')
const labOf = (key) => (/^lab(\d+)(?:\.|$)/.exec(key) || /^f\.[^.]+\.(\d+)$/.exec(key))?.[1]  // a lab named by number, not «this lab»
export function say(i, col) {
  const named = (key, name) => (col(key) ? `${label(col(key))}${labOf(key) ? ` (лаба ${labOf(key)})` : ''}` : name || key)
  const word = (a) => `${a.not ? 'не ' : ''}${named(a.key, a.name)} — ${col(a.key) ? filterText(col(a.key), String(a.spec)) : a.spec}`
  const list = (sep, f = (k) => k) => i.keys.map((k, j) => f(named(k.replace(/^-/, ''), i.names?.[j]), k)).join(sep)
  if (i.kind === 'base') return i.slug ? `основа: ${i.name || i.slug}` : 'з нуля'
  if (i.kind === 'lab') return `ця лаба: ${i.n}`
  if (i.kind === 'col') return `${i.op === 'add' ? '＋' : '−'} колонка: ${named(i.key, i.name)}`
  if (i.kind === 'filter' && i.op === 'add') return `фільтр: ${i.alts.map(word).join(' або ')}`
  if (i.kind === 'filter') return `зняти фільтр: ${i.alts.map((a) => named(a.key, a.name)).join(', ')}`
  if (i.kind === 'group') return i.keys.length ? `групи: ${list(' → ')}` : 'без груп'
  if (i.kind === 'sort') return i.keys.length ? `порядок: ${list(', ', (n, k) => `${n} ${k.startsWith('-') ? '↓' : '↑'}`)}` : 'без сортування'
  return `не зрозумів: ${i.why}`
}
