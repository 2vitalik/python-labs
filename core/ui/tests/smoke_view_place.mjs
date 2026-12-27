// Smoke: where a view or a folder comes to stand among the others (T514) — a step within its folder, the last place in
// another one, out beside the folder that held it, a namesake.
// Run: node core/ui/tests/smoke_view_place.mjs
import { pathToFileURL } from 'node:url'
import { resolve } from 'node:path'

const load = (file) => import(pathToFileURL(resolve(import.meta.dirname, '..', file)).href)
const { after, clash, lastIn, swapped } = await load('viewPlace.js')
const { paths, tree } = await load('viewTree.js')

let n = 0, bad = 0
const eq = (name, got, want) => { n++; const a = JSON.stringify(got), b = JSON.stringify(want); if (a !== b) { bad++; console.log(`FAIL ${name}\n  got  ${a}\n  want ${b}`) } }
const say = (order) => order && order.join(' ')

// two folders mixed in one order, as the tabs have it; r1 and r2 — in no folder, one says so by an empty name
const v = (slug, folder) => ({ slug, ...(folder === undefined ? {} : { folder }) })
const views = [v('a1', 'A'), v('r1'), v('b1', 'B'), v('a2', 'A'), v('b2', 'B'), v('a3', 'A'), v('r2', ''), v('in', 'A / In')]

eq('swapped: in the middle, over the views of others — they stay', [say(swapped(views, 'a2', -1)), say(swapped(views, 'a2', 1))],
  ['a2 r1 b1 a1 b2 a3 r2 in', 'a1 r1 b1 a3 b2 a2 r2 in'])
eq('swapped: the edges of the folder, not of the list', [swapped(views, 'a1', -1), swapped(views, 'a3', 1), swapped(views, 'b1', -1), swapped(views, 'b2', 1)], [null, null, null, null])
eq('swapped: a view of a folder inside is no neighbour', [swapped(views, 'in', -1), swapped(views, 'in', 1)], [null, null])
eq('swapped: in no folder, named so or not', [say(swapped(views, 'r1', 1)), say(swapped(views, 'r2', -1))], ['a1 r2 b1 a2 b2 a3 r1 in', 'a1 r2 b1 a2 b2 a3 r1 in'])
eq('swapped: there and back', say(swapped(swapped(views, 'a2', 1).map((s) => views.find((x) => x.slug === s)), 'a2', -1)), say(views.map((x) => x.slug)))
eq('swapped: no such view', swapped(views, 'gone', 1), null)

eq('lastIn: right after the last of another folder', [say(lastIn(views, 'b1', 'A')), say(lastIn(views, 'r1', 'B'))], ['a1 r1 a2 b2 a3 b1 r2 in', 'a1 b1 a2 b2 r1 a3 r2 in'])
eq('lastIn: out of the folders', say(lastIn(views, 'a1', '')), 'r1 b1 a2 b2 a3 r2 a1 in')
eq('lastIn: in its own folder', say(lastIn(views, 'a1', 'A')), 'r1 b1 a2 b2 a3 a1 r2 in')
eq('lastIn: after them all already', [lastIn(views, 'a3', 'A'), lastIn(views, 'in', 'A'), lastIn(views, 'r2', 'B')], [null, null, null])
eq('lastIn: an empty folder', lastIn(views, 'a1', 'Нова'), null)

const all = tree([], ['A', 'A / B', 'A / X', 'A / X / Y', 'A / C', 'D']).folders
eq('after: out beside the folder that held it, with all inside', say(after(paths(all), 'A / X', 'A').map((p) => p.replaceAll(' ', ''))), 'A A/B A/C A/X A/X/Y D')
eq('clash: a namesake there', [clash([{ path: 'B', kids: [] }, ...all], 'A / B', ''), clash(all, 'A / B', '')], [true, false])
eq('clash: where it lies now', [clash(all, 'A / B', 'A'), clash(all, 'A', '')], [false, false])
eq('clash: under another name where it lies', [clash(all, 'A / B', 'A', 'C'), clash(all, 'A / B', 'A', 'Z'), clash(all, 'A / B', 'A', 'B'), clash(all, 'A', '', 'D')], [true, false, false, true])

console.log(bad ? `${bad} of ${n} failed` : `ok ${n}/${n}`)
process.exit(bad ? 1 : 0)
