import { age } from './dateAge.js'
import { fmtWhen } from './labs.js'

// how a cell of each column type reads and what a column adds up to (T240, T315); the filters — tableFilter.js, the order
// of rows and their groups — tableOrder.js, the columns themselves — tableCols.js
const EMPTY = '·'
const PICK = ['enum', 'lab', 'poll', 'multi']  // a cell holds answers out of a list
export const hasValue = (v) => v !== null && v !== undefined && v !== '' && v !== false && !(Array.isArray(v) && !v.length)
export const answers = (v) => (Array.isArray(v) ? v.map(String) : hasValue(v) ? [String(v)] : [])
export const option = (col, id) => col.options?.[id] || { emoji: '', text: String(id) }
export const optionLabel = (o) => [o.emoji, o.text].filter(Boolean).join(' ')
export const numberOf = (v) => (hasValue(v) && !Number.isNaN(Number(v)) ? Number(v) : null)
export const yes = (col) => col.type === 'bool' || col.type === 'link'  // a cell says yes or nothing
export const picks = (col) => PICK.includes(col.type)
const p2 = (n) => String(n).padStart(2, '0')
export const dayMonth = (iso) => { const d = new Date(iso); return `${p2(d.getDate())}.${p2(d.getMonth() + 1)}` }  // «27.11»
export const fullDate = (v) => fmtWhen(v, String(v).length <= 10)  // a bare day has no hour to show

// what the cell shows: the text, a colour, a line under it, the hover; a date goes as `at` — the cell draws it as a chip
// in the colour of `age` (a step, dateAge.js).
// A checkmark may be drawn by a sign and a colour of its own (`mark`, `tone`), and «no» — too (`no`: { mark, tone, hint }); a
// number or a text — said its own way (`show(v, row)`: 88 → «1:28»; a sum has no row); `logo` — a brand's sign drawn for a text that links.
// `dim` — the value is quiet (an intent, no fact); `moot` — only the big text is grey: the number that counts is under it
export function view(col, row) {
  const v = col.get(row)
  const hint = [col.title, col.hint?.(row)].filter(Boolean)
  const sub = col.sub?.(row) || ''
  const under = typeof sub === 'object' ? sub : {}  // a line under the cell with a date, { at, pre }, or a bold end, { pre, strong }
  const said = () => String(col.show ? col.show(v, row) : v)
  const out = { text: EMPTY, cls: 'none', sub: typeof sub === 'string' ? sub : under.strong ? `${under.pre || ''}${under.strong}` : '',
    subAt: under.at || '', subPre: under.pre || '', subStrong: under.strong || '', link: col.link?.(row) || '', title: '', dim: !!col.dim?.(row), moot: !!col.moot?.(row) }
  if (col.type === 'bool' && v === true) Object.assign(out, { text: col.mark || '✅', cls: col.tone ? `tone-${col.tone}` : 'yes' })
  else if (col.type === 'bool' && col.no) Object.assign(out, { text: col.no.mark, cls: col.no.tone ? `tone-${col.no.tone}` : 'no' }) && hint.push(col.no.hint)
  else if (col.type === 'link' && hasValue(v)) Object.assign(out, { text: col.icon || '🔗', cls: 'yes', link: v })
  else if (picks(col) && answers(v).length) {
    const picked = answers(v).map((id) => option(col, id))
    Object.assign(out, { text: picked.map((o) => o.emoji || o.text).join(' '), cls: picked.length === 1 && picked[0].color ? `tone-${picked[0].color}` : 'some' })
    hint.push(...picked.map(optionLabel))
    if (col.doubt) {  // a poll's answers the site cannot confirm are struck
      const doubt = col.doubt(row)
      out.parts = answers(v).map((id) => ({ text: option(col, id).emoji || option(col, id).text, cls: doubt.includes(id) ? 'doubt' : '' }))
      if (doubt.length) hint.push(`⚖️ сайт не бачить: ${doubt.map((id) => option(col, id).emoji).join(' ')}`)
    }
  } else if (col.type === 'number' && hasValue(v)) Object.assign(out, { text: said(), cls: Number(v) ? 'num' : 'zero' })
  else if (col.type === 'date' && hasValue(v)) {
    const old = age(col, row, v)
    Object.assign(out, { text: dayMonth(v), at: v, age: old?.step ?? null, cls: 'some' })
    hint.push(old ? `${fullDate(v)} · ${old.word}` : fullDate(v))
  } else if (col.type === 'text' && hasValue(v)) Object.assign(out, { text: said(), cls: 'some', logo: col.logo || '' }) && hint.push(said())
  if (out.sub) hint.push(out.sub)
  out.title = hint.join('\n')
  return out
}

// what a column adds up to over some rows, as chips: { id, text, n } — `id` is the filter that keeps those rows («1» for
// a checkmark, an answer's id); a number sums and a text counts into a chip without an id. `sum: false` on a number
// column — its sum says nothing (hours late): the filled cells are counted. `word` — the chip is a word, not an emoji.
// A column this site has nothing for (`off`) adds up to nothing, not to a zero
export function facets(col, rows) {
  if (col.off) return []
  const vs = rows.map((r) => col.get(r))
  if (col.type === 'number' && col.sum !== false) {
    const sum = Math.round(vs.reduce((s, v) => s + (numberOf(v) || 0), 0) * 10) / 10
    return [{ id: '', text: 'Σ', n: col.show ? col.show(sum) : sum }]
  }
  if (yes(col)) return [{ id: '1', text: col.mark || '✅', n: vs.filter(hasValue).length }]
  if (!picks(col)) return [{ id: '', text: '', n: vs.filter(hasValue).length }]
  const n = {}
  for (const v of vs) for (const id of answers(v)) n[id] = (n[id] || 0) + 1
  return Object.keys(col.options || {}).filter((id) => n[id])
    .map((id) => ({ id, text: option(col, id).emoji || option(col, id).text, word: !option(col, id).emoji, n: n[id], title: option(col, id).text }))
}
export const facetText = (f) => `${f.text}${f.word ? ' ' : ''}${f.n}`  // «✅18» · «вчасно 47»
