import { brickAt, idsOf, whereOf } from './bricks.js'
import { plural } from './plural.js'
import { readState, shown, sortOf } from './tableViews.js'
import { condsOf } from './tableWhere.js'

// where a field of one's own is used, before it is deleted: the views that show it — in «Свої» or a brick too — or group,
// sort or filter by it, and the bricks that name it
export function fieldUses(key, views, bricks, cols) {
  const mine = (id) => id === `f.${key}` || id.startsWith(`f.${key}.`)
  const asked = (w) => condsOf(w).some((c) => mine(c.id))
  const holds = (b) => !!b && (b.kind === 'filter' ? asked(whereOf(b)) : idsOf(b).some((id) => mine(sortOf(id).id)))
  const has = (v) => {
    const s = readState({}, v.query, cols.bricks)
    return [...s.group, ...s.sort.map((x) => sortOf(x).id)].some(mine) || asked(s.where)
      || condsOf(s.where).some((c) => holds(brickAt(c.id, cols.bricks, 'filter'))) || shown({ ...s, lab: s.lab || 1 }, cols).some((c) => mine(c.key))
  }
  return { views: views.filter(has), bricks: bricks.filter(holds) }
}
// «ужито в 3 видах і 1 цеглинці: «Усе», «Лаба 3»…»
export function usesText({ views, bricks }, most = 4) {
  const [v, b] = [views.length, bricks.length]
  if (!v && !b) return 'не вжито в жодному виді'
  const names = [...views, ...bricks].map((x) => `«${x.title}»`)
  const n = [v && `${v} ${plural(v, 'виді', 'видах', 'видах')}`, b && `${b} ${plural(b, 'цеглинці', 'цеглинках', 'цеглинках')}`].filter(Boolean).join(' і ')
  return `ужито в ${n}: ${names.slice(0, most).join(', ')}${names.length > most ? ` і ще ${names.length - most}` : ''}`
}
