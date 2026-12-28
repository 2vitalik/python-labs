import { answers, dayMonth, fullDate, hasValue, numberOf, option, optionLabel, picks, view } from './table.js'
import { paint } from './tablePaint.js'

// a cell of /table as it is drawn (T470 §4–§5): a composite one — its parts (look); an own one says who set it and when; the
// rest — view() as it is; a number whose value has a meaning — in its colour (tablePaint.js)
export function cell(col, row) {
  if (col.parts) return look(col, row)
  const out = view(col, row)
  if (col.type === 'number') out.paint = paint(col, col.get(row))
  if (!col.own) return out
  const st = col.stamp(row)
  if (col.type === 'bool') return check(col, row, out, st)
  if (st?.at && hasValue(col.get(row))) out.title += `\nзмінив${by(st)} · ${fullDate(st.at)}`
  return out
}
const by = (st) => (st.by ? ` ${st.by}` : '')

// where a cell may break when the table does not fit the window (T510 §5): the line under — between its parts, each keeps its
// sign: «комітів: 14,» · «за добу до строку 4»; the value — anywhere, when it is a text and a long one
export const subParts = (sub) => sub.replace(/( ·|,) +/g, '$1\n').split('\n')
export const isLong = (v) => !v.look && !v.at && !v.parts && !v.logo && [...v.text].length > 16

// an own checkmark: «✓ 21.12» — set that day; something new since — the warning's colour and «є нове» under it. One that
// watches a date keeps its line under even empty (`keep`): «є нове» coming moves no row
function check(col, row, out, st) {
  const keep = !!col.watch
  if (col.get(row) !== true) return { ...out, keep }
  const news = !!col.news?.(row)
  const lines = [col.title, st?.at && `позначив${by(st)} · ${fullDate(st.at)}`, news && `нове: ${col.watch.name} ${fullDate(col.watch.get(row))}`]
  return { ...out, text: st?.at ? `✓ ${dayMonth(st.at)}` : '✓', cls: news ? 'news' : 'tick', sub: news ? 'є нове' : '', keep, title: lines.filter(Boolean).join('\n') }
}

// what a click on an editable checkmark writes: empty — sets it; set, nothing new — takes it off; set and something new since —
// sets it again, today (`touch`)
export function flip(col, row) {
  const on = col.get(row) === true
  if (col.edit === 'mark') return { value: !on }
  return !on ? { value: true } : col.news?.(row) ? { value: true, touch: true } : { value: null }
}

// a composite cell (§4, K8 «a»): a part is a column or a function of the row. The first of `main` with a value — big; under it
// `sub` (a date — a chip) and «+N» of `late`, below zero — «−N» beside the big one (`drop`); `tone` — the strip at the left;
// `mark` and `link` — small in the top right corner; the hover — the column's title, then «назва: значення» per part that has one
const valueOf = (p, row) => (typeof p === 'function' ? p(row) : p?.get(row))
function said(p, row) {
  if (typeof p === 'function') return { text: String(p(row)), link: String(p(row)) }
  const v = view(p, row)
  return v.moot ? { ...v, text: String(p.get(row)) } : v  // no room here for the bold line under a moot number: the one that counts
}
function told(c, row) {
  const v = c.get(row)
  return picks(c) ? answers(v).map((id) => optionLabel(option(c, id))).join(', ') : c.type === 'date' ? fullDate(v) : c.type === 'bool' ? 'так' : String(v)
}
const small = (n) => (n < 10 ? Math.round(n * 10) / 10 : Math.round(n))  // a small sign: tenths only under ten (+0.4, +328)
function look(col, row) {
  const p = col.parts
  const has = (x) => !!x && hasValue(valueOf(x, row))
  const main = (p.main || []).find(has)
  const sub = has(p.sub) ? said(p.sub, row) : null
  const late = numberOf(valueOf(p.late, row))
  const tone = typeof p.tone === 'function' ? p.tone(row) : has(p.tone) ? option(p.tone, answers(valueOf(p.tone, row))[0]).color : ''
  const link = has(p.link) ? said(p.link, row).link || String(valueOf(p.link, row)) : ''
  const parts = [...new Set([...(p.main || []), p.sub, p.late, p.tone, p.mark, p.link])].filter((x) => typeof x === 'object' && has(x))
  const num = main?.type === 'number'
  return { look: true, text: main ? said(main, row).text : '·', cls: main ? 'some' : 'none', num, paint: num ? paint(main, valueOf(main, row)) : '',
    sub: sub && !sub.at ? sub.text : '', subAt: sub?.at || '', late: late > 0 ? `+${small(late)}` : '', drop: late < 0 ? `−${small(-late)}` : '',
    tone: tone || '',
    mark: has(p.mark) ? said(p.mark, row).text : '', link, linkIcon: p.link?.icon || '🔗',
    title: [col.title, ...parts.map((c) => `${c.name}: ${told(c, row)}`)].join('\n') }
}
