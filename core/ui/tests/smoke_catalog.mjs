// Smoke: the catalog of /table columns as the panel «Колонки» shows it (T470 §7) — the search and why a row was found, the
// sections in order, a family on one line, the minor and the empty at a section's tail, the filter by source; what the form
// of one's own column asks of the others: an icon already worn, the dates to watch.
// Run: node core/ui/tests/smoke_catalog.mjs
import { useSite } from '../tools/catalogBuild.mjs'
import { words } from '../pick.js'
import { catalog, hit, iconTaken, match, twinOf, usedText, watchable } from '../tableCatalog.js'
import { catRank } from '../tableCols.js'
import { allColumns } from '../tableName.js'
import { index, rel } from '../tableViews.js'

let n = 0, bad = 0
const eq = (name, got, want) => { n++; const a = JSON.stringify(got), b = JSON.stringify(want); if (a !== b) { bad++; console.log(`FAIL ${name}\n  got  ${a}\n  want ${b}`) } }
const field = (key, type, more = {}) => ({ key, title: key, emoji: '', type, scope: 'student', options: [], ...more })
const FIELDS = [field('tg-done', 'bool', { title: 'Telegram оброблено', emoji: '📭', watch: 'msg.last', spread: false }), field('mark', 'bool', { emoji: '🧷' })]
const DATA = { labs: [1, 2, 3, 4, 5].map((l) => ({ n: l, deadlines: [] })), polls: [], fields: FIELDS }
// as ColCatalog gives them: the columns of «this lab» (3), by their relative ids
const look = (lab = 3) => allColumns(DATA).filter((c) => !c.lab || c.lab === lab).map((c) => ({ ...c, id: c.lab ? rel(c.key, c.lab) : c.key }))
const ids = (secs) => secs.flatMap((s) => [...s.lead, ...s.tail].flatMap((f) => f.cols.map((c) => c.id)))
const found = (cols, q) => Object.fromEntries(catalog(cols, { q }).flatMap((s) => s.lead.flatMap((f) => f.cols)).map((c) => [c.id, c.why && `${c.why.said} ${c.why.text}`]))
const sec = (secs, cat) => secs.find((s) => s.cat === cat)

await useSite('python')
const py = look()
const by = index(py)

// the search: every word somewhere; the name and the about show it, elsewhere — said why
const late = found(py, 'годин')
eq('about: found, nothing to say', [Object.keys(late), late['lab.late']], [['lab.late'], null])
eq('key: the relative id', found(py, 'lab.late'), { 'lab.late': 'ключ lab.late' })
eq('key: the lab\'s own', found(py, 'lab3.late')['lab.late'], 'ключ lab3.late')
eq('answer', found(py, 'вчасно'), { lab: 'відповідь вчасно', 'lab.case': null })
eq('header word', found(py, 'пізніше')['lab.late'], 'заголовок 🐌 Пізніше')
eq('the full name', found(py, 'лаба 3: стан').lab, 'повна назва Лаба 3: стан')
eq('two words, both needed', [Object.keys(found(py, 'годин коміт')), Object.keys(found(py, 'годин нема-такого'))], [['lab.late'], []])
eq('folded: case, и/і', [Object.keys(found(py, 'TELEGRAM ОБРОБЛЕНО')), found(py, 'ПИЗНИШЕ')['lab.late']], [['f.tg-done', 'f.tg-done.new'], 'заголовок 🐌 Пізніше'])
eq('hit as ColPick had it', [hit(by.tg, 'нік'), hit(by.tg, 'чат'), hit(by.tg, 'zzz'), hit(by.tg, '')], [true, true, false, true])
eq('match: an icon is shown', match(by['lab3.late'], words('🐌')), { why: null })

// the sections in the catalog's order
const all = catalog(py)
eq('sections by catRank', all.map((s) => s.cat), [...new Set(py.map((c) => c.cat))].sort((a, b) => catRank(a) - catRank(b)))
eq('python order', all.map((s) => s.cat).slice(0, 3), ['Профіль', 'Лаба', 'Гра'])
eq('own last', all.at(-1).cat, 'Свої')
eq('every column once', ids(all).sort(), py.map((c) => c.id).sort())
eq('a count', sec(all, 'Профіль').n, py.filter((c) => c.cat === 'Профіль').length)

