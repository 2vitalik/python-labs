import { brickAt, idsOf, isBrick, token, whereOf } from './bricks.js'
import { condsOf, hasWhere, plainOf, readWhere, writeWhere } from './tableWhere.js'

// the state of a view of /table (T315 §12.1, T460 §1): columns, levels of grouping and sort, «this lab», the filter — carried by the
// URL exactly as a saved view carries its `query`. A column's id may speak of «this lab»: lab · lab.before · f.<field>.lab · polls:lab ·
// fields:lab read with lab=N as labN · labN.before · f.<field>.N · polls:labN · fields:labN — one view serves every lab.
// An id may name a brick (bricks.js): b:<slug> among the columns opens into the brick's as a family does; the list of all
// columns carries the bricks to open them by — `cols.bricks`, by slug (tableName.js)
export const NAME = 'name'  // the column «Студент»

// «lab1», «Лаба 1», «л1», «дедлайн 1» → lab1: a poll's tag names the lab its answers are about
export const labTag = (t) => {
  const m = String(t).toLowerCase().replace(/\s+/g, '').match(/^(?:lab|l|лаба|лаб|л|дедлайн|deadline|дл)(\d+)$/)
  return m ? `lab${m[1]}` : ''
}
export const normTag = (t) => labTag(t) || String(t).toLowerCase().trim()

export const abs = (id, lab) => (!lab ? id
  : id === 'lab' ? `lab${lab}`
  : id.startsWith('lab.') ? `lab${lab}${id.slice(3)}`
  : /^(polls|fields):lab$/.test(id) ? `${id}${lab}`
  : /^f\.[^.]+\.lab$/.test(id) ? `${id.slice(0, -3)}${lab}` : id)
export const isRel = (id) => abs(id, 1) !== id
// the lab an id names outright — «Л3»; one of «this lab» names none
export const labOf = (id) => /^lab(\d+)(?:\.|$)/.exec(id)?.[1] || /^f\.[^.]+\.(\d+)$/.exec(id)?.[1] || ''
// a column in a chip: its short — and its lab, where the id names one outright or `several` labs stand side by side
export const shortOf = (c, several = false) => c.short + (c.lab && (several || !isRel(c.id)) ? ` Л${c.lab}` : '')
// said in place of a column that is no more: a key says nothing to the one who reads
export const gone = (id) => (id.startsWith('f.') ? 'видалена колонка' : 'колонка, якої тут нема')
// a column of lab N, said as «this lab»
export function rel(key, lab) {
  const n = String(lab)
  if (!lab) return key
  if (key === `lab${n}`) return 'lab'
  if (key.startsWith(`lab${n}.`)) return `lab${key.slice(3 + n.length)}`
  if (/^f\.[^.]+\.\d+$/.test(key) && key.endsWith(`.${n}`)) return `${key.slice(0, -n.length)}lab`
  return key
}

export const split = (s) => String(s || '').split(',').filter(Boolean)
export const sortOf = (s) => ({ id: s.replace(/^-/, ''), desc: s.startsWith('-') })
export const index = (cols) => Object.fromEntries(cols.map((c) => [c.key, c]))
// the column an id names now, wearing that id: the page sorts, filters and hides by it
export const colOf = (id, byKey, lab) => (byKey[abs(id, lab)] ? { ...byKey[abs(id, lab)], id } : undefined)

// a family grows on its own: polls:lab1 — polls tagged lab1 · fields:lab1 — own fields on lab 1 · fields: — on students;
// of the own fields only those said to stand «у всіх видах» (`spread`, T470 §5): a new one shows where it was added
function open(id, cols, lab) {
  const a = abs(id, lab)
  if (isBrick(a)) return idsOf(brickAt(a, cols.bricks, 'cols')).flatMap((k) => open(k, cols, lab))
  if (a.startsWith('polls:')) return cols.filter((c) => c.poll && (!a.slice(6) || c.tags.some((t) => normTag(t) === a.slice(6)))).map((c) => c.key)
  if (!a.startsWith('fields:')) return [id]
  const n = Number(a.slice(7).replace(/\D/g, '')) || 0
  return cols.filter((c) => c.own && c.field?.spread !== false && (c.lab || 0) === n).map((c) => (a === id ? c.key : rel(c.key, n)))
}
// the columns a state shows, families opened, each once
export function shown(state, cols) {
  const byKey = index(cols)
  const seen = new Set()
  return state.cols.flatMap((id) => open(id, cols, state.lab)).map((id) => colOf(id, byKey, state.lab))
    .filter((c) => c && !seen.has(c.key) && seen.add(c.key))
}

// the state's columns with one hidden: only the family it stood in opens, the others still grow on their own
export const without = (state, cols, id) => state.cols.flatMap((k) => {
  const ids = open(k, cols, state.lab)
  return ids.includes(id) ? ids.filter((x) => x !== id) : [k]
})

// a column put before another (`before` — its id, '' — the end): a family opens only when the move takes one out of it or
// cuts into it — a column set down beside a family leaves it growing
export function reorder(state, cols, id, before) {
  const ids = (k) => open(k, cols, state.lab)
  const cut = (k) => k.includes(':') && (ids(k).includes(id) || ids(k).indexOf(before) > 0)
  const list = state.cols.flatMap((k) => (cut(k) ? ids(k) : [k])).filter((k) => k !== id)
  const at = before ? list.findIndex((k) => k === before || (k.includes(':') && ids(k)[0] === before)) : -1
  list.splice(at < 0 ? list.length : at, 0, id)
  return list
}

