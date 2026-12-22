// Smoke: the screenless logic of /table (T315, T460) — the state and «this lab», filters, groups, sort, a view in words, two compared,
// «Студент» as a column, the filter with «або» and «не».
// Run: node core/ui/tests/smoke_table.mjs
import { pathToFileURL } from 'node:url'
import { resolve } from 'node:path'

const ui = resolve(import.meta.dirname, '..')
const u = (p) => pathToFileURL(resolve(ui, p)).href
const V = await import(u('tableViews.js'))
const T = { ...(await import(u('table.js'))), ...(await import(u('tableFilter.js'))), ...(await import(u('tableOrder.js'))) }
const D = await import(u('tableDiff.js'))

let n = 0, bad = 0
const eq = (name, got, want) => { n++; const a = JSON.stringify(got), b = JSON.stringify(want); if (a !== b) { bad++; console.log(`FAIL ${name}\n  got  ${a}\n  want ${b}`) } }

// «this lab»
eq('abs lab', V.abs('lab', 2), 'lab2')
eq('abs lab.before', V.abs('lab.before', 2), 'lab2.before')
eq('abs field', V.abs('f.q.lab', 3), 'f.q.3')
eq('abs family', V.abs('polls:lab', 2), 'polls:lab2')
eq('abs plain', V.abs('commits', 2), 'commits')
eq('abs explicit', V.abs('lab1.before', 2), 'lab1.before')
eq('rel', [V.rel('lab2', 2), V.rel('lab2.before', 2), V.rel('f.q.2', 2), V.rel('lab1.x', 2), V.rel('f.lab', 2), V.rel('lab12', 1)], ['lab', 'lab.before', 'f.q.lab', 'lab1.x', 'f.lab', 'lab12'])
eq('isRel', [V.isRel('lab'), V.isRel('lab.x'), V.isRel('lab2'), V.isRel('f.q.lab'), V.isRel('group')], [true, true, false, true, false])

// columns to play with
const opts = { ok: { emoji: '✅', text: 'вчасно' }, miss: { emoji: '❌', text: 'не вклався' } }
const mk = (key, type, short, name, more = {}) => ({ key, type, short, name, title: name, get: (r) => r[key], ...more })
const cols = [mk('name', 'text', 'Студент', 'Студент'), mk('group', 'text', 'Група', 'Група'), mk('bot', 'bool', '🤖', 'Бот'), mk('commits', 'number', 'Σ', 'Комітів'),
  mk('lab1', 'lab', '📅', 'Стан', { lab: 1, options: opts }), mk('lab2', 'lab', '📅', 'Стан', { lab: 2, options: opts }),
  mk('lab1.before', 'number', '⎇←', 'До', { lab: 1 }), mk('lab2.before', 'number', '⎇←', 'До', { lab: 2 }),
  mk('f.q.1', 'enum', '✨', 'Якість', { lab: 1, own: true, options: {} }), mk('f.q.2', 'enum', '✨', 'Якість', { lab: 2, own: true, options: {} }),
  mk('poll.a', 'poll', 'P', 'Опит', { poll: {}, tags: ['лаба 2'], options: {} }), mk('last', 'date', '👁', 'Візит')]

// state out of a URL and back
const base = { cols: 'bot,lab,lab.before,polls:lab,fields:lab', group: 'group,lab', sort: '-commits,bot', lab: '2', 'f.bot': '1' }
const s = V.readState({}, base)
eq('state', s, { cols: ['name', 'bot', 'lab', 'lab.before', 'polls:lab', 'fields:lab'], stick: true, group: ['group', 'lab'], sort: ['-commits', 'bot'], of: { group: '', sort: '' }, lab: 2, q: '',
  where: { any: false, rows: [[{ id: 'bot', spec: '1', not: false }]] }, filters: { bot: '1' }, bricks: {} })
