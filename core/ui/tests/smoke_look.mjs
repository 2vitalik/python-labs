// Smoke: one's own composite cell (T473) — a field of type `look` as a column: what it reads as, its parts and its hover,
// a part gone, the form's parts and which columns will do for each, a draft on the rows. Run: node core/ui/tests/smoke_look.mjs
import { useSite } from '../tools/catalogBuild.mjs'
import { ANSWER } from '../dueCase.js'
import { facets } from '../table.js'
import { cell } from '../tableCell.js'
import { SLOTS, compose, draft, fits, partOf, samples, toCell, toForm } from '../tableLook.js'
import { allColumns } from '../tableName.js'
import { index, shown } from '../tableViews.js'

let n = 0, bad = 0
const eq = (name, got, want) => { n++; const a = JSON.stringify(got), b = JSON.stringify(want); if (a !== b) { bad++; console.log(`FAIL ${name}\n  got  ${a}\n  want ${b}`) } }
const pick = (o, keys) => keys.map((k) => o[k])
const LOOK = ['text', 'cls', 'sub', 'subAt', 'late', 'tone', 'mark', 'link']
const labs = [1, 2, 3, 4, 5].map((l) => ({ n: l, deadlines: [] }))
const field = (key, type, more = {}) => ({ key, title: key, emoji: '', type, scope: 'student', options: [], ...more })
const slot = (k) => SLOTS.find((s) => s.k === k)

await useSite('python')
const TONES = [{ id: 'a', emoji: '🟢', text: 'добре', color: 'green' }, { id: 'b', emoji: '🔴', text: 'зле', color: 'red' }]
const fields = [
  field('mine', 'look', { title: 'Мій огляд', emoji: '🧿', scope: 'lab', cell: { main: ['lab.answer', 'lab'], sub: 'lab.last', late: '', tone: 'lab.answer', mark: 'lab.review', link: 'gh' } }),
  field('who', 'look', { title: 'Хто', cell: { main: ['f.q', 'reg'], sub: 'last', tone: 'f.q', mark: 'f.tg-done.new', link: 'tg', late: 'att' }, about: 'Свій опис' }),
  field('state', 'look', { scope: 'lab', cell: { main: ['lab'] } }),
  field('gone', 'look', { cell: { main: ['nope'], sub: 'last' } }),
  field('q', 'select', { title: 'Якість', options: TONES }),
  field('tg-done', 'bool', { title: 'Telegram оброблено', watch: 'msg.last' }),
  field('plain', 'text', { spread: false }),
]
const cols = allColumns({ labs, polls: [], fields })
const by = index(cols)
const at = '2026-12-10T12:00:00Z'

// on labs: a column per lab, reading as the first column of its big value; drawn as the site's own «Огляд» of that lab
const mine = by['f.mine.3']
eq('lab look: what it is', pick(mine, ['type', 'lab', 'src', 'edit', 'own', 'icon', 'word', 'cat']), ['enum', 3, 'auto', undefined, true, '🧿', 'Мій огляд', 'Лаба'])
eq('lab look: the lead\'s options and value', [mine.options === by['lab3.answer'].options, mine.get({ labs: { 3: { case: { answer: 'no' } } } })], [true, 'no'])
const row3 = { nick: 'a', github: 'https://github.com/x/y', labs: { 3: { state: 'late', facts: { last: at }, review: { verdict: 'partial' }, case: { answer: 'no' } } } }
eq('lab look: drawn', pick(cell(mine, row3), LOOK), [ANSWER.no.emoji, 'some', '', at, '', 'red', '🟡', 'https://github.com/x/y'])
eq('lab look: as the site\'s own', pick(cell(mine, row3), LOOK), pick(cell(by['lab3.look'], row3), LOOK))
eq('lab look: no verdict — the state', cell(mine, { labs: { 3: { state: 'ok', facts: {}, case: {} } } }).text, '✅')
eq('lab look: the hover', cell(mine, row3).title.split('\n').slice(0, 3), ['Лаба 3: Мій огляд', `Вклався в строк: ${ANSWER.no.emoji} ${ANSWER.no.text}`, 'Стан: 🕒 пізно'])
eq('lab look: named by its parts', mine.about, 'Складена клітинка: Вклався в строк · Стан · Останній коміт до строку · Звіт агента · GitHub')
eq('lab look: of each lab its own', [by['f.mine.1'].parts.main[0].key, by['f.mine.5'].parts.sub.key], ['lab1.answer', 'lab5.last'])
eq('a lab\'s state leads as a plain choice', by['f.state.2'].type, 'enum')

