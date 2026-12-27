// the keys of the side panel of views (T510 §4), with no Vue in it. The cursor is the browser's own focus on a row — a
// view's link or a folder's head; a folded folder draws nothing inside, so the rows stand in the DOM as on the screen
const NEW_TAB = /Mac|iPhone|iPad/.test(globalThis.navigator?.platform) ? '⌘Enter' : 'Ctrl+Enter'
export const LEGEND = ['↑ ↓ рядки', '← → папка', 'Enter відкрити', `${NEW_TAB} у новій вкладці`, '/ пошук', 'Esc вийти', 'V сховати']
  .map((s) => s.replaceAll(' ', '\u00a0')).join(' · ')  // a line breaks between the keys, not inside one
const KEYS = ['ArrowUp', 'ArrowDown', 'ArrowLeft', 'ArrowRight', 'Home', 'End']

// where a key leads from the row `i` of `items` — [{ folder, open, depth }]: { i, act }, `act` — 'fold' · 'unfold' · ''
export function move(items, i, key) {
  const { folder, open, depth } = items[i]
  const to = (j) => ({ i: Math.max(0, Math.min(j, items.length - 1)), act: '' })
  if (key === 'Home') return to(0)
  if (key === 'End') return to(items.length - 1)
  if (key === 'ArrowUp') return to(i - 1)
  if (key === 'ArrowDown') return to(i + 1)
  if (key === 'ArrowRight') {
    if (folder && !open) return { i, act: 'unfold' }
    return to(folder && items[i + 1]?.depth > depth ? i + 1 : i)
  }
  if (folder && open) return { i, act: 'fold' }
  const up = items.findLastIndex((x, j) => j < i && x.folder && x.depth < depth)
  return to(up < 0 ? i : up)
}

export const rowsOf = (root) => [...root.querySelectorAll('.vs-open, .vs-head')]
function depthOf(el) {
  let n = 0
  for (let up = el.closest('.vs-in'); up; up = up.parentElement.closest('.vs-in')) n++
  return n
}
const itemOf = (el) => ({ folder: el.matches('.vs-head'), open: el.getAttribute('aria-expanded') === 'true', depth: depthOf(el) })

export function stand(el) {
  el?.focus({ preventScroll: true, focusVisible: true })  // WebKit draws no ring by itself when the last focus came from a click
  el?.scrollIntoView({ block: 'nearest' })
}
// the arrows, Home and End; from the pin they go as from its row, from any other place of the panel ↓ leads to the first row
function walk(root, el, key) {
  const rows = rowsOf(root)
  const i = rows.indexOf(el.closest('.vs-row')?.querySelector('.vs-open') || el)
  if (i < 0) {
    if (key === 'ArrowDown') stand(rows[0])
    return key === 'ArrowDown'
  }
  if (!KEYS.includes(key)) return false
  const { i: j, act } = move(rows.map(itemOf), i, key)
  if (act) rows[i].click()  // a head folds itself
  else stand(rows[j])
  return true
}

// true — the key was the panel's
function took(e, root, q, seeking) {
  const el = e.target, field = el.matches('input')
  if (e.altKey) return false
  if (e.key === 'Enter' && (e.metaKey || e.ctrlKey || e.shiftKey)) {
    if (!el.matches('.vs-open')) return false
    window.open(el.href, '_blank')  // by hand: what a browser does with these on a link differs
    return true
  }
  if (e.metaKey || e.ctrlKey) return false
  if (e.key === 'Escape') {
    if (field && q.value) q.value = ''
    else el.blur()
    return true
  }
  if (!field && (e.key === '/' || e.code === 'Slash')) {
    root.querySelector('input').focus()
    return true
  }
  if (e.shiftKey) return false
  if (field && e.key === 'Enter' && seeking) {
    const rows = rowsOf(root), word = q.value.trim().toLowerCase()
    const named = rows.find((r) => r.textContent.toLowerCase().includes(word))  // a view named so, before one that only tells of it
    const row = named || rows[0]
    row?.click()
    return true
  }
  return walk(root, el, e.key)
}
// a keydown in the panel; `q` — the ref of its search, `seeking` — the list is what the search found
export function sideKey(e, q, seeking) {
  if (!took(e, e.currentTarget, q, seeking)) return
  e.preventDefault()
  e.stopPropagation()  // Esc here must not let the picked rows of the table go (TableSel.vue)
}
