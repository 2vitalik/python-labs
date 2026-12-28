import { picks } from './table.js'
import { cell } from './tableCell.js'
import { NAME, abs } from './tableViews.js'

// a composite cell's wiring (T470 §4): the columns its parts name — and one's own composite (T473): a field of type `look`
// put together in its form (FieldCell.vue) — the parts the form lists, which columns will do for each, a draft on the rows

// keys to columns, a lab's said of the column's own lab; a key with no column drops out
function parts(spec, n, byKey) {
  const one = (p) => (typeof p === 'function' ? p : byKey[abs(p, n)])
  return Object.fromEntries(Object.entries(spec).map(([k, p]) => [k, Array.isArray(p) ? p.map(one).filter(Boolean) : one(p)])
    .filter(([, p]) => (Array.isArray(p) ? p.length : p)))
}

// one's own composite sorts, filters and sums as the first column of its big value does (a lab's state — as a plain choice:
// its click is the lab editor's); with no about of its own it names its parts
const lead = ([m, or]) => (m ? { type: m.type === 'lab' ? 'enum' : m.type, get: m.get, options: m.options, off: (or || m).off && m.off } : { type: 'text', get: () => null })
const named = (p) => [...new Set(Object.values(p).flat().map((c) => c.name))].join(' · ')
export function compose(c, byKey) {
  c.parts = parts(c.cell, c.lab, byKey)
  if (c.field?.type !== 'look') return c
  return Object.assign(c, lead(c.parts.main || []), c.about ? {} : { about: `Складена клітинка: ${named(c.parts) || 'частин нема'}` })
}

// the parts as the form lists them (`or` — the second of `main`); `fits` — the columns that will do, where not any
export const SLOTS = [
  { k: 'main', word: 'велике значення', hint: 'Головне в клітинці. За цією колонкою складена сортується, фільтрується й рахує підсумок' },
  { k: 'or', word: 'якщо порожнє', hint: 'Що стане великим, коли в першій колонці порожньо' },
  { k: 'sub', word: 'під ним', hint: 'Дрібний рядок під великим значенням: дата чи текст' },
  { k: 'late', word: '«+N» поруч', hint: 'Число біля нижнього рядка, коли воно більше за нуль: «+3»; менше за нуль — «−3» біля великого значення', fits: (c) => c.type === 'number' },
  { k: 'tone', word: 'колір', hint: 'Смужка ліворуч — кольору відповіді з цієї колонки', fits: (c) => picks(c) && Object.values(c.options || {}).some((o) => o.color) },
  { k: 'mark', word: 'значок', hint: 'Малий значок у кутку: значення цієї колонки', fits: (c) => picks(c) || c.type === 'bool' },
  { k: 'link', word: 'посилання', hint: '🔗 у кутку — адреса з цієї колонки', fits: (c) => c.type === 'link' || !!c.link },
]
// will the column do as that part of the field `self`: no composite, not «Студент», not the field's own; a field on a student
// knows no «this lab»
export const fits = (slot, c, scope, self = '') => !c.cell && c.key !== NAME && c.field?.key !== (self || null) && (scope === 'lab' || !c.lab) && (!slot.fits || slot.fits(c))
// the composites of one's own that the field `key` is a part of, by name: deleted, it leaves their part empty
export const partOf = (cols, key) => [...new Set(cols.filter((c) => c.field?.type === 'look' && Object.values(c.parts || {}).flat().some((p) => p.fam === `f.${key}`))
  .map((c) => c.name))]

const REST = ['sub', 'late', 'tone', 'mark', 'link']
export const toForm = (spec) => ({ main: spec?.main?.[0] || '', or: spec?.main?.[1] || '', ...Object.fromEntries(REST.map((k) => [k, spec?.[k] || ''])) })
export const toCell = ({ main, or, ...rest }) => ({ main: [...new Set([main, or])].filter(Boolean), ...rest })

// the column a form's draft makes — of the lab the view is turned to, when it is on labs
export const draft = (form, byKey, lab) => compose({ title: form.title.trim() || 'Складена клітинка', lab: form.scope === 'lab' ? lab : 0, cell: toCell(form.cell),
  field: { type: 'look' } }, byKey)

// a few rows to show a cell on: each unlike those before it, the empty ones last; the hover says whose row it is
export function samples(col, rows, n = 4) {
  const seen = new Set()
  const out = []
  for (const row of rows) {
    const v = cell(col, row)
    const sig = [v.text, v.tone, v.sub || !!v.subAt, v.late, v.drop, v.mark, !!v.link].join()
    if (!seen.has(sig) && seen.add(sig)) out.push({ ...v, title: `${row.name || row.nick}\n${v.title}` })
    if (out.length === n) break
  }
  return out.sort((a, b) => (a.cls === 'none') - (b.cls === 'none'))
}