// a family: one line, the first leads; open by itself when one but the first is shown, or found
const who = (o) => sec(catalog(py, o), 'Профіль').lead[0]
eq('family folded', [who().cols.map((c) => c.key), who().auto], [['name', 'group', 'fio', 'email'], false])
eq('the leader shown — still folded', who({ shown: (c) => c.key === 'name' }).auto, false)
eq('one but the first shown — open', who({ shown: (c) => c.key === 'fio' }).auto, true)
eq('two found — open', [who({ q: 'профіл' }).cols.length > 1, who({ q: 'профіл' }).auto], [true, true])
eq('one found — alone, no family to open', [who({ q: 'ПІБ' }).cols.map((c) => c.key), who({ q: 'ПІБ' }).auto], [['fio'], false])
eq('own and its «є нове» — one family', sec(all, 'Свої').lead.map((f) => f.cols.map((c) => c.key)), [['f.tg-done', 'f.tg-done.new'], ['f.mark']])

// the minor ones and those empty here — at the tail; a search shows them with the rest, main first
const quiet = (c) => ['att', 'attlast'].includes(c.key)
const prof = sec(catalog(py, { quiet }), 'Профіль')
eq('minor at the tail', [prof.minor, prof.tail.map((f) => f.cols.map((c) => c.key)), ids([{ lead: prof.lead, tail: [] }]).includes('att')], [2, [['att', 'attlast']], false])
eq('search: no tail', [sec(catalog(py, { quiet, q: 'пар' }), 'Профіль').minor, Object.keys(found(py, 'пар')).includes('att')], [0, true])

await useSite('ods')
const ods = look()
const lab = sec(catalog(ods), 'Лаба')
const offs = ods.filter((c) => c.cat === 'Лаба' && c.off).map((c) => c.id)
eq('ods: empty here — at the tail', [lab.minor, ids([{ lead: [], tail: lab.tail }]).sort(), ids([{ lead: lab.lead, tail: [] }]).some((k) => offs.includes(k))],
  [offs.length, [...offs].sort(), false])
eq('ods: nine of them', offs.length, 9)
eq('ods: «вчасно» — its own column first by the name', Object.entries(found(ods, 'вчасно')).filter(([, why]) => !why).map(([k]) => k).includes('lab.timely'), true)

// the filter by source
const only = (src) => [...new Set(catalog(ods, { src }).flatMap((s) => [...s.lead, ...s.tail].flatMap((f) => f.cols.map((c) => c.src))))]
eq('by source', [only('ai'), only('hand'), only('auto')], [['ai'], ['hand'], ['auto']])
const handPoints = catalog(ods, { src: 'hand', q: 'бали' }).flatMap((s) => s.lead.flatMap((f) => f.cols))
eq('by source and search', [handPoints.every((c) => c.src === 'hand'), handPoints.some((c) => c.id === 'lab.points')], [true, true])
eq('a source with nothing — no sections', catalog(ods, { src: 'nope' }), [])
const ai = catalog(ods, { src: 'ai' })  // on ods every column of the model is empty: a tail alone would show a heading and no row
eq('a source picked shows all it finds, no tail', [ai.every((s) => !s.tail.length && !s.minor), ai.flatMap((s) => s.lead).length > 0], [true, true])

// the twin and the views it stands in
const ob = index(ods)
eq('twin of a lab\'s column — of its lab', [twinOf(ob['lab3.asked_for'], ob)?.key, twinOf(ob['lab3.case'], ob)?.key], ['lab3.asked', 'lab3.answer'])
eq('twin of a plain column — none', twinOf(ob.tg, ob), null)
eq('in how many views', [usedText(0), usedText(1), usedText(3), usedText(5), usedText(21)], ['ще ніде', 'у 1 виді', 'у 3 видах', 'у 5 видах', 'у 21 виді'])

// the form of one's own column: an icon another column wears; the dates to watch
await useSite('python')
const cols = allColumns(DATA)
eq('icon worn', [iconTaken(cols, '✈️')?.name, iconTaken(cols, '✈')?.name, iconTaken(cols, ' 🎫 ')?.key], ['Нік у Telegram', 'Нік у Telegram', 'reg'])
eq('icon free or none', [iconTaken(cols, '🦄'), iconTaken(cols, ''), iconTaken(cols, '  ')], [null, null, null])
eq('its own icon is no warning', [iconTaken(cols, '📭', 'tg-done'), iconTaken(cols, '📭')?.key, iconTaken(cols, '🧷', 'tg-done')?.key], [null, 'f.tg-done', 'f.mark'])
const dates = watchable(cols)
eq('dates to watch', [dates.every((c) => c.type === 'date' && !c.lab && !c.own), dates.some((c) => c.key === 'msg.last'), dates.some((c) => c.key === 'last')], [true, true, true])

console.log(bad ? `${bad} of ${n} failed` : `ok ${n}/${n}`)
process.exit(bad ? 1 : 0)
