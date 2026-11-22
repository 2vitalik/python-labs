import { plural } from '@core/plural.js'
import { HEADS } from './sections.js'

export { itemName } from './aiNames.js'

// a draft of «Описати словами» read (T289, T392, T400): its proposals by groups, what they need, how a row reads, the folded
// draft's line. The groups go in the description's order (contract §8); then the operations on what the game has — changes
// and removals, each confirmed apart; then the phrases not laid on it: a change the helper cannot make, a plan, one it could not lay
export const GROUPS = [
  { key: 'field', ...HEADS.field }, { key: 'entity', ...HEADS.entities }, { key: 'rule', ...HEADS.rules },
  { key: 'window', ...HEADS.windows }, { key: 'level', ...HEADS.levels },
  { key: 'claim', icon: '🃏', title: 'Картки', zone: '' },
  { key: 'edit', icon: '✏️', title: 'Зміни', zone: '', color: 'var(--act-edit)', note: 'кожну підтверджуєш окремо — у «Додати все» вони не входять' },
  { key: 'drop', icon: '🗑️', title: 'Видалення', zone: '', color: 'var(--act-del)',
    note: 'кожне підтверджуєш окремо, у «Додати все» вони не входять; видалене назад не повернути' },
  { key: 'change', icon: '🛠️', title: 'Зроби сам', zone: '', note: 'цього помічник сам не змінить — це за тобою' },
  { key: 'plan', icon: '💭', title: 'Плани', zone: '', note: 'у гру не піде — додаси, коли зробиш' },
  { key: 'unknown', icon: '❓', title: 'Не розпізнано', zone: '' },
]
const LOOSE = { change: 'change', plan: 'plan' }
export const groupOf = (it) => (it.group === 'op' ? (it.data.act === 'remove' ? 'drop' : 'edit') : it.group === 'unknown' ? LOOSE[it.data?.kind] || 'unknown' : it.group)

// what comes along with a proposal and is not in the game yet; a rejected one stops it (T289 §4). An operation goes alone:
// what it needs is added first. «Додати все» never takes an operation
export const needsOf = (d, it) => (it.needs || []).map((k) => d.items.find((x) => x.key === k))
  .filter((x) => x && (x.state === 'open' || x.state === 'rejected'))
export const blocked = (d, it) => needsOf(d, it).some((x) => x.state === 'rejected')
export const addable = (d, it) => it.state === 'open' && it.group !== 'unknown' && it.group !== 'op' && !blocked(d, it)
// the open rows that need this one; every row still waiting a decision («Відхилити решту»)
export const dependentsOf = (d, it) => d.items.filter((x) => x.state === 'open' && x.group !== 'unknown' && (x.needs || []).includes(it.key))
export const waitingKeys = (d) => d.items.filter((x) => x.state === 'open' && x.group !== 'unknown').map((x) => x.key)

// added, then deleted on the page (T400 I): what it made is gone from the game. A game with nothing at all is taken for one
// still loading. One that extends a thing of the game (`on`) and an operation are not asked
const LISTS = { p: 'parts', r: 'rules', c: 'claims' }
function missing(ed, it) {
  const m = /^([prc])-(.+)$/.exec(it.made || '')
  if (!m || !ed || it.group === 'op' || it.on || !(ed.parts.length || ed.rules.length || ed.claims.length)) return false
  return !ed[LISTS[m[1]]].some((x) => String(x.id) === m[2])
}
// how a row reads (T400 B): new · ask (a doubt) · edit · del (an operation) · stuck (needs a rejected one) · added · gone ·
// removed (a removal applied) · no (rejected) · has (in the game already)
export function lookOf(d, it, ed) {
  if (it.state === 'rejected') return 'no'
  if (it.state === 'exists') return 'has'
  if (it.state === 'added') return it.group === 'op' && it.data.act === 'remove' ? 'removed' : missing(ed, it) ? 'gone' : 'added'
  if (blocked(d, it)) return 'stuck'
  if (it.group === 'op') return it.data.act === 'remove' ? 'del' : 'edit'
  return it.group === 'unknown' || it.like ? 'ask' : 'new'
}

// a draft before T392 has no stage: its proposals are made; one whose first call failed has nothing to read but its error
export const stageOf = (d) => (d.error ? 'failed' : d.stage || 'done')
// what is no proposal (a change by hand, a plan, a phrase not laid) is put away, not rejected: it counts as neither.
// Operations applied are counted apart: «змінено 1 · видалено 1»
export function tally(d) {
  const n = (f) => (d.items || []).filter(f).length
  const left = (g) => (x) => x.state === 'open' && groupOf(x) === g
  const done = (g) => (x) => x.state === 'added' && groupOf(x) === g
  return {
    added: n((x) => x.state === 'added' && x.group !== 'op'), changed: n(done('edit')), removed: n(done('drop')),
    rejected: n((x) => x.state === 'rejected' && x.group !== 'unknown'), exists: n((x) => x.state === 'exists'),
    away: n((x) => x.state === 'rejected' && x.group === 'unknown'),
    open: n((x) => x.state === 'open' && x.group !== 'unknown'), unknown: n(left('unknown')), change: n(left('change')), plan: n(left('plan')),
  }
}
// the folded draft's line
export function summaryOf(d) {
  const stage = stageOf(d), q = d.questions?.length || 0
  if (stage === 'failed') return 'не вдалося розібрати — запит не зараховано'
  if (stage === 'dropped') return 'конспект закрито без карток'
  if (stage === 'outline') return `конспект чекає на тебе${q ? ` · питань ${q}` : ''}`
  const n = d.items.length, c = tally(d)
  if (!n) return 'нового не знайшов'  // a repeat of what the game has: the folded line must say it, nobody opens «0 пропозицій»
  const parts = [[c.added, 'додано'], [c.changed, 'змінено'], [c.removed, 'видалено'], [c.rejected, 'відхилено'], [c.exists, 'уже є'],
    [c.change, 'зробиш сам'], [c.plan, 'у планах'], [c.unknown, 'не розпізнано'], [c.away, 'прибрано'], [c.open, plural(c.open, 'чекає', 'чекають', 'чекають')]]
  const said = parts.filter(([k]) => k).map(([k, w]) => `${k} ${w}`).join(' · ')
  return `${n} ${plural(n, 'пропозиція', 'пропозиції', 'пропозицій')}${said ? `: ${said}` : ''}`
}
