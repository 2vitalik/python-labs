import { remember } from './back.js'
import { iconHtml } from './iconHtml.js'

// hash targets inside guide text: scroll, open enclosing <details>, flash the section for a moment
const HEADING = /^H[1-6]$/
export const reduced = () => matchMedia('(prefers-reduced-motion: reduce)').matches
let timer

// the band of the window nothing sticks over: under the menu (--nav-h, px) and a page's stuck heading (--stick-h, rem)
function band() {
  const css = getComputedStyle(document.documentElement)
  const px = (v) => (parseFloat(v) || 0) * (v.trim().endsWith('rem') ? parseFloat(css.fontSize) : 1)
  return px(css.getPropertyValue('--nav-h')) + px(css.getPropertyValue('--stick-h'))
}
// a thing just added (T296 §9): the page moves only when it is out of sight, and only as far as it takes
function reveal(el) {
  const r = el.getBoundingClientRect(), top = band()
  if (r.top >= top && r.bottom <= innerHeight) return
  const by = r.top < top || r.height > innerHeight - top ? r.top - top - 8 : r.bottom - innerHeight + 8
  scrollBy({ top: by, behavior: reduced() ? 'auto' : 'smooth' })
}

let hushed = ''  // just reached by goQuiet: the address's new hash (App.vue's watcher) neither scrolls nor flashes it

// `near` — the reader is already here (they have just added it): no jump to the top, the flash says where it is
export function flash(id, { near = false } = {}) {
  if (id && id === hushed) return true
  const el = id && document.getElementById(id)
  if (!el) return false
  for (let d = el.closest('details'); d; d = d.parentElement?.closest('details')) d.open = true
  const block = el.closest('li') || el.closest('h1, h2, h3, h4, p, tr') || el
  const targets = [block]
  const heading = HEADING.test(block.tagName)
  if (heading) {  // a heading lights up with its section: up to the next heading of the same or higher level
    for (let n = block.nextElementSibling; n && !(HEADING.test(n.tagName) && n.tagName <= block.tagName); n = n.nextElementSibling) targets.push(n)
  }
  // a line or two is easy to miss at the top edge (T400): it comes to the middle of the free band, where the eye already is
  const small = !heading && block.offsetHeight < 80
  if (near) reveal(block)
  else go(block, small)
  if (el.closest('.noflash')) return true  // catalog zones, the /method contents box: scroll only, the colour would cover a whole block
  light(targets, small)
  return true
}
function go(block, small) {
  const r = block.getBoundingClientRect(), top = band()
  const to = Math.min(document.documentElement.scrollHeight - innerHeight, Math.max(0, scrollY + r.top - (small ? (top + innerHeight - r.height) / 2 : top)))
  if (Math.abs(to - scrollY) > innerHeight / 2) remember()  // «↩ Назад»: the reader leaves a place they may want back
  // a target screens away is reached at once: a smooth ride over a long text takes seconds
  const far = Math.abs(r.top) > 2 * innerHeight
  block.scrollIntoView({ block: small ? 'center' : 'start', behavior: far ? 'instant' : reduced() ? 'auto' : 'smooth' })  // 'auto' obeys Bootstrap's smooth
}
// the yellow ground for a moment; `small` — longer, with a ring that pulses (style.css)
export function light(targets, small = false) {
  const names = small ? ['flash', 'flash-small'] : ['flash']
  clearTimeout(timer)
  document.querySelectorAll('.flash').forEach((t) => t.classList.remove('flash', 'flash-small'))
  void targets[0].offsetWidth  // restart the animation when the same target is hit twice
  targets.forEach((t) => t.classList.add(...names))
  timer = setTimeout(() => targets.forEach((t) => t.classList.remove(...names)), small ? 3500 : 2500)
}

export const toTop = () => window.scrollTo({ top: 0, behavior: reduced() ? 'auto' : 'smooth' })

// a stuck row's click (TocBar): at once to the heading, its top `top` px down the window, no flash; the address takes the anchor
export function goQuiet(id, top, router) {
  const el = document.getElementById(id)
  if (!el) return
  window.scrollTo({ top: scrollY + el.getBoundingClientRect().top - top, behavior: 'instant' })
  const { query, hash } = router.currentRoute.value
  if (hash === `#${id}`) return
  hushed = id
  router.replace({ query, hash: `#${id}` }).finally(() => setTimeout(() => (hushed = '')))
}

export async function copyLink(a) {
  const url = location.origin + location.pathname + a.getAttribute('href')
  try { await navigator.clipboard.writeText(url) } catch { return }
  a.innerHTML = iconHtml('check')
  setTimeout(() => (a.innerHTML = iconHtml('link')), 1500)
}

// clicks inside rendered markdown: the link icon copies, #hash scrolls+flashes, site links go through the router
export function guideClick(e, router) {
  const a = e.target.closest('a')
  if (!a || e.metaKey || e.ctrlKey || a.target === '_blank') return
  const href = a.getAttribute('href') || ''
  const query = router.currentRoute.value.query  // a hash-only location would drop the catalog's ?filters
  if (a.classList.contains('link')) {
    e.preventDefault()
    router.replace({ query, hash: href })
    copyLink(a)
  } else if (href.startsWith('#')) {
    e.preventDefault()
    router.push({ query, hash: href })
    flash(href.slice(1))
  } else if (href.startsWith('/')) {
    e.preventDefault()
    router.push(href)
  }
}
