// Smoke: where a key leads in the side panel of views (T510 §4) — a flat list, folders in folders, the edges — and what it
// changes there (T514).
// Run: node core/ui/tests/smoke_side_keys.mjs
import { pathToFileURL } from 'node:url'
import { resolve } from 'node:path'

const { LEGEND, changeOf, move } = await import(pathToFileURL(resolve(import.meta.dirname, '..', 'viewSideKeymap.js')).href)
const { sideKey } = await import(pathToFileURL(resolve(import.meta.dirname, '..', 'viewSideKeys.js')).href)

let n = 0, bad = 0
const eq = (name, got, want) => { n++; const a = JSON.stringify(got), b = JSON.stringify(want); if (a !== b) { bad++; console.log(`FAIL ${name}\n  got  ${a}\n  want ${b}`) } }

const v = (depth = 0) => ({ folder: false, open: false, depth })
const f = (depth = 0, open = true) => ({ folder: true, open, depth })
// a row's number — the cursor goes there; 'fold' · 'unfold' — it stays and the folder turns
const go = (items, i, key) => { const r = move(items, i, `${/^(Home|End)$/.test(key) ? '' : 'Arrow'}${key}`); return r.act ? (r.i === i ? r.act : `${r.act} but ${r.i}`) : r.i }
const all = (items, key) => items.map((_, i) => go(items, i, key))

const flat = [v(), v(), v()]
eq('flat: up and down stand at the edges', [all(flat, 'Up'), all(flat, 'Down')], [[0, 0, 1], [1, 2, 2]])
eq('flat: Home, End', [all(flat, 'Home'), all(flat, 'End')], [[0, 0, 0], [2, 2, 2]])
eq('flat: left and right lead nowhere', [all(flat, 'Left'), all(flat, 'Right')], [[0, 1, 2], [0, 1, 2]])
eq('a single row', ['Up', 'Down', 'Left', 'Right', 'Home', 'End'].map((k) => go([v()], 0, k)), [0, 0, 0, 0, 0, 0])

// 0 a view · 1 A [ 2 a view · 3 B [ 4 a view ] · 5 C, shut ] · 6 D, shut · 7 E, open and empty · 8 G, open and empty
const deep = [v(), f(), v(1), f(1), v(2), f(1, false), f(0, false), f(), f()]
eq('deep: down goes row by row, folders too', all(deep, 'Down'), [1, 2, 3, 4, 5, 6, 7, 8, 8])
eq('deep: up — the same back', all(deep, 'Up'), [0, 0, 1, 2, 3, 4, 5, 6, 7])
eq('deep: right unfolds a shut one, enters an open one, stays on a view and an empty one', all(deep, 'Right'), [0, 2, 2, 4, 4, 'unfold', 'unfold', 7, 8])
eq('deep: left folds an open one, else goes to the folder over it', all(deep, 'Left'), [0, 'fold', 1, 'fold', 3, 1, 6, 'fold', 'fold'])
eq('an empty open folder before one beside it', go([f(), f(), v(1)], 0, 'Right'), 0)
eq('a shut folder inside goes to its own parent, not to the folder beside it', go([f(), f(1), v(2), f(1, false)], 3, 'Left'), 0)

// what a key changes: with Ctrl or with ⌥ — the same, with both, with ⌘ or Shift — not the panel's
const ARROWS = ['ArrowUp', 'ArrowDown', 'ArrowLeft', 'ArrowRight']
const NONE = [null, null, null, null]
const press = (key, mods = {}, row = 'view', seeking = false) => changeOf({ key, code: key, ctrlKey: false, altKey: false, metaKey: false, shiftKey: false, ...mods }, row, seeking)
const arrows = (...rest) => ARROWS.map((k) => press(k, ...rest))
const ctrl = { ctrlKey: true }, alt = { altKey: true }
const PLACES = ['up', 'down', 'out', 'into']
for (const row of ['view', 'folder']) {
  eq(`${row}: an arrow with Ctrl, with Alt`, [arrows(ctrl, row), arrows(alt, row)], [PLACES, PLACES])
  eq(`${row}: a bare arrow, with both, with Meta, with Shift`, [{}, { ...ctrl, ...alt }, { metaKey: true }, { ...ctrl, metaKey: true }, { ...alt, shiftKey: true }].map((m) => arrows(m, row)), [NONE, NONE, NONE, NONE, NONE])
  eq(`${row}: a search — no order there, the folders are`, [arrows(ctrl, row, true), arrows(alt, row, true)], [['', '', 'out', 'into'], ['', '', 'out', 'into']])
  eq(`${row}: Enter with Ctrl is a new tab, not a change`, press('Enter', ctrl, row), null)
}
eq('off the rows an arrow with Ctrl is nobody’s', arrows(ctrl, ''), NONE)
const typed = (key, code, row, seeking, mods) => press(key, { code, ...mods }, row, seeking)
eq('N, on any layout and any place', [typed('n', 'KeyN', 'view'), typed('т', 'KeyN', 'folder'), typed('n', 'KeyN', '')], ['new', 'new', 'new'])
eq('N in a search is silent', typed('n', 'KeyN', 'view', true), '')
eq('R and F2 name a folder, not a view', [typed('к', 'KeyR', 'folder'), typed('F2', 'F2', 'folder'), typed('r', 'KeyR', 'view'), typed('F2', 'F2', 'view')], ['name', 'name', null, null])
eq('N and R with a modifier are the browser’s', [ctrl, alt, { metaKey: true }, { shiftKey: true }].flatMap((m) => [typed('n', 'KeyN', 'folder', false, m), typed('r', 'KeyR', 'folder', false, m)]), [...NONE, ...NONE])
eq('the legend breaks between the keys only', LEGEND.split(' · ').every((s) => !s.includes(' ')), true)

// the whole way of a key, on a row made of what the module asks of it
const rowEl = (data, cls) => {
  const el = { dataset: data, offsetParent: {}, matches: (s) => s === cls, closest: (s) => (s.includes('.vs-row') ? { querySelector: () => el } : null), getAttribute: () => null, focus() {}, scrollIntoView() {} }
  return el
}
function sent(target, key, mods = {}, seeking = false) {
  const out = []
  const e = { target, currentTarget: { querySelectorAll: () => [target] }, key, code: key, repeat: false, ...mods, preventDefault: () => out.push('taken'), stopPropagation() {} }
  sideKey(e, { value: '' }, seeking, (act, id, repeat) => out.push(`${act} ${id}${repeat ? ' held' : ''}`))
  return out
}
const view = rowEl({ view: 'late' }, '.vs-open'), folder = rowEl({ folder: 'A / B' }, '.vs-head'), field = { ...rowEl({}, 'input'), type: 'search', closest: () => null }
eq('a key tells what it is about', [sent(view, 'ArrowUp', alt), sent(folder, 'ArrowLeft', { ...ctrl, repeat: true })], [['up view:late', 'taken'], ['out folder:A / B held', 'taken']])
eq('a silent key is taken all the same', sent(view, 'ArrowDown', alt, true), ['taken'])
eq('in the search field the letters and the words are its own', [sent(field, 'n', { code: 'KeyN' }), sent(field, 'ArrowLeft', alt), sent(field, 'r', { code: 'KeyR' })], [[], [], []])

console.log(bad ? `${bad} of ${n} failed` : `ok ${n}/${n}`)
process.exit(bad ? 1 : 0)
