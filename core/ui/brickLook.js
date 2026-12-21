import { brickAt, idsOf, isBrick, slugOf, token, whereOf } from './bricks.js'
import { NAME, canon, split, toSaved } from './tableViews.js'
import { addRow, condsOf, readWhere, writeWhere } from './tableWhere.js'

// what a look does with bricks (T474) — the state in, a patch for `set` out: which bricks it names, one put in or taken
// out, a name written out as what the brick holds («відвʼязати»), a part of the look cut out to become a brick
const at = (w, slug) => {
  for (const [i, r] of w.rows.entries()) if (r.some((c) => c.id === token(slug))) return [i, r.findIndex((c) => c.id === token(slug))]
  return null
}

// the bricks a look names, by kind: several among the columns and in the filter, one as the grouping, one as the sort
export const named = (s) => ({ cols: s.cols.filter(isBrick).map(slugOf), filter: [...new Set(condsOf(s.where).map((c) => c.id).filter(isBrick).map(slugOf))],
                               group: s.of.group, sort: s.of.sort })
export const has = (s, b) => [named(s)[b.kind]].flat().includes(b.slug)
// does a saved query name the brick
export const names = (query, slug) => [query.cols, query.group, query.sort].some((x) => split(x).includes(token(slug)))
  || condsOf(readWhere(query)).some((c) => c.id === token(slug))

// a brick put into the look: beside what is there — its columns after the others, its filter as one more row; `only` — in
// place of all that kind holds. A grouping and a sort are whole: the brick is all of it either way
export function put(s, b, only = false) {
  const name = token(b.slug)
  if (b.kind === 'cols') return { cols: [...s.cols.filter((k) => (only ? k === NAME : k !== name)), name] }
  if (b.kind === 'filter') return { where: only ? { any: false, rows: [[{ id: name, spec: '1', not: false }]] } : at(s.where, b.slug) ? s.where : addRow(s.where, name, '1') }
  return { [b.kind]: idsOf(b), of: { [b.kind]: b.slug } }
}
// …and taken out, with all it brought
export function drop(s, b) {
  if (b.kind === 'cols') return { cols: s.cols.filter((k) => k !== token(b.slug)) }
  if (b.kind === 'filter') return { where: { ...s.where, rows: s.where.rows.map((r) => r.filter((c) => c.id !== token(b.slug))).filter((r) => r.length) } }
  return { [b.kind]: [] }
}

// a brick's filter `tree` written into `w` in place of its name at row i, condition j. null — where two levels cannot say
// it: a brick of several conditions under «не», or one joined another way than the place it stands in
export function inline(w, i, j, tree) {
  const here = w.rows[i]
  const conds = condsOf(tree)
  const swap = (rows) => ({ ...w, rows: [...w.rows.slice(0, i), ...rows, ...w.rows.slice(i + 1)] })
  const inRow = (list) => [[...here.slice(0, j), ...list, ...here.slice(j + 1)]].filter((r) => r.length)
  if (conds.length < 2) return swap(inRow(conds.map((c) => ({ ...c, not: c.not !== here[j].not }))))
  if (here[j].not) return null
  if (condsOf(w).length === 1) return { any: tree.any, rows: tree.rows }
  // the brick as one list and how it is joined: a single row — the way a row joins, single conditions — the way rows do
  const flat = tree.rows.length === 1 ? { or: !tree.any, list: tree.rows[0] } : tree.rows.every((r) => r.length === 1) ? { or: tree.any, list: tree.rows.map((r) => r[0]) } : null
  if (here.length > 1) return flat?.or === !w.any ? swap(inRow(flat.list)) : null  // inside a row: «або» while the rows are «і»
  return tree.any === w.any ? swap(tree.rows) : flat?.or === w.any ? swap(flat.list.map((c) => [c])) : null
}

// the brick's name written out as what it holds: the look stays, the tie goes. null — a filter that cannot be written out
export function loose(s, b) {
  if (b.kind === 'cols') return { cols: [...new Set(s.cols.flatMap((k) => (k === token(b.slug) ? idsOf(b) : [k])))] }
  if (b.kind !== 'filter') return { [b.kind]: s[b.kind] }
  let w = s.where
  for (let p = at(w, b.slug); w && p; p = w && at(w, b.slug)) w = inline(w, ...p, whereOf(b))
  return w && { where: w }
}

// a part of the look cut out to be a brick: that kind's keys as a view keeps them, said for «this lab» where they are
// of it, the bricks named there written out. null — nothing to keep, or a filter that cannot be written out
export function partOf(s, kind, cols) {
  const q = canon(toSaved(s), cols)
  if (kind === 'group') return { group: q.group.join() || '-' }
  if (kind === 'sort') return q.sort.length ? { sort: q.sort.join() } : null
  if (kind === 'cols') {
    const ids = [...new Set(q.parts.flatMap((p) => (isBrick(p.token) ? idsOf(brickAt(p.token, s.bricks, 'cols')) : [p.token])))].filter((k) => k !== NAME)
    return ids.length ? { cols: ids.join() } : null
  }
  let w = q.where
  for (const slug of named(s).filter) for (let p = at(w, slug); w && p; p = w && at(w, slug)) w = inline(w, ...p, whereOf(s.bricks[slug]))
  return w && condsOf(w).length ? writeWhere(w) : null
}
// the brick that holds just this part already
const spell = (part) => JSON.stringify(Object.entries(part).sort())
export const twin = (part, kind, bricks) => (part ? Object.values(bricks).find((b) => b.kind === kind && !b.archived_at && spell(b.part) === spell(part)) : undefined)
