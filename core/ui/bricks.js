import { readWhere } from './tableWhere.js'

// a brick of views (T474): a named piece of a look, of one kind — a set of columns, a filter, a grouping, a sort. A look
// names it — b:<slug> where that kind lives: among the columns, as a condition of the filter, as the whole grouping or
// sort — and reads what it holds each time, so a brick changed is changed in every view that names it. `part` keeps that
// kind's keys as a view's query does: { cols } · { w } or { 'f.<column>': spec } · { group } · { sort }
export const KINDS = ['cols', 'filter', 'group', 'sort']
export const BRICK = '🧱'  // the sign of a brick wherever one is named — as a column's own sign stands before its name
const B = 'b:'
export const isBrick = (id) => String(id).startsWith(B)
export const token = (slug) => B + slug
export const slugOf = (id) => String(id).slice(B.length)

export const shelf = (bricks) => Object.fromEntries((bricks || []).map((b) => [b.slug, b]))  // by slug
// the brick an id names among `bricks`, while it is of that kind
export function brickAt(id, bricks, kind) {
  const b = isBrick(id) ? bricks?.[slugOf(id)] : null
  return b?.kind === kind ? b : null
}
// what a brick holds, read: the ids of its columns or levels («-» — no groups); its filter as a tree
export const idsOf = (b) => (b && b.kind !== 'filter' ? String(b.part[b.kind] || '').split(',').filter((k) => k && k !== '-' && !isBrick(k)) : [])
export const whereOf = (b) => readWhere(b?.kind === 'filter' ? b.part : {})
