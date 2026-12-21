import { plural } from './plural.js'
import { reader } from './tableDiff.js'
import { filterText } from './tableFilter.js'
import { isRel, sortOf, split } from './tableViews.js'
import { readWhere, whereText } from './tableWhere.js'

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
// a column said for one lab outright wears that lab — «Л3»; one of «this lab» is any lab's
const labOf = (id) => (isRel(id) ? '' : /^lab(\d+)(\.|$)/.exec(id)?.[1] || /^f\..+\.(\d+)$/.exec(id)?.[1] || '')

// `lab` — the lab the columns of «this lab» are named by; none — any: their names are the same for every lab
export function partText(kind, part, all, lab = 0) {
  const r = reader(all, lab)
  const name = (id) => family(id) || r.name(id) + (labOf(id) ? ` Л${labOf(id)}` : '')
  if (!part) return ''
  if (kind === 'cols') return split(part.cols).map(name).join(', ')
  if (kind === 'filter') return whereText(readWhere(part), (c) => (r.col(c.id) ? `${name(c.id)}: ${filterText(r.col(c.id), c.spec)}` : `${c.id} ${c.spec}`))
  if (kind === 'group') return split(part.group).filter((k) => k !== '-').map(name).join(' › ') || 'без груп — усі одним списком'
  return split(part.sort).map((s) => `${name(sortOf(s).id)} ${sortOf(s).desc ? '↓' : '↑'}`).join(', ')
}
// in how many live views a brick stands: «3 види», «ще ніде»
export const viewsText = (n) => (n ? `${n} ${plural(n, 'вид', 'види', 'видів')}` : 'ще ніде')
// how many columns a brick of them holds, a family as one
export const partSize = (kind, part) => (kind === 'cols' ? split(part?.cols).length : 0)