eq('shown ids', V.shown(s, cols).map((c) => c.id), ['name', 'bot', 'lab', 'lab.before', 'poll.a', 'f.q.lab'])
eq('shown keys', V.shown(s, cols).map((c) => c.key), ['name', 'bot', 'lab2', 'lab2.before', 'poll.a', 'f.q.2'])
eq('saved round trip', V.toSaved(s), { cols: 'bot,lab,lab.before,polls:lab,fields:lab', group: 'group,lab', sort: '-commits,bot', lab: '2', 'f.bot': '1' })
eq('no groups', V.readState({ group: '-' }, base).group, [])
eq('default group', V.readState({}, { cols: 'bot' }).group, ['group'])
eq('url cols say it all', V.readState({ cols: 'bot' }, base).filters, {})
eq('url cols: a sort, a lab, a stick taken off stay off', [V.readState({ cols: 'bot' }, { ...base, stick: '0' })].map((x) => [x.sort, x.lab, x.stick, x.group]), [[[], 0, true, ['group']]])
eq('labs named outright', [V.labOf('lab3'), V.labOf('lab3.x'), V.labOf('f.q.2'), V.labOf('lab.x'), V.labOf('f.q.lab'), V.labOf('labour')], ['3', '3', '2', '', '', ''])
eq('a chip’s word', [V.shortOf({ id: 'lab2.x', lab: 2, short: 'X' }), V.shortOf({ id: 'lab.x', lab: 2, short: 'X' }), V.shortOf({ id: 'lab.x', lab: 2, short: 'X' }, true), V.shortOf({ id: 'bot', short: '🤖' }, true)],
  ['X Л2', 'X', 'X Л2', '🤖'])
eq('lab kept out without rel', V.toQuery(V.readState({}, { cols: 'bot,lab1', lab: '2' }), 'x').lab, undefined)
eq('unchanged', D.changed(s, base, cols), false)
eq('family vs explicit — same', D.changed({ ...s, cols: ['name', 'bot', 'lab', 'lab.before', 'poll.a', 'f.q.lab'] }, base, cols), false)
eq('explicit lab — same', D.changed({ ...s, cols: ['name', 'bot', 'lab2', 'lab2.before', 'poll.a', 'f.q.2'] }, base, cols), false)
eq('changed sort', D.changed({ ...s, sort: ['bot'] }, base, cols), true)
const free = { ...base, lab: undefined }  // «this lab» left to the nearest one
eq('the nearest lab picked is a change', [D.changed({ ...s, lab: 0 }, free, cols), D.changed({ ...s, lab: 2 }, free, cols), D.diff(free, base, cols, 2).brief, D.diff(base, free, cols, 2).brief],
  [false, true, ['лаба найближча → 2'], ['лаба 2 → найближча']])
eq('no «this lab» — a lab says nothing', D.diff({ cols: 'bot' }, { cols: 'bot', lab: '2' }, cols).same, true)
eq('changed lab', D.changed({ ...s, lab: 1 }, base, cols), true)

// filters
const row = { group: '25-1', bot: true, commits: 7, lab1: 'ok', last: new Date(Date.now() - 3 * 864e5).toISOString() }
const c = (k) => cols.find((x) => x.key === k)
eq('passes', [T.passes(c('bot'), row, '1'), T.passes(c('bot'), row, '0'), T.passes(c('commits'), row, '5-'), T.passes(c('commits'), row, '-5'), T.passes(c('commits'), row, '>7'),
  T.passes(c('lab1'), row, 'miss,ok'), T.passes(c('lab2'), row, '-'), T.passes(c('lab2'), row, '+'), T.passes(c('last'), row, '~7'), T.passes(c('last'), row, '^7'), T.passes(c('last'), row, '^2'),
  T.passes(c('group'), row, '25'), T.passes(c('group'), row, '-')], [true, false, true, false, false, true, true, false, true, false, true, true, false])
eq('filterText', [T.filterText(c('bot'), '0'), T.filterText(c('commits'), '5-'), T.filterText(c('commits'), '2-9'), T.filterText(c('lab1'), 'ok,-'), T.filterText(c('last'), '~7'), T.filterText(c('group'), '+')],
  ['ні', 'від 5', '2–9', '✅ ∅', 'за 7 дн.', 'є'])

// groups inside groups, facets, sort by levels
const rows = [{ name: 'Б', group: '25-2', bot: true, commits: 1, lab1: 'ok' }, { name: 'А', group: '25-1', bot: false, commits: 5, lab1: 'miss' },
  { name: 'В', group: '25-1', bot: true, commits: 5, lab1: 'ok' }, { name: 'Г', group: '25-1', bot: true, commits: 2 }]
