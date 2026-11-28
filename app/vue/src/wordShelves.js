import { search, words } from '@core/pick.js'

// the sections of the rule word picker (T419): without a query — «з твоїх правил» (the game's words beyond the core in this
// slot), the core by groups, the rest behind «ще N»; «усі слова» — every offered word by groups, the core first in each;
// a query — every offered word, the best first, each saying why it matched. A word put off (`off`) is offered only as the
// line's current value; an API without the shelves (no `core` nor `off` anywhere) shows every word at once
const SLOT = { triggers: (r) => [r.when], conditions: (r) => r.cond || [], effects: (r) => r.then || [] }
export const usedIn = (rules, dic) => new Set((rules || []).flatMap(SLOT[dic]).map((it) => it?.kind).filter(Boolean))

function byGroup(items) {
  const out = []
  for (const it of items) {
    let g = out.find((s) => s.title === it.group)
    if (!g) out.push((g = { title: it.group, items: [] }))
    g.items.push(it)
  }
  for (const g of out) g.items.sort((a, b) => !a.core - !b.core)
  return out
}

export function shelves(items, { value, used, all, q }) {
  const shelved = items.some((it) => it.core !== undefined || it.off)
  const offered = items.filter((it) => !it.off || it.key === value).map((it) => ({ ...it, core: !shelved || !!it.core }))
  const qs = words(q)
  const base = { qs, shelved, total: offered.length, more: 0 }
  if (qs.length) {
    const rows = offered.map((it) => ({ ...it, desc: [it.hint, it.eg, it.desc].filter(Boolean).join(' · ') }))
    return { ...base, list: [{ title: '', items: search(rows, qs) }] }
  }
  if (all || !shelved) return { ...base, list: byGroup(offered) }
  const own = offered.filter((it) => !it.core && (used.has(it.key) || it.key === value))
  const list = byGroup(offered.filter((it) => it.core))
  if (own.length) list.unshift({ title: 'з твоїх правил', items: own })
  return { ...base, list, more: offered.filter((it) => !it.core).length - own.length }
}
