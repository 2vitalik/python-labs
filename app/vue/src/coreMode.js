import { reactive } from 'vue'

import { asked } from './asked.js'
import { kidsOf } from './catalog.js'

// «Основа · За запитом · Усі» on the catalog (T319, T386), `show`: `core` — the cards «за запитом» wait behind a dashed row at
// the end of their subcategory or family, a click there shows them in place; `asked` — those cards alone; `all` — every card.
// The state `{ show, more }` — /tasks's own, the reader's choice remembered; a window over a game (T318) keeps one in its filter.
// `more` — the scopes opened by their row, while the page lives
const KEY = 'tasks-all'
const page = reactive({ show: { 1: 'all', asked: 'asked', all: 'all' }[localStorage.getItem(KEY)] || 'core', more: {} })  // '1' — «Усі» before T386
export const stateOf = (local) => local || page
export const showRemembered = () => page.show

export function setShow(s, show) {
  s.show = show
  if (s === page) localStorage.setItem(KEY, show)
}
export const isMore = (s, key) => !!s.more?.[key]
export const toggleMore = (s, key) => { s.more = { ...s.more, [key]: !s.more?.[key] } }

// under «За запитом» a card is there when it or one of its variants is «за запитом»; a family holds only those variants
export const askedKids = (t) => (kidsOf.value[t.slug] || []).filter(asked)
export const withAsked = (t) => asked(t) || askedKids(t).length > 0
