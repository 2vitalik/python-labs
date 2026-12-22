import { BRICK, isBrick, slugOf, whereOf } from './bricks.js'
import { plural } from './plural.js'
import { filterText } from './tableFilter.js'
import { NAME, canon, colOf, gone as lostName, index, labOf, sortOf, toSaved } from './tableViews.js'
import { condsOf, whereText } from './tableWhere.js'

// a view in words, and what differs between two (T315 §7–§8): both read queries as tableViews.js canon() spells them
const count = (n) => `${n} ${plural(n, 'колонка', 'колонки', 'колонок')}`
const arrow = (s) => (sortOf(s).desc ? '↓' : '↑')
const brickTitle = (all, slug) => all.bricks?.[slug]?.title || slug
// the bricks a query names among its columns, as its grouping and its sort; those of its filter are conditions, said there
const tied = (q) => [...q.parts.map((p) => p.token).filter(isBrick).map(slugOf), q.of.group, q.of.sort].filter(Boolean)
// how the ids of one query read: a column's mark, its full name — a lab named outright by its number — its filter in words
export function reader(all, lab) {
  const byKey = index(all)
  const col = (id) => colOf(id, byKey, lab || 1)
  const sign = (id) => (labOf(id) ? ` Л${labOf(id)}` : '')
  const mark = (id) => (isBrick(id) ? `${BRICK} ${brickTitle(all, slugOf(id))}` : col(id) ? col(id).short + sign(id) : lostName(id))
  return {
    mark,
    // the sign before the name: a column of the catalog says its `icon` (T470 §1), a bare one — its short while that is not the name
    name: (id) => (col(id) ? [col(id).icon ?? (col(id).short !== col(id).name ? col(id).short : ''), col(id).name].filter(Boolean).join(' ') + sign(id) : lostName(id)),
    filter: (id, spec) => (isBrick(id) ? mark(id) : col(id) ? `${mark(id)} ${filterText(col(id), spec)}` : lostName(id)),
    col,
    path: (ids) => ids.map(mark).join(' › '),
    sort: (list) => list.map((s) => `${mark(sortOf(s).id)} ${arrow(s)}`).join(', '),
    // for a chip: several levels by their icons, so that two of them do not read the same once cut
    tight: (list, sep, tail = () => '') => list.map((s) => {
      const id = sortOf(s).id
      return (list.length > 1 && col(id)?.icon ? col(id).icon + sign(id) : mark(id)) + tail(s)
    }).join(sep),
  }
}

// what a view is made of, part by part: [{ what, text }] — «лаба 2», «14 колонок», «Група › 📅», «🤖 ні», «Σ ↓»
export function describe(query, all) {
  const q = canon(query, all)
  const r = reader(all, q.lab)
  return [
    q.lab ? { what: 'lab', text: `лаба ${q.lab}` } : null,
    { what: 'cols', text: count(q.cols.filter((id) => id !== NAME).length) + (q.name ? '' : ' без «Студента»') },  // «Студент» is not counted, as before
    q.group.length ? { what: 'group', text: r.path(q.group) } : null,
    q.where.rows.length ? { what: 'filters', text: whereText(q.where, (c) => r.filter(c.id, c.spec)) } : null,
    q.sort.length ? { what: 'sort', text: r.sort(q.sort) } : null,
    tied(q).length ? { what: 'bricks', text: `${BRICK} ${tied(q).map((k) => brickTitle(all, k)).join(', ')}` } : null,
  ].filter(Boolean)
}