const g = T.groups(rows, [c('group'), c('lab1')])
eq('groups', g.map((x) => [x.text, x.rows.length, x.kids.map((k) => [k.text, k.rows.length])]), [['25-1', 3, [['✅ вчасно', 1], ['❌ не вклався', 1], ['📅 порожньо', 1]]], ['25-2', 1, [['✅ вчасно', 1]]]])
eq('facets', [T.facets(c('bot'), rows), T.facets(c('lab1'), rows).map((f) => [f.id, f.n]), T.facets(c('commits'), rows)[0].n], [[{ id: '1', text: '✅', n: 3 }], [['ok', 2], ['miss', 1]], 13])
eq('sorter', [...rows].sort(T.sorter([{ col: c('commits'), desc: true }, { col: c('bot'), desc: false }])).map((r) => r.name), ['В', 'А', 'Г', 'Б'])

// a column hidden: only the family it stood in opens
eq('hide one of a family', V.without(s, cols, 'poll.a'), ['name', 'bot', 'lab', 'lab.before', 'fields:lab'])
eq('hide a plain column', V.without(s, cols, 'bot'), ['name', 'lab', 'lab.before', 'polls:lab', 'fields:lab'])

// a column dragged: a family opens only when the move takes one out of it or cuts into it
eq('drag beside a family', V.reorder(s, cols, 'lab.before', 'bot'), ['name', 'lab.before', 'bot', 'lab', 'polls:lab', 'fields:lab'])
eq('drag to the end', V.reorder(s, cols, 'bot', ''), ['name', 'lab', 'lab.before', 'polls:lab', 'fields:lab', 'bot'])
eq('drag before a family', V.reorder(s, cols, 'bot', 'poll.a'), ['name', 'lab', 'lab.before', 'bot', 'polls:lab', 'fields:lab'])
eq('drag out of a family', V.reorder(s, cols, 'poll.a', 'bot'), ['name', 'poll.a', 'bot', 'lab', 'lab.before', 'fields:lab'])
eq('a family against itself opened', D.changed({ ...s, cols: ['name', 'bot', 'lab', 'lab.before', 'poll.a', 'fields:lab'] }, base, cols), false)

// «Студент» is a column (T460 §2): first when a view does not name it, where it names it, hidden by «-name»; it sticks unless stick=0
eq('name by default', V.readState({}, { cols: 'bot' }).cols, ['name', 'bot'])
eq('name where it is put', V.readState({ cols: 'bot,name,commits' }).cols, ['bot', 'name', 'commits'])
eq('name hidden', V.readState({ cols: '-name,bot' }).cols, ['bot'])
eq('name written', [['name', 'bot'], ['bot', 'name'], ['bot']].map((list) => V.toQuery({ ...s, cols: list }, 'x').cols), ['bot', 'bot,name', '-name,bot'])
eq('name dragged and hidden', [V.reorder(s, cols, 'name', 'lab.before'), V.without(s, cols, 'name')],
  [['bot', 'lab', 'name', 'lab.before', 'polls:lab', 'fields:lab'], ['bot', 'lab', 'lab.before', 'polls:lab', 'fields:lab']])
eq('stick', [s.stick, V.readState({ stick: '0' }, base).stick, V.toSaved({ ...s, stick: false }).stick, V.toSaved(s).stick], [true, false, '0', undefined])
eq('name hidden, moved, unstuck — changed', [D.changed({ ...s, cols: s.cols.slice(1) }, base, cols), D.changed({ ...s, cols: [...s.cols.slice(1), 'name'] }, base, cols),
  D.changed({ ...s, stick: false }, base, cols)], [true, true, true])
eq('name in words', [D.describe({ ...base, cols: `-name,${base.cols}` }, cols)[1].text, D.diff(base, { ...base, cols: `-name,${base.cols}`, stick: '0' }, cols).brief],
  ['5 колонок без «Студента»', ['−1 колонка', '«Студент» не прилипає']])

