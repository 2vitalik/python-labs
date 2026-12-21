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

const found = (q, tag) => views.filter((x) => T.hit(x, q, tag)).map((x) => x.slug)
eq('hit by name, about, folder, tag — any case', [found('LATE'), found('бота'), found('лаба 3'), found('борг')], [['late'], ['bot'], ['late', 'deep'], ['late']])
eq('hit by a tag, and a word with it', [found('', 'лаба'), found('l4', 'лаба'), found('bot', 'лаба')], [['late', 'l4'], ['l4'], []])
eq('tags with counts, by the alphabet', T.tagsOf(views), [{ tag: 'борг', n: 1 }, { tag: 'бот', n: 1 }, { tag: 'лаба', n: 2 }])

console.log(bad ? `${bad} of ${n} failed` : `ok ${n}/${n}`)
process.exit(bad ? 1 : 0)
