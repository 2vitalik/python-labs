import { plural } from '@core/plural.js'
import { taskIndex } from './catalog.js'
import { sentence } from './rules.js'

// the rows of «Описати словами» in words (T400): a proposal's or an operation's name for the lines that list them, the
// folded line of one put away, a removal's counts
const NOUN = { entity: 'сутність', window: 'вікно', level: 'рівень', rule: 'правило', field: 'поле', claim: 'картка' }
export const nounOf = (what) => NOUN[what] || ''
const cut = (s, n = 60) => (s.length > n ? `${s.slice(0, n - 1)}…` : s)
// a proposed rule in one line, its names standing for themselves (as AiRule reads them)
const names = (r) => [r.when, ...(r.cond || []), ...(r.then || [])].flatMap((x) => Object.values(x || {})).filter((v) => typeof v === 'string')
function ruleLine(r) {
  const s = sentence({ cond: [], then: [], ...r }, names(r).map((n) => ({ id: n, title: n, kind: '' })))
  return `${s.when}${s.cond ? `, якщо ${s.cond}` : ''} → ${s.then}`
}
// the bit an operation is about, inside a line: a stat's card title lower («Швидкість» → «швидкість», «HP» stays), and the
// item or state by name where the value does not say it — «пункт меню «Грати»»
const low = (s = '') => (s.slice(1) !== s.slice(1).toUpperCase() ? s[0].toLowerCase() + s.slice(1) : s)
export const bitOf = (d) => [low(d.label), ['item', 'state'].includes(d.part) && d.key && d.key !== d.was && `«${d.key}»`].filter(Boolean).join(' ')
// a bit removed, by name: «параметр «швидкість»», «стан «оглушений»»
export const partName = (d) => (d.part === 'stat' ? `параметр «${low(d.label || d.key)}»` : `${low(d.label)} «${d.key || d.was}»`)
const ACT = { set: 'зміна', rename: 'перейменування', replace: 'заміна', remove: 'видалення' }
export function itemName(it) {
  const d = it.data || {}
  if (it.group === 'op') return `${ACT[d.act]} «${[d.title, bitOf(d)].filter(Boolean).join(' · ')}»`
  if (it.group === 'unknown') return `«${it.quote}»`
  const title = it.group === 'rule' ? cut(ruleLine(d)) : it.group === 'claim' ? taskIndex.value[d.slug || d]?.title || d.slug || d : d.title
  return `${NOUN[it.group] || ''}${title ? ` «${title}»` : ''}`
}
// the folded line of a row put away: an operation says what it would have done
export function foldName(it) {
  const d = it.data, whose = [d.title, bitOf(d)].filter(Boolean).join(' · ')
  if (it.group !== 'op') return itemName(it)
  if (d.act === 'remove') return `видалити ${d.part ? `${d.title} · ${partName(d)}` : `${NOUN[d.what]} «${d.title}»`}`
  if (d.act === 'replace') return `заміна правила ${d.title}`
  return it.state === 'rejected' && `${d.was}${d.now}`.length <= 40 ? `${whose}: ${d.was} → ${d.now}` : whose
}

// a removal's counts: «2 правила · 3 картки, з них 1 зарахована · 2 знімки»; the menu items left without a target — apart
const say = (n, ...w) => `${n} ${plural(n, ...w)}`
export const lostLine = (l = {}) => [
  l.rules && say(l.rules, 'правило', 'правила', 'правил'),
  l.claims && say(l.claims, 'картка', 'картки', 'карток') + (l.accepted ? `, з них ${say(l.accepted, 'зарахована', 'зараховані', 'зарахованих')}` : ''),
  l.shots && say(l.shots, 'знімок', 'знімки', 'знімків'),
].filter(Boolean).join(' · ')
export const aimless = (n) => `${say(n, 'пункт', 'пункти', 'пунктів')} меню ${plural(n, 'лишиться', 'лишаться', 'лишаться')} без цілі`
