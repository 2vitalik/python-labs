import { changeOf, move } from './viewSideKeymap.js'

// the keys of the side panel of views (T510 §4), with no Vue in it. The cursor is the browser's own focus on a row — a
// view's link or a folder's head; a folded folder draws nothing inside, so the rows stand in the DOM as on the screen
const KEYS = ['ArrowUp', 'ArrowDown', 'ArrowLeft', 'ArrowRight', 'Home', 'End']

export const rowsOf = (root) => [...root.querySelectorAll('.vs-open, .vs-head')]
const rowAt = (el) => el.closest('.vs-row, .vs-top')?.querySelector('.vs-open, .vs-head')  // from the pin or «⋯» — its row
function depthOf(el) {
  let n = 0
  for (let up = el.closest('.vs-in'); up; up = up.parentElement.closest('.vs-in')) n++
  return n
}
const itemOf = (el) => ({ folder: el.matches('.vs-head'), open: el.getAttribute('aria-expanded') === 'true', depth: depthOf(el) })

// what a row is about: `view:<slug>` · `folder:<path>`; and back
export const idOf = (el) => (el?.dataset.view ? `view:${el.dataset.view}` : el?.dataset.folder ? `folder:${el.dataset.folder}` : '')
export const rowOf = (root, id) => rowsOf(root).find((el) => idOf(el) === id)

export function stand(el) {
  if (el && !el.offsetParent) el = el.closest('.vside')?.querySelector('.vspane :is(input, button:not(.back, :disabled))')  // the tree is put away for a pane
  el?.focus({ preventScroll: true, focusVisible: true })  // WebKit draws no ring by itself when the last focus came from a click
  el?.scrollIntoView({ block: 'nearest' })
}
// the arrows, Home and End; from any place of the panel but a row ↓ leads to the first one
function walk(root, el, key) {
  const rows = rowsOf(root)
  const i = rows.indexOf(rowAt(el))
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
function took(e, root, q, seeking, change) {
  const el = e.target, field = el.matches('input')
  if (field && el.type !== 'search') return false  // a new folder's name is being typed
  const id = field ? '' : idOf(rowAt(el))
  const act = field ? null : changeOf(e, id.split(':')[0], seeking)
  if (act) change(act, id, e.repeat)
  if (act !== null) return true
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
let held = ''  // the key the panel took last: kept down, it is not typed into the field it has opened
// a keydown in the panel; `q` — the ref of its search, `seeking` — the list is what the search found, `change(act, id,
// repeat)` — what to do when the key changes something (viewSideEdit.js), `pane` — one is open: it has keys of its own
export function sideKey(e, q, seeking, change, pane) {
  if (e.repeat && e.code === held && e.target.matches('input')) return e.preventDefault()
  held = ''
  if (pane || !took(e, e.currentTarget, q, seeking, change)) return
  held = e.code
  e.preventDefault()
  e.stopPropagation()  // Esc here must not let the picked rows of the table go (TableSel.vue)
}
