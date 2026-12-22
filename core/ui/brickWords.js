import { plural } from './plural.js'
import { reader } from './tableDiff.js'
import { filterText } from './tableFilter.js'
import { gone, sortOf, split } from './tableViews.js'
import { condsOf, readWhere, whereText } from './tableWhere.js'

// a brick in words (T474): what its `part` holds — the names of its columns, its filter as a sentence, its levels
export const KIND = {
  cols: { icon: 'cols3', one: 'Колонки', many: 'Колонки', panel: 'cols' },
  filter: { icon: 'filter', one: 'Фільтр', many: 'Фільтри', panel: 'filters' },
  group: { icon: 'layers', one: 'Групування', many: 'Групи', panel: 'groups' },
  sort: { icon: 'sort', one: 'Сортування', many: 'Сортування', panel: 'sort' },
}
// a family grows on its own: it has no one name
const family = (id) => (id === 'fields:' ? 'свої колонки' : /^fields:lab\d*$/.test(id) ? `свої колонки лаби ${id.slice(10)}`.trim()
  : /^polls:lab\d*$/.test(id) ? `опитування лаби ${id.slice(9)}`.trim() : id.startsWith('polls:') ? `опитування «${id.slice(6)}»` : '')

// `lab` — the lab the columns of «this lab» are named by; none — any: their names are the same for every lab
export function partText(kind, part, all, lab = 0) {
  const r = reader(all, lab)
  const name = (id) => family(id) || r.name(id)
  if (!part) return ''
  if (kind === 'cols') return split(part.cols).map(name).join(', ')
  if (kind === 'filter') return whereText(readWhere(part), (c) => (r.col(c.id) ? `${name(c.id)}: ${filterText(r.col(c.id), c.spec)}` : gone(c.id)))
  if (kind === 'group') return split(part.group).filter((k) => k !== '-').map(name).join(' › ') || 'без груп — усі одним списком'
  return split(part.sort).map((s) => `${name(sortOf(s).id)} ${sortOf(s).desc ? '↓' : '↑'}`).join(', ')
}
// in how many live views a brick stands: «3 види», «ще ніде»
export const viewsText = (n) => (n ? `${n} ${plural(n, 'вид', 'види', 'видів')}` : 'ще ніде')
// how much a brick holds: «9 колонок» — a family as one — «2 умови», «1 рівень»
const UNIT = { cols: ['колонка', 'колонки', 'колонок'], filter: ['умова', 'умови', 'умов'], group: ['рівень', 'рівні', 'рівнів'], sort: ['рівень', 'рівні', 'рівнів'] }
export function sizeText(kind, part) {
  const n = kind === 'filter' ? condsOf(readWhere(part || {})).length : split(part?.[kind]).filter((k) => k !== '-').length
  return `${n} ${plural(n, ...UNIT[kind])}`
}
