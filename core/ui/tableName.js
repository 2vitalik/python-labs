import { columns, finish } from './tableCols.js'
import { NAME } from './tableViews.js'

// the column «Студент» (T460 §2): a column like the others — moved, hidden, brought back from the catalog; the grid draws
// its cell itself (the avatar, the name as a link). No band above it, as it always stood; no icon — the one header without
export const NAME_COL = finish([{ key: NAME, id: NAME, group: '', cat: 'Профіль', fam: 'who', type: 'text', name: 'Студент', short: 'Студент',
  title: 'Студент: прізвище й імʼя, без них — нік', about: 'Прізвище й імʼя з профілю, без них — нік; клік — сторінка студента', get: (r) => r.name || r.nick }])[0]
export const allColumns = (data) => [NAME_COL, ...columns(data)]
