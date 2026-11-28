import { plural } from '@core/plural.js'
import { mentions } from './rules.js'

// what goes with an entity when it is deleted (T413 Q3, T423): the rules that name it and every claim on it or on them;
// the accepted ones said aloud — the deletion takes the teacher's word and its coins with it
export function goneWith(ed, part) {
  const rules = ed.rules.filter((r) => mentions(r, part.id)), ids = new Set(rules.map((r) => r.id))
  const claims = ed.claims.filter((c) => c.part === part.id || ids.has(c.rule))
  const ok = claims.filter((c) => c.status === 'accepted').length
  const what = [rules.length && `${rules.length} ${plural(rules.length, 'правило', 'правила', 'правил')}`,
    claims.length && `${claims.length} ${plural(claims.length, 'заявка', 'заявки', 'заявок')}`].filter(Boolean)
  if (!what.length) return ''
  return `З нею зникнуть ${what.join(' і ')}` + (ok ? `, з них зараховано ${ok} — разом із монетками` : '')
}
