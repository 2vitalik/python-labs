// what a key means in the side panel of views (T510 §4, T514), with no Vue and no DOM in it: where the cursor goes, what
// is changed, and the line at the panel's foot that tells of them
const MAC = /Mac|iPhone|iPad/.test(globalThis.navigator?.platform)
const NEW_TAB = MAC ? '⌘Enter' : 'Ctrl+Enter', MOD = MAC ? '⌥' : 'Ctrl'  // Ctrl with an arrow is the system's own on a Mac; it works too where it is let
const line = (...keys) => keys.map((s) => s.replaceAll(' ', '\u00a0')).join(' · ')  // it breaks between the keys, not inside one
// no more than three lines at the panel's width: the rest is in ALL, under the mouse
export const LEGEND = line('↑↓←→', `Enter, ${NEW_TAB} відкрити`, '/ пошук', `${MOD} ↑↓ пересунути, ← назовні, → у папку…`, 'N нова папка', 'R назва папки', 'V сховати')
export const PANE_LEGEND = line('↑↓ рядки', 'Enter вибрати', 'Esc назад')
export const ALL = `↑ ↓ — рядки, ← → — згорнути й розгорнути папку
Enter — відкрити вид, ${NEW_TAB} — у новій вкладці
${MOD} з ↑ ↓ — пересунути вид чи папку, з ← — назовні, з → — у папку…
N — нова папка, R — назва папки
/ — пошук, Esc — вийти, V — сховати панель`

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

const PLACES = { ArrowUp: 'up', ArrowDown: 'down', ArrowLeft: 'out', ArrowRight: 'into' }
// what a key changes, the cursor on `row` — 'view' · 'folder' · '' (elsewhere in the panel); `seeking` — the list is what
// a search found: no order there, no place for a new folder. 'up' · 'down' · 'out' · 'into' · 'new' · 'name'; '' — the
// key is the panel's, but there is nothing to do; null — not such a key. N and R — by their place on the keyboard
export function changeOf({ key, code, ctrlKey, altKey, metaKey, shiftKey }, row, seeking) {
  if (metaKey || shiftKey || (ctrlKey && altKey)) return null
  if (ctrlKey || altKey) {
    const act = row && PLACES[key]
    return act ? (seeking && (act === 'up' || act === 'down') ? '' : act) : null
  }
  if (code === 'KeyN') return seeking ? '' : 'new'
  return row === 'folder' && (code === 'KeyR' || key === 'F2') ? 'name' : null
}