// on a student: its own columns and a checkmark's «є нове» among the parts; the second of the big ones when the first is empty
const who = by['f.who']
const person = (more = {}) => ({ nick: 'a', name: 'Анна', seen: true, tg_linked: true, github: 'g', tg_username: 'anna', last_seen_at: at, attendance: { seen: 4 }, fields: {}, ...more })
eq('student look: what it is', pick(who, ['type', 'lab', 'about', 'cat']), ['enum', undefined, 'Свій опис', 'Свої'])
eq('student look: own choice big', pick(cell(who, person({ fields: { q: 'b' } })), LOOK), ['🔴', 'some', '', at, '+4', 'red', '', 'https://t.me/anna'])
eq('student look: the first empty — the second', pick(cell(who, person()), ['text', 'tone']), ['✅', ''])
eq('«+N»: tenths only under ten', [328.3, 0.44, 4, 0].map((seen) => cell(who, person({ attendance: { seen } })).late), ['+328', '+0.4', '+4', ''])
const fresh = person({ fields: { 'tg-done': true }, stamps: { 'tg-done': { at: '2026-12-01T10:00:00Z' } }, msg: { last: at } })
eq('student look: «є нове» as the mark', cell(who, fresh).mark, '✅')
eq('totals as the lead\'s', facets(who, [person({ fields: { q: 'a' } }), person({ fields: { q: 'a' } }), person()]).map((f) => [f.id, f.n]), [['a', 2]])
const led = (...main) => compose({ cell: { main }, field: { type: 'look' } }, { x: { key: 'x', name: 'X', type: 'number', get: () => null, off: 'порожня' }, y: { key: 'y', name: 'Y', type: 'number', get: () => 1 } })
eq('led by a column this site has nothing for: empty too, unless another stands in for it', [facets(led('x'), [person()]), led('x', 'y').off], [[], undefined])

// a part whose column is gone drops out; nothing big left — an empty text column
const gone = by['f.gone']
eq('part gone', [gone.type, Object.keys(gone.parts), gone.get({}), cell(gone, person()).text], ['text', ['sub'], null, '·'])

// a composite stands with «Свої» as any own column: said `spread`, or only where it is put
eq('in fields:', shown({ cols: ['fields:'], lab: 3 }, cols).map((c) => c.key), ['f.who', 'f.gone', 'f.q', 'f.tg-done'])

// which columns will do for a part
const ok = (k, key, scope = 'lab', self = '') => fits(slot(k), by[key], scope, self)
eq('late: numbers', [ok('late', 'lab3.late'), ok('late', 'lab3.answer'), ok('late', 'att')], [true, false, true])
eq('tone: choices with colours', [ok('tone', 'lab3.answer'), ok('tone', 'f.q'), ok('tone', 'group'), ok('tone', 'fio')], [true, true, false, false])
eq('mark: a sign', [ok('mark', 'lab3.review'), ok('mark', 'fio'), ok('mark', 'email'), ok('mark', 'last')], [true, true, false, false])
eq('link: an address', [ok('link', 'gh'), ok('link', 'tg'), ok('link', 'email')], [true, true, false])
eq('no composite, not itself, not «Студент»', [ok('main', 'lab3.look'), ok('main', 'f.who'), ok('main', 'f.plain', 'lab', 'plain'), ok('main', 'f.plain', 'lab', 'q'), ok('main', 'name')],
  [false, false, false, true, false])
eq('on a student: no lab\'s column', [ok('main', 'lab3.answer', 'student'), ok('main', 'reg', 'student'), ok('main', 'lab3.answer', 'lab')], [false, true, true])

// the composites a field is a part of — its «є нове» counts too: what its deletion would empty
eq('part of', [partOf(cols, 'q'), partOf(cols, 'tg-done'), partOf(cols, 'plain')], [['Хто'], ['Хто'], []])

// the form's shape and back; a draft on the rows: each unlike those before, the empty last
eq('toForm', toForm(fields[0].cell), { main: 'lab.answer', or: 'lab', sub: 'lab.last', late: '', tone: 'lab.answer', mark: 'lab.review', link: 'gh' })
eq('toForm of nothing', toForm(null), { main: '', or: '', sub: '', late: '', tone: '', mark: '', link: '' })
eq('toCell', [toCell(toForm(fields[0].cell)), toCell({ ...toForm(null), or: 'reg' }).main, toCell({ ...toForm(null), main: 'reg', or: 'reg' }).main],
  [{ main: ['lab.answer', 'lab'], sub: 'lab.last', late: '', tone: 'lab.answer', mark: 'lab.review', link: 'gh' }, ['reg'], ['reg']])
const form = { title: ' Проба ', scope: 'lab', cell: { ...toForm(null), main: 'lab.answer', tone: 'lab.answer' } }
const d = draft(form, by, 3)
eq('draft', [d.title, d.lab, d.type, d.parts.main[0].key], ['Проба', 3, 'enum', 'lab3.answer'])
const rows = ['yes', undefined, 'yes', 'no', 'ask', 'wait'].map((a, i) => ({ nick: `n${i}`, name: `S${i}`, labs: { 3: { case: { answer: a } } } }))
const shots = samples(d, rows)
eq('samples', shots.map((v) => [v.text, v.tone, v.title.split('\n')[0]]), [['✅', 'green', 'S0'], ['❌', 'red', 'S3'], ['❓', 'yellow', 'S4'], ['·', '', 'S1']])
eq('draft on a student: no lab', draft({ title: '', scope: 'student', cell: { ...toForm(null), main: 'reg' } }, by, 3).lab, 0)

console.log(bad ? `FAILED ${bad}/${n}` : `ok ${n}/${n}`)
process.exit(bad ? 1 : 0)
