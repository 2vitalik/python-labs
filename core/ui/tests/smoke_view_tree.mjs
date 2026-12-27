// Smoke: the views as a tree of folders (T460 §6) — paths, the order of folders, search, tags.
// Run: node core/ui/tests/smoke_view_tree.mjs
import { pathToFileURL } from 'node:url'
import { resolve } from 'node:path'

const T = await import(pathToFileURL(resolve(import.meta.dirname, '..', 'viewTree.js')).href)

let n = 0, bad = 0
const eq = (name, got, want) => { n++; const a = JSON.stringify(got), b = JSON.stringify(want); if (a !== b) { bad++; console.log(`FAIL ${name}\n  got  ${a}\n  want ${b}`) } }

const v = (slug, folder = '', more = {}) => ({ slug, title: slug, about: '', tags: [], folder, ...more })
const views = [v('all'), v('late', 'Кінець семестру / Лаба 3', { tags: ['лаба', 'борг'] }), v('bot', 'Зв’язок', { about: 'Хто не підключив Бота', tags: ['бот'] }),
  v('new', 'Чернетки'), v('l4', 'Кінець семестру / Лаба 4', { tags: ['лаба'] }), v('deep', 'Кінець семестру / Лаба 3 / Захист'), v('odd', 'Інше')]
const shape = (list) => list.map((f) => [f.name, f.views.map((x) => x.slug), ...(f.kids.length ? [shape(f.kids)] : [])])

const t = T.tree(views, ['Зв’язок', 'Кінець семестру / Лаба 4', 'Чернетки'])
eq('views in no folder', t.root.map((x) => x.slug), ['all'])
eq('the tree, listed first, a parent where its first listed child is', shape(t.folders),
  [['Зв’язок', ['bot']], ['Кінець семестру', [], [['Лаба 4', ['l4']], ['Лаба 3', ['late'], [['Захист', ['deep']]]]]], ['Чернетки', ['new']], ['Інше', ['odd']]])
eq('a node knows its path', t.folders[1].kids[1].kids[0].path, 'Кінець семестру / Лаба 3 / Захист')
eq('a parent listed stands by its own place', T.tree(views, ['Кінець семестру / Лаба 3', 'Інше', 'Кінець семестру']).folders.map((f) => f.name),
  ['Інше', 'Кінець семестру', 'Зв’язок', 'Чернетки'])
eq('an empty folder listed stays', shape(T.tree([], ['Порожня / Зовсім']).folders), [['Порожня', [], [['Зовсім', []]]]])
eq('a folder listed twice counts by its first place', T.tree([], ['b', 'a', 'b']).folders.map((f) => f.name), ['b', 'a'])
eq('paths', T.paths(t.folders), ['Зв’язок', 'Кінець семестру', 'Кінець семестру / Лаба 4', 'Кінець семестру / Лаба 3', 'Кінець семестру / Лаба 3 / Захист', 'Чернетки', 'Інше'])
eq('counts with the folders inside', T.counts(views)['Кінець семестру'], 3)
eq('chain', [T.chain('a / b / c'), T.chain('')], [['a', 'a / b', 'a / b / c'], []])
eq('renamed', [T.renamed('a / b', 'c'), T.renamed('a', 'z')], ['a / c', 'z'])
eq('path as typed', [T.pathOf(' a/ b  c /'), T.pathOf('Лаба 1/2', ['Лаба 1/2']), T.pathOf('')], ['a / b c', 'Лаба 1/2', ''])

eq('leaf, parent, under', [T.leaf('a / b'), T.leaf('a'), T.parentOf('a / b / c'), T.parentOf('a'), T.under('a / b', 'x / y'), T.under('a / b', '')],
  ['b', 'a', 'a / b', '', 'x / y / b', 'b'])
eq('within: itself and what is inside, not a namesake', [T.within('a / b', 'a'), T.within('a', 'a'), T.within('ab', 'a'), T.within('a', 'a / b')], [true, true, false, false])
eq('rows with depth', T.rows(t.folders).map((r) => `${r.depth}:${r.name}`), ['0:Зв’язок', '0:Кінець семестру', '1:Лаба 4', '1:Лаба 3', '2:Захист', '0:Чернетки', '0:Інше'])
eq('a top folder steps down with all inside it', T.stepped(t.folders, 'Кінець семестру', 1),
  ['Зв’язок', 'Чернетки', 'Кінець семестру', 'Кінець семестру / Лаба 4', 'Кінець семестру / Лаба 3', 'Кінець семестру / Лаба 3 / Захист', 'Інше'])
eq('a folder inside steps among its own', T.stepped(t.folders, 'Кінець семестру / Лаба 3', -1).slice(1, 5),
  ['Кінець семестру', 'Кінець семестру / Лаба 3', 'Кінець семестру / Лаба 3 / Захист', 'Кінець семестру / Лаба 4'])
eq('nowhere to step', [T.stepped(t.folders, 'Зв’язок', -1), T.stepped(t.folders, 'Інше', 1), T.stepped(t.folders, 'Кінець семестру / Лаба 3 / Захист', 1), T.stepped(t.folders, 'нема', 1)],
  [null, null, null, null])
eq('the stepped order is what the tree then shows', T.tree(views, T.stepped(t.folders, 'Чернетки', -1)).folders.map((f) => f.name), ['Зв’язок', 'Чернетки', 'Кінець семестру', 'Інше'])

const found = (q, tag) => views.filter((x) => T.hit(x, q, tag)).map((x) => x.slug)
eq('hit by name, about, folder, tag — any case', [found('LATE'), found('бота'), found('лаба 3'), found('борг')], [['late'], ['bot'], ['late', 'deep'], ['late']])
eq('hit by a tag, and a word with it', [found('', 'лаба'), found('l4', 'лаба'), found('bot', 'лаба')], [['late', 'l4'], ['l4'], []])
eq('tags with counts, by the alphabet', T.tagsOf(views), [{ tag: 'борг', n: 1 }, { tag: 'бот', n: 1 }, { tag: 'лаба', n: 2 }])

// where «вперед» leads: of the steps made from this one — the way of the one touched last
const { ahead, latest } = await import(pathToFileURL(resolve(import.meta.dirname, '..', 'viewAhead.js')).href)
const at = (n, prev, on) => ({ n, prev, on: `2026-12-22T10:00:${String(on).padStart(2, '0')}Z` })
const line = [at(1, 0, 9), at(2, 1, 8), at(3, 2, 7), at(4, 3, 6)]  // undone from 4 back to 1
eq('ahead: the way back, the next last', [ahead(line, 1), ahead(line, 3), ahead(line, 4)], [[4, 3, 2], [4], []])
const fork = [at(1, 0, 9), at(2, 1, 3), at(3, 2, 2), at(4, 1, 5), at(5, 4, 4)]
eq('ahead: of two roads the one gone last', [ahead(fork, 1), ahead(fork, 2)], [[5, 4], [3]])
eq('ahead: nothing there, a ring', [ahead([], 1), ahead([at(1, 2, 1), at(2, 1, 2)], 1), latest([])], [[], [1, 2], null])

console.log(bad ? `${bad} of ${n} failed` : `ok ${n}/${n}`)
process.exit(bad ? 1 : 0)
