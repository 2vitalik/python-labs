import { plural } from '@core/plural.js'
import { HEADS } from './sections.js'

// a draft of «Описати словами» read (T289, T392): its proposals by groups, what they need, the folded draft's line.
// The groups go in the description's order (contract §8); then the phrases not laid on it, each kind under its own
// heading: a change of what the game has (the helper never changes or deletes), a plan, one it could not lay
export const GROUPS = [
  { key: 'field', ...HEADS.field }, { key: 'entity', ...HEADS.entities }, { key: 'rule', ...HEADS.rules },
  { key: 'window', ...HEADS.windows }, { key: 'level', ...HEADS.levels },
  { key: 'claim', icon: '🃏', title: 'Картки', zone: '' },
  { key: 'change', icon: '🛠️', title: 'Зроби сам', zone: '', note: 'помічник нічого не змінює й не видаляє — це за тобою' },
  { key: 'plan', icon: '💭', title: 'Плани', zone: '', note: 'у гру не піде — додаси, коли зробиш' },
  { key: 'unknown', icon: '❓', title: 'Не розпізнано', zone: '' },
]
const LOOSE = { change: 'change', plan: 'plan' }
export const groupOf = (it) => (it.group === 'unknown' ? LOOSE[it.data?.kind] || 'unknown' : it.group)
const NOUN = { entity: 'сутність', window: 'вікно', level: 'рівень', rule: 'правило', field: 'поле', claim: 'картка' }
export const itemName = (it) => `${NOUN[it.group] || ''} «${it.data?.title || it.data?.slug || it.data || ''}»`

// what comes along with a proposal and is not in the game yet; a rejected one stops it (T289 §4: the rule greys)
export const needsOf = (d, it) => (it.needs || []).map((k) => d.items.find((x) => x.key === k))
  .filter((x) => x && (x.state === 'open' || x.state === 'rejected'))
export const blocked = (d, it) => needsOf(d, it).some((x) => x.state === 'rejected')
export const addable = (d, it) => it.state === 'open' && it.group !== 'unknown' && !blocked(d, it)

// a draft before T392 has no stage: its proposals are made; one whose first call failed has nothing to read but its error
export const stageOf = (d) => (d.error ? 'failed' : d.stage || 'done')
// what is no proposal (a change, a plan, a phrase not laid) is put away, not rejected: it counts as neither
export function tally(d) {
  const n = (f) => (d.items || []).filter(f).length
  const left = (g) => (x) => x.state === 'open' && groupOf(x) === g
  return {
    added: n((x) => x.state === 'added'), rejected: n((x) => x.state === 'rejected' && x.group !== 'unknown'), exists: n((x) => x.state === 'exists'),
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
  const parts = [[c.added, 'додано'], [c.rejected, 'відхилено'], [c.exists, 'уже є'], [c.change, 'зробиш сам'], [c.plan, 'у планах'],
    [c.unknown, 'не розпізнано'], [c.away, 'прибрано'], [c.open, 'чекають']]
  const said = parts.filter(([k]) => k).map(([k, w]) => `${k} ${w}`).join(' · ')
  return `${n} ${plural(n, 'пропозиція', 'пропозиції', 'пропозицій')}${said ? `: ${said}` : ''}`
}
