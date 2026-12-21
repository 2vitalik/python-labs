import { putFieldValue, putStudentLab } from './api.js'

// a cell of /table edited: the row takes what the API answers — of an own column the value and who set it when (row.stamps,
// T470 §5) — nothing else reloads. `touch` — the same value again, today: a checkmark set anew
export async function editCell(c, row, value, touch = false) {
  if (c.edit === 'field') {
    const r = await putFieldValue(row.nick, c.field.key, { value, lab: c.lab || 0, ...(touch && { touch }) })
    if (r.value === null) delete row.fields[r.column]
    else row.fields[r.column] = r.value
    row.stamps ??= {}
    if (r.at) row.stamps[r.column] = { at: r.at, by: r.by }
    else delete row.stamps[r.column]
  } else if (c.edit === 'mark') {
    // one field of the lab's mark, '' when its text is cleared — or several at once: the column says them itself, `patch(value)`
    const body = c.patch ? c.patch(value) : { [c.field]: value ?? (c.type === 'bool' ? false : '') }
    row.labs[c.lab] = await putStudentLab(row.nick, c.lab, body)
  }
}

// an edit in a picked row goes to every picked row the table shows (tableSel.js): «записано N» lit for a moment (t.flash);
// fewer than two — the row alone; more than MANY — asked first: one click must not rewrite a whole group unseen
const MANY = 10
export async function editRows(t, rows, c, row, value, touch) {
  if (rows.length < 2) return editCell(c, row, value, touch)
  if (rows.length > MANY && !confirm(`Записати це всім ${rows.length} вибраним рядкам?`)) return
  const done = await Promise.allSettled(rows.map((r) => editCell(c, r, value, touch)))
  const failed = done.filter((d) => d.status === 'rejected')
  t.flash(`wrote:${done.length - failed.length}`)
  if (failed.length) throw new Error(`записано ${done.length - failed.length} з ${done.length}: ${failed[0].reason?.message || 'помилка'}`)
}
