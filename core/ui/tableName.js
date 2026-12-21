import { columns } from './tableCols.js'
import { NAME } from './tableViews.js'

// the column «Студент» (T460 §2): a column like the others — moved, hidden, brought back from the catalog; the grid draws
// its cell itself (the avatar, the name as a link). No band above it, as it always stood
export const NAME_COL = { key: NAME, id: NAME, group: '', cat: 'Профіль', fam: 'who', type: 'text', name: 'Студент', short: 'Студент',
                          title: 'Студент: прізвище й імʼя, без них — нік', get: (r) => r.name || r.nick }
export const allColumns = (data) => [NAME_COL, ...columns(data)]
