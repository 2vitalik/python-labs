import { labName } from './labs.js'
import { site } from './site.js'
import { col } from './tableColsProfile.js'

// the site's part of a row: its own columns, and its /students filters as checkmarks (a filter with `table: false` has
// a column of its own among them)
export const siteCols = () => {
  const g = site.students.page || 'Сайт'
  return [...(site.table?.cols || []).map((c) => ({ group: g, cat: g, name: c.title, title: c.name, ...c })),
          ...site.students.facets.filter((f) => f.table !== false).map((f) => col(f.key, f.cat || g, 'bool', f.title, f.text, (s) => !!f.has(s), f.about || f.title))]
}

// the teacher's own columns (T470 §5): a field on a student, or on each lab; its stamp and «є нове» — tableCols.js finish()
const TYPE = { bool: 'bool', select: 'enum', multi: 'multi', number: 'number', text: 'text', date: 'date', link: 'link' }
const WORD = { bool: 'галочка з датою', select: 'вибір', multi: 'кілька варіантів', number: 'число', text: 'текст', date: 'дата', link: 'посилання' }
export function fields(list, labs) {
  const make = (f, n) => {
    const at = n ? `${f.key}.${n}` : f.key  // the cell's name in row.fields and row.stamps
    const own = col(`f.${at}`, n ? 'Лаба' : 'Свої', TYPE[f.type], f.title, f.emoji ? `${f.emoji} ${f.title}` : f.title, (r) => r.fields[at] ?? null,
      f.about || `Своя колонка: ${WORD[f.type]}`, { src: 'hand', fam: `f.${f.key}`, options: Object.fromEntries((f.options || []).map((o) => [o.id, o])),
        edit: 'field', field: f, own: true })
    return n ? { ...own, group: labName(n), lab: n, title: `${labName(n)}: ${f.title}` } : own
  }
  return list.flatMap((f) => (f.scope === 'lab' ? labs.map((n) => make(f, n)) : [make(f, 0)]))
}
