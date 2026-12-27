// Smoke: where a key leads in the side panel of views (T510 §4) — a flat list, folders in folders, the edges.
// Run: node core/ui/tests/smoke_side_keys.mjs
import { pathToFileURL } from 'node:url'
import { resolve } from 'node:path'

const { move } = await import(pathToFileURL(resolve(import.meta.dirname, '..', 'viewSideKeys.js')).href)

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

console.log(bad ? `${bad} of ${n} failed` : `ok ${n}/${n}`)
process.exit(bad ? 1 : 0)