// the filter with «або» and «не» (T460 §3): plain conditions stay f.<id>, anything more goes in `w`
eq('an answer the column itself wears is said in words', T.filterText({ ...c('lab1'), icon: '❌' }, 'ok,miss'), '✅ не вклався')
eq('a column this site has nothing for adds up to nothing', [T.facets({ ...c('commits'), off: 'порожня' }, [row]), T.facets(c('commits'), [row]).length], [[], 1])
const W = await import(u('tableWhere.js'))
const found = (w) => ({ ...w, rows: w.rows.map((r) => r.map((x) => ({ ...x, col: c(x.id) }))) })
const who = (w, skip) => rows.filter((r) => W.passesWhere(found(w), r, skip)).map((r) => r.name).join('')
const sig = (w) => [w.any, w.rows.map((r) => r.map((x) => `${x.not ? '!' : ''}${x.id}=${x.spec}`))]
const plain = W.readWhere({ 'f.bot': '1', 'f.commits': '5-' })
eq('plain read', sig(plain), [false, [['bot=1'], ['commits=5-']]])
eq('plain written as it was', W.writeWhere(plain), { 'f.bot': '1', 'f.commits': '5-' })
eq('plain passes', who(plain), 'В')
const mix = W.readWhere({ w: 'bot=0|commits=-2;group==25-1' })  // (no bot or few commits) and the group
eq('or inside and', [sig(mix), who(mix)], [[false, [['bot=0', 'commits=-2'], ['group==25-1']]], 'АГ'])
eq('written in w', [W.writeWhere(mix), V.toSaved({ ...s, where: mix })['f.bot'], V.toSaved({ ...s, where: mix }).w], [{ w: 'bot=0|commits=-2;group==25-1' }, undefined, 'bot=0|commits=-2;group==25-1'])
eq('w read back by the state', sig(V.readState({ w: 'bot=0|commits=-2;group==25-1' }, base).where), sig(mix))
const any = W.readWhere({ w: 'any;bot=0|group==25-1;commits=1' })  // (no bot and the group) or one commit
eq('and inside or', [any.any, who(any)], [true, 'БА'])
eq('not', who(W.readWhere({ w: '!bot=1' })), 'А')
eq('one column twice', [who(W.readWhere({ w: 'commits=2-;commits=-4' })), W.writeWhere(W.readWhere({ w: 'commits=2-;commits=-4' }))], ['Г', { w: 'commits=2-;commits=-4' }])
eq('w and f. together', sig(W.readWhere({ w: '!bot=1', 'f.group': '25' })), [false, [['!bot=1'], ['group=25']]])
const odd = W.setAny(W.addAlt(W.addRow(W.readWhere({}), 'group', 'a;b|c\\d'), 0, 'bot', '1'), true)
eq('a spec with the separators in it', [W.writeWhere(odd).w, sig(W.readWhere(W.writeWhere(odd)))], ['any;group=a\\;b\\|c\\\\d|bot=1', [true, [['group=a;b|c\\d', 'bot=1']]]])
eq('a column\'s own condition', [W.plainOf(mix), sig(W.setPlain(mix, 'group', '')), sig(W.setPlain(mix, 'bot', '1')), who(mix, 'group')],
  [{ group: '=25-1' }, [false, [['bot=0', 'commits=-2']]], [false, [['bot=0', 'commits=-2'], ['group==25-1'], ['bot=1']]], 'БАГ'])
eq('changed in place', [sig(W.setCond(mix, 0, 1, { not: true })), sig(W.setCond(mix, 0, 0, { spec: '' })), sig(W.dropCond(mix, 1, 0))],
  [[false, [['bot=0', '!commits=-2'], ['group==25-1']]], [false, [['commits=-2'], ['group==25-1']]], [false, [['bot=0', 'commits=-2']]]])
eq('a condition on a column that is gone counts for nothing', who(W.readWhere({ w: 'nope=1;bot=0' })), 'А')
eq('exact text', [T.passes(c('group'), row, '=25-1,25-2'), T.passes(c('group'), row, '=25'), T.filterText(c('group'), '=25-1,25-2')], [true, false, '25-1, 25-2'])
const ft = (k, spec) => `${c(k).short} ${T.filterText(c(k), spec)}`
const say = (w) => W.whereText(found(w), (x) => ft(x.id, x.spec))
eq('in words', [say(mix), say(any), say(W.readWhere({ w: '!bot=1' }))],
  [`(${ft('bot', '0')} або ${ft('commits', '-2')}) і ${ft('group', '=25-1')}`, `(${ft('bot', '0')} і ${ft('group', '=25-1')}) або ${ft('commits', '1')}`, `не ${ft('bot', '1')}`])
const tree = { ...base, 'f.bot': undefined, w: 'bot=1|commits=5-;!group==25-1' }
eq('describe a tree', D.describe(tree, cols).find((p) => p.what === 'filters').text, `(${ft('bot', '1')} або ${ft('commits', '5-')}) і не ${ft('group', '=25-1')}`)
const d3 = D.diff(base, tree, cols)
eq('diff a tree', [d3.brief, d3.lines.map((l) => `${l.kind}:${l.text}`)], [['фільтри (2)'], [`add:${ft('commits', '5-')}`, `add:не ${ft('group', '=25-1')}`]])
eq('diff regrouped', D.diff({ ...base, 'f.commits': '5-' }, { ...base, 'f.bot': undefined, w: 'bot=1|commits=5-' }, cols).brief, ['умови фільтра згруповано інакше'])
eq('diff all → any', D.diff({ ...base, 'f.commits': '5-' }, { ...base, 'f.bot': undefined, w: 'any;bot=1;commits=5-' }, cols).brief, ['будь-яка з умов'])

