import { needsOf } from './aiItems.js'
import { asked, needsWhy } from './asked.js'
import { roleOf, statOf, taskIndex, vocab } from './catalog.js'
import { FEATURE, homeOf } from './features.js'

// what a proposal of «Описати словами» brings beside the thing itself (T386): the features of the game page it lands in,
// counted as featureData.js counts them once it is there, and the cards «за запитом» among what it claims
export const infoOf = (ed) => (slug) => ed?.info(slug) || taskIndex.value[slug]
const slugOf = (c) => (typeof c === 'string' ? c : c?.slug)
const same = (a, b) => String(a || '').toLowerCase() === String(b || '').toLowerCase()
// what adding really brings to the game. One that extends a thing of the game (`on`, T392) carries only what is new — its
// stats, states, menu items, cards count — but the type stays the game's. A thing the game has by another way (an older
// draft, or added since) takes only the proposal's cards (templates.pour)
const own = (item, parts = []) => (item.on ? { ...item, data: { ...item.data, role: undefined, task: undefined } }
  : parts.some((p) => p.kind === item.group && same(p.title, item.data?.title)) ? { ...item, data: { claims: item.data.claims } } : item)

export function opensOf(item, info, parts) {
  const { group: g, data: d = {} } = own(item, parts)
  const card = g === 'claim' && info(slugOf(d))
  return [
    g === 'entity' && (d.stats?.length || d.states?.length) && 'stats',
    g === 'entity' && d.claims?.length && 'mechanics',
    g === 'window' && d.claims?.length && 'elements',
    g === 'field' && 'field',
    g === 'level' && 'levels',
    card && homeOf(card),
  ].filter(Boolean)
}

// the field's options a field or a level names → their cards of kind fieldopt, `key:value` (auto_claims.wanted)
const optCards = (d) => vocab.value.field.flatMap((s) => [].concat(d[s.key] ?? []).map((v) => s.options?.[v === true ? 'on' : v]?.slug))

// `cards` — claimed by hand, they ask the student's sentence (the proposal's words become it); `auto` — what the form
// claims by itself ({t, word}), no sentence, only the coin waits
export function askedOf(item, info, parts) {
  const { group: g, data: d = {} } = own(item, parts)
  const cards = (g === 'claim' ? [d] : d.claims || []).map((c) => info(slugOf(c))).filter((t) => t && needsWhy(t))
  const auto = [
    [g === 'entity' && roleOf(d.role).slug, 'тип'],
    ...(g === 'entity' ? d.stats || [] : []).map((s) => [statOf(s.key)?.slug, 'параметр']),
    [g === 'window' && d.task, 'тип вікна'],
    ...(g === 'field' || g === 'level' ? optCards(d) : []).map((slug) => [slug, 'поле']),
  ].map(([slug, word]) => ({ t: slug && info(slug), word })).filter((x) => x.t && asked(x.t))
  return { cards, auto }
}

// what adding it opens: `fresh` — not on the page now, `shut` — closed by the teacher, for it or for what comes along
export function placesOf(ed, draft, item) {
  const info = infoOf(ed)
  const ids = (list) => [...new Set(list.flatMap((x) => opensOf(x, info, ed.parts)))]
  return { fresh: ids([item]).filter((id) => !ed.has(id) && ed.offers(id)),
    shut: ids([item, ...needsOf(draft, item)]).filter((id) => !ed.offers(id)) }
}
export const shutOf = (ed, draft, item) => placesOf(ed, draft, item).shut.length > 0

const OPENS = 'Можливість зʼявиться на сторінці гри разом із цим і лишиться, доки в ній щось є: вимкнути можна лише порожню'
const quoted = (names) => names.map((x) => `«${x}»`).join(', ')
const feature = (id) => FEATURE[id]?.title || id

// the quiet lines under an open proposal: {text, title?, warn?}
export function notesOf(ed, draft, item) {
  const { fresh, shut } = placesOf(ed, draft, item)
  const { cards, auto } = askedOf(item, infoOf(ed), ed.parts)
  const n = (list, one, many) => (list.length > 1 ? many : one)
  return [
    fresh.length && { text: `＋ відкриє на сторінці: ${quoted(fresh.map(feature))}`, title: OPENS },
    shut.length && { warn: true,
      text: `${n(shut, 'можливість', 'можливості')} ${quoted(shut.map(feature))} ще ${n(shut, 'готується', 'готуються')} — додати поки не можна` },
    cards.length && { text: `за запитом: ${quoted(cards.map((t) => t.title))} — ${n(cards, 'стане', 'стануть')} в гру одразу, `
      + `${n(cards, 'монетка одразу в орієнтирі, зарахує викладач', 'монетки одразу в орієнтирі, зарахує викладач')}${item.quote ? '; пояснення для нього — твої слова нижче' : ''}` },
    auto.length && { text: `за запитом: ${auto.map((x) => `${x.word} «${x.t.title}»`).join(', ')} — `
      + `${n(auto, 'монетка чекає', 'монетки чекають')} слова викладача` },
  ].filter(Boolean)
}
