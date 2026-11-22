import { shallowReactive } from 'vue'

import { peek } from './peek.js'
import { tocItems } from './toc.js'

// «↩ Назад» (T400): an in-page jump that moved the page far remembers where the reader was, and JumpBack.vue offers the
// way back. Only a jump the reader's own press started on this very page counts: a page opened on a #hash, a link from
// another page, a jump of the page's own — none has a place to go back to
export const origins = shallowReactive([])  // { path, y, el, top, label, away }, the latest last
let hit = null  // the reader's last press: { el, path, t }

// a press inside a floating card stands for the mention the card hangs at: the card is gone once the page moves
function mention() {
  const at = peek.cards[0]?.at
  if (!at) return null
  const x = at.left - scrollX + at.width / 2, y = at.top - scrollY + at.height / 2
  return document.elementsFromPoint(x, y).find((n) => !n.closest('.peek-card') && n !== document.body && n !== document.documentElement)
}
function grab(e) {
  if (e.type === 'keydown' && e.key !== 'Enter' && e.key !== ' ') return
  const el = e.target instanceof Element ? e.target : null
  if (!el || el.closest('.jump-back')) return (hit = null)
  hit = { el: (el.closest('.peek-card') && mention()) || el, path: location.pathname, t: Date.now() }
}
if (typeof document !== 'undefined') {
  document.addEventListener('pointerdown', grab, true)
  document.addEventListener('keydown', grab, true)
}

// what to call the place: a `data-back` of its own, the heading at the top of its card, the nearest place of the page's
// contents around it, else its section's heading
const HEAD = 'h1, h2, h3, h4, h5, h6, .card-header, .card-title, .fw-semibold'
const words = (s) => s.split('(')[0].replace(/[\p{Extended_Pictographic}\uFE0F\u200D]/gu, '').replace(/\s+/g, ' ').trim()
function listed(el) {
  for (let n = el.closest('[id]'); n; n = n.parentElement?.closest('[id]')) {
    const h = tocItems.value.find((x) => x.id === n.id)
    if (h) return h.text
  }
}
function labelOf(el) {
  if (!el) return ''
  const own = el.closest('[data-back]')?.dataset.back
  if (own) return own
  const card = el.closest('.card'), top = card?.getBoundingClientRect().top
  const head = [...(card?.querySelectorAll(HEAD) || [])].find((h) => h.getBoundingClientRect().top - top < 48)
  const sec = el.closest('section')?.querySelector('h1, h2, h3, h4, h5, h6')
  const t = words(head?.innerText || listed(el) || (sec && (sec.querySelector('.name') || sec).innerText) || '')
  return t && `до «${t.length > 24 ? `${t.slice(0, 23)}…` : t}»`
}

// called by flash() before the page moves far
export function remember() {
  const h = hit
  hit = null
  if (!h || h.path !== location.pathname || Date.now() - h.t > 4000) return
  const el = h.el.isConnected ? h.el : null
  origins.push({ path: h.path, y: scrollY, el, top: el?.getBoundingClientRect().top, label: labelOf(el), away: false })
  if (origins.length > 5) origins.shift()
}
// where the origin is now: the place moves with its element when something above it has grown or folded
export const placeOf = (o) => (o.el?.isConnected && o.el.getClientRects().length ? scrollY + o.el.getBoundingClientRect().top - o.top : o.y)
export const clear = () => origins.splice(0)