// the views saved before T460 read and write as they did: no new key appears in them
const sorted = (o) => Object.entries(o).sort()
for (const q of [base, { cols: 'fio,seen,bot,tg,gh,repo,commits,lab1,lab2,fields:', sort: 'fio' }, { cols: 'reg,fio', group: '-', 'f.seen': '0', 'f.lab': 'miss,-', lab: '3' }])
  eq(`as it was: ${q.cols}`, sorted(V.toSaved(V.readState({}, q))), sorted({ group: 'group', ...q }))

// a view in words, two views compared
eq('describe', D.describe(base, cols).map((p) => p.text), ['лаба 2', '5 колонок', 'Група › 📅', '🤖 так', 'Σ ↓, 🤖 ↑'])
const d1 = D.diff(base, { ...base, lab: '1' }, cols)
eq('diff lab only', [d1.brief, d1.lines.length], [['лаба 2 → 1'], 1])  // the poll of lab 2 is of the same family: nothing was taken out
const d2 = D.diff(base, { ...base, cols: 'lab,bot,commits', sort: '', 'f.bot': '0', 'f.commits': '5-' }, cols)
eq('diff words', [D.diff(base, { ...base, sort: '-lab1.before', group: '-' }, cols).brief, D.diff(base, { ...base, group: 'lab', sort: 'f.gone' }, cols).brief],
  [['без груп', 'сортування ⎇← Л1 ↓'], ['групи 📅', 'сортування видалена колонка ↑']])
eq('diff brief', d2.brief, ['＋1 колонка', '−3 колонки', 'порядок колонок', 'без сортування', 'фільтри (2)'])
const d4 = D.diff({ ...base, cols: `${base.cols},f.gone` }, base, cols)
eq('a column deleted: the step says it, the look is the same', [d4.brief, d4.same], [['−1 колонка'], true])
eq('one condition said whole, or taken off', [D.diff(base, { ...base, 'f.group': '=25-1' }, cols).brief, D.diff({ ...base, 'f.group': '=25-1' }, base, cols).brief],
  [[`фільтр ${ft('group', '=25-1')}`], ['без фільтра Група']])
eq('diff lines', d2.lines.map((l) => `${l.what}:${l.kind}:${l.text}`), ['Колонки:add:Σ Комітів', 'Колонки:del:⎇← До', 'Колонки:del:P Опит', 'Колонки:del:✨ Якість', 'Колонки:move:інший порядок',
  'Сортування:chg:Σ ↓, 🤖 ↑ → без сортування', 'Фільтри:chg:🤖 так → 🤖 ні', 'Фільтри:add:Σ від 5'])
eq('diff same', D.diff(base, { ...base }, cols).same, true)

// any column groups (T460 §4): a number by its value, numbers as numbers, the empty last; a date by its day; texts as people count
const gx = (list, col) => T.groups(list, [col]).map((x) => [x.text, x.rows.map((r) => r.name).join('')])
eq('group by a number', gx([...rows, { name: 'Ґ', commits: 10 }, { name: 'Д' }], c('commits')), [['Σ 1', 'Б'], ['Σ 2', 'Г'], ['Σ 5', 'АВ'], ['Σ 10', 'Ґ'], ['Σ порожньо', 'Д']])
eq('group by a day', gx([{ name: 'А', last: '2026-12-21T09:00:00' }, { name: 'Б', last: '2026-12-05T12:00:00' }, { name: 'В', last: '2026-12-21T18:30:00' }, { name: 'Г' }], c('last')).map((x) => x[1]), ['Б', 'АВ', 'Г'])
eq('group texts as people count', gx([{ name: 'А', group: '25-10' }, { name: 'Б', group: '25-2' }, { name: 'В', group: '25-1' }], c('group')).map((x) => x[0]), ['25-1', '25-2', '25-10'])

console.log(bad ? `${bad} of ${n} failed` : `ok ${n}/${n}`)
process.exit(bad ? 1 : 0)