// «Студент» is a column like the others (T460 §2). A view that does not name it has it first, as it always stood; one
// that names it has it there; «-name» says it is hidden
const readCols = (text) => {
  const ids = split(text)
  return ids.includes(`-${NAME}`) ? ids.filter((k) => k !== `-${NAME}`) : ids.includes(NAME) ? ids : [NAME, ...ids]
}
const writeCols = (ids) => (!ids.includes(NAME) ? [`-${NAME}`, ...ids] : ids[0] === NAME ? ids.slice(1) : ids).join()

// a grouping or a sort that is one brick's name reads as what the brick holds: [the levels, the brick's slug or '']
function whole(text, kind, bricks) {
  const ids = split(text === '-' ? '' : text)
  const b = ids.length === 1 ? brickAt(ids[0], bricks, kind) : null
  return b ? [idsOf(b), b.slug] : [ids.filter((k) => !isBrick(k)), '']
}

// the state out of the URL: a URL with `cols` says it all — a sort or a lab it does not name is none, whatever the view
// keeps; one without takes the view's query and lays its own over it.
// `where` — the filter (tableWhere.js); `filters` — its plain conditions by column, to read only; `stick` — «Студент»
// stays at the left edge as the table scrolls; `bricks` — the bricks its names are read by, by slug; `of` — the brick
// the whole grouping and the whole sort are, by slug: the levels are the brick's, the look keeps its name
export function readState(query, base = {}, bricks = {}) {
  const own = 'cols' in query
  const where = readWhere(own || hasWhere(query) ? query : base)
  const pick = (k) => (query[k] !== undefined ? String(query[k]) : own ? undefined : base[k])
  const [group, byGroup] = whole(pick('group') ?? 'group', 'group', bricks)
  const [sort, bySort] = whole(pick('sort'), 'sort', bricks)
  return { cols: readCols(own ? query.cols : base.cols), stick: pick('stick') !== '0', group, sort, of: { group: byGroup, sort: bySort },
           lab: Number(pick('lab')) || 0, q: String(query.q || ''), where, filters: plainOf(where), bricks }
}

// does the state speak of «this lab» anywhere — in what its bricks hold too: only then its `lab` means something
export function usesLab(s) {
  const cols = s.cols.flatMap((k) => (isBrick(k) ? idsOf(brickAt(k, s.bricks, 'cols')) : [k]))
  const conds = condsOf(s.where).flatMap((c) => (isBrick(c.id) ? condsOf(whereOf(brickAt(c.id, s.bricks, 'filter'))) : [c]))
  return [...cols, ...s.group, ...s.sort.map((x) => sortOf(x).id), ...conds.map((c) => c.id)].some(isRel)
}

export function toQuery(state, view) {
  const levels = (kind) => (state.of?.[kind] ? token(state.of[kind]) : state[kind].join())
  return { view, cols: writeCols(state.cols), stick: state.stick ? undefined : '0', group: levels('group') || '-', sort: levels('sort') || undefined,
           lab: (usesLab(state) && state.lab) || undefined, q: state.q || undefined, ...writeWhere(state.where) }
}
// what a view keeps: the same shape the URL has, less the view's name and the search
export const toSaved = (state) => Object.fromEntries(Object.entries(toQuery(state)).filter(([k, v]) => k !== 'view' && k !== 'q' && v !== undefined).map(([k, v]) => [k, String(v)]))

// a query in one spelling, to compare two (tableDiff.js): ids said for «this lab» wherever they are of it — so «Лаба 1» and
// its copy turned to lab 2 differ by the lab alone. `parts` — the columns as the view names them: { token, ids }, a family
// with what it opens into now — a brick too; `cols` — all of them opened; `of` — the bricks the grouping and the sort are;
// `rel` — it speaks of «this lab»: only then its `lab` says something, 0 — the nearest one
export function canon(query, cols) {
  const s = readState({}, query, cols.bricks)
  const byKey = index(cols)
  const say = (id) => rel(abs(id, s.lab), s.lab)
  const family = (k) => abs(k, s.lab).replace(new RegExp(`^(polls|fields):lab${s.lab}$`), '$1:lab')
  const parts = s.cols.map((k) => ({ token: k.includes(':') ? family(k) : say(k), ids: open(k, cols, s.lab).filter((id) => colOf(id, byKey, s.lab)).map(say) }))
  const out = { cols: [...new Set(parts.flatMap((p) => p.ids))], group: s.group.map(say), sort: s.sort.map((x) => (sortOf(x).desc ? '-' : '') + say(sortOf(x).id)),
                where: { any: s.where.any, rows: s.where.rows.map((r) => r.map((c) => ({ ...c, id: say(c.id) }))) } }
  const speaks = usesLab({ ...out, cols: [...out.cols, ...parts.map((p) => p.token)], bricks: s.bricks })
  return { ...out, parts, of: s.of, stick: s.stick, name: s.cols.includes(NAME), rel: speaks, lab: speaks ? s.lab : 0 }
}