// from query `a` to query `b`: `brief` — a few words for one line («＋2 колонки», «сортування Σ ↓», «лаба 1 → 2»), `lines` —
// every change by name: { what, kind: add | del | chg | move, text }; `same` — nothing differs
// `near` — the lab the columns of «this lab» are named by where neither query says one
export function diff(a, b, all, near = 0) {
  const x = canon(a, all)
  const y = canon(b, all)
  const rx = reader(all, x.lab || y.lab || near)
  const ry = reader(all, y.lab || x.lab || near)
  const brief = []
  const lines = []
  const say = (what, kind, text) => lines.push({ what, kind, text })
  const turn = `${x.lab || 'найближча'} → ${y.lab || 'найближча'}`  // a lab picked is a change even where it is the nearest now
  if (x.rel && y.rel && x.lab !== y.lab) brief.push(`лаба ${turn}`) && say('Лаба', 'chg', turn)
  // a brick tied in or untied is a change even where the columns and the levels read the same
  const title = (k) => `«${brickTitle(all, k)}»`
  for (const k of tied(y).filter((k) => !tied(x).includes(k))) brief.push(`цеглинка ${title(k)}`) && say('Цеглинки', 'add', title(k))
  for (const k of tied(x).filter((k) => !tied(y).includes(k))) brief.push(`без цеглинки ${title(k)}`) && say('Цеглинки', 'del', title(k))
  // what both name alike is the same column — a family too, whatever it opens into for each; the rest go one by one
  const tokens = (q) => q.parts.map((p) => p.token)
  const both = new Set(tokens(x).filter((k) => tokens(y).includes(k)))
  const rest = (q) => [...new Set(q.parts.filter((p) => !both.has(p.token)).flatMap((p) => p.ids))]
  const seq = (q) => q.parts.flatMap((p) => (both.has(p.token) ? [p.token] : p.ids))
  const added = rest(y).filter((id) => !rest(x).includes(id))
  const gone = rest(x).filter((id) => !rest(y).includes(id))
  if (added.length) brief.push(`＋${count(added.length)}`)
  // a column deleted from the table and now out of the look: a step says it, yet the look is the same
  const dead = (q) => tokens(q).filter((k) => !k.includes(':') && !ry.col(k))
  const less = gone.length + dead(x).filter((k) => !dead(y).includes(k)).length
  if (less) brief.push(`−${count(less)}`)
  added.forEach((id) => say('Колонки', 'add', ry.name(id)))
  gone.forEach((id) => say('Колонки', 'del', rx.name(id)))
  const kept = (list, other) => list.filter((id) => other.includes(id)).join()
  if (kept(seq(x), seq(y)) !== kept(seq(y), seq(x))) brief.push('порядок колонок') && say('Колонки', 'move', 'інший порядок')
  if (x.group.join() !== y.group.join()) brief.push(y.group.length ? `групи ${ry.tight(y.group, ' › ')}` : 'без груп') && say('Групи', 'chg', `${rx.path(x.group) || 'без груп'} → ${ry.path(y.group) || 'без груп'}`)
  if (x.sort.join() !== y.sort.join()) brief.push(y.sort.length ? `сортування ${ry.tight(y.sort, ', ', (s) => ` ${arrow(s)}`)}` : 'без сортування') && say('Сортування', 'chg', `${rx.sort(x.sort) || 'без сортування'} → ${ry.sort(y.sort) || 'без сортування'}`)
  if (x.stick !== y.stick) brief.push(y.stick ? '«Студент» прилипає' : '«Студент» не прилипає') && say('Колонки', 'chg', y.stick ? '«Студент» прилипає зліва' : '«Студент» не прилипає')
  // the filter: a condition is the same when its column, its «не» and what it asks are; one column's condition changed
  // reads «було → стало»; the same conditions joined another way — one line with both
  const sig = (c) => `${c.not ? '!' : ''}${c.id}=${c.spec}`
  const word = (r) => (c) => `${c.not ? 'не ' : ''}${r.filter(c.id, c.spec)}`
  const fx = condsOf(x.where)
  const fy = condsOf(y.where)
  const lost = fx.filter((c) => !fy.some((d) => sig(d) === sig(c)))
  const came = fy.filter((c) => !fx.some((d) => sig(d) === sig(c)))
  const ids = [...new Set([...lost, ...came].map((c) => c.id))]
  for (const c of came) {
    const i = lost.findIndex((d) => d.id === c.id)
    if (i < 0) say('Фільтри', 'add', word(ry)(c))
    else say('Фільтри', 'chg', `${word(rx)(lost.splice(i, 1)[0])} → ${word(ry)(c)}`)
  }
  lost.forEach((c) => say('Фільтри', 'del', word(rx)(c)))
  // a brick among the conditions is said as the others are — tied in, untied; what an untied one leaves in its place is no news
  const [bx, by] = [fx, fy].map((list) => list.map((c) => c.id).filter(isBrick))
  const tiedIn = by.filter((k) => !bx.includes(k))
  const untied = bx.filter((k) => !by.includes(k))
  tiedIn.forEach((k) => brief.push(`цеглинка ${title(slugOf(k))}`))
  untied.forEach((k) => brief.push(`без цеглинки ${title(slugOf(k))}`))
  const left = untied.flatMap((k) => condsOf(whereOf(all.bricks?.[slugOf(k)])).map((c) => c.id))
  const plain = ids.filter((id) => ![...tiedIn, ...untied, ...left].includes(id))
  const asks = came.filter((c) => c.id === plain[0])
  if (plain.length > 1) brief.push(`фільтри (${plain.length})`)
  else if (plain.length) brief.push(asks.length === 1 ? `фільтр ${word(ry)(asks[0])}` : asks.length ? `фільтр ${ry.mark(plain[0])}` : `без фільтра ${ry.mark(plain[0])}`)
  const mode = (w) => (w.any ? 'будь-яка з умов' : 'усі умови')
  const shape = (w) => JSON.stringify([w.any && condsOf(w).length > 1, w.rows.map((r) => r.map(sig))])
  if (x.where.any !== y.where.any && fx.length > 1 && fy.length > 1) brief.push(mode(y.where)) && say('Фільтри', 'chg', `${mode(x.where)} → ${mode(y.where)}`)
  else if (!ids.length && shape(x.where) !== shape(y.where)) {
    brief.push('умови фільтра згруповано інакше')
    say('Фільтри', 'chg', `${whereText(x.where, (c) => rx.filter(c.id, c.spec))} → ${whereText(y.where, (c) => ry.filter(c.id, c.spec))}`)
  }
  return { brief, lines, same: !lines.length }
}
// is what is on screen — as it is said: a lab nobody picked is none — another look than the view keeps
export const changed = (state, query, all) => !diff(query, toSaved(state), all).same
