// Smoke: how /table draws its cells (T470 §4–§5) — the composite «Огляд» of both sites, an own checkmark with its day and
// «є нове», what a click on it writes, a link by its icon, a bare day with no hour, a checkmark's own sign, a quiet value;
// where a cell breaks, the biggest of many totals (T510); the picked rows. Run: node core/ui/tests/smoke_cells.mjs
import { useSite } from '../tools/catalogBuild.mjs'
import { ANSWER } from '../dueCase.js'
import { fmtWhen } from '../labs.js'
import { dayMonth } from '../table.js'
import { cell, flip, isLong, subParts } from '../tableCell.js'
import { few } from '../tableFew.js'
import { allColumns } from '../tableName.js'
import { index } from '../tableViews.js'

let n = 0, bad = 0
const eq = (name, got, want) => { n++; const a = JSON.stringify(got), b = JSON.stringify(want); if (a !== b) { bad++; console.log(`FAIL ${name}\n  got  ${a}\n  want ${b}`) } }
const pick = (o, keys) => keys.map((k) => o[k])
const LOOK = ['text', 'cls', 'sub', 'subAt', 'late', 'tone', 'mark', 'link', 'linkIcon']
const labs = [1, 2, 3, 4, 5].map((l) => ({ n: l, deadlines: [] }))
const field = (key, type, more = {}) => ({ key, title: key, emoji: '', type, scope: 'student', options: [], ...more })

// python: the verdict big, the last commit under it, the agent's report and the repository aside; no verdict — the state
await useSite('python')
const fields = [field('tg-done', 'bool', { title: 'Telegram оброблено', emoji: '📭', watch: 'msg.last' }), field('mail', 'bool'), field('site', 'link'), field('old', 'text')]
const by = index(allColumns({ labs, polls: [], fields }))
const at = '2026-12-10T12:00:00Z'
const lab3 = (c) => ({ nick: 'a', github: 'https://github.com/x/y', labs: { 3: { state: 'late', facts: { last: at }, review: { verdict: 'partial' }, ...c } } })
const full = cell(by['lab3.look'], lab3({ case: { answer: 'no' } }))
eq('py look', pick(full, LOOK), [ANSWER.no.emoji, 'some', '', at, '', 'red', '🟡', 'https://github.com/x/y', '🐙'])
eq('py look hover', full.title.split('\n'), ['Лаба 3: огляд', `Вклався в строк: ${ANSWER.no.emoji} ${ANSWER.no.text}`, 'Стан: 🕒 пізно', `Останній коміт до строку: ${fmtWhen(at)}`,
  'Звіт агента: 🟡 частково', 'GitHub: https://github.com/x/y'])
eq('py look: no verdict — the state', pick(cell(by['lab3.look'], { labs: { 3: { state: 'ok', facts: {}, case: {} } } }), LOOK), ['✅', 'some', '', '', '', 'green', '', '', '🐙'])

// own checkmark: «✓ day», something new — «є нове» and the warning; its line under kept while it watches a date
const set = '2026-12-20T10:00:00Z'
const tg = by['f.tg-done']
const row = (v, last, stamp) => ({ nick: 'a', fields: { 'tg-done': v }, msg: { last }, ...(stamp ? { stamps: { 'tg-done': { at: stamp, by: 'teacher' } } } : {}) })
const fresh = cell(tg, row(true, '2026-12-21T08:00:00Z', set))
eq('check, news', pick(fresh, ['text', 'cls', 'sub', 'keep']), [`✓ ${dayMonth(set)}`, 'news', 'є нове', true])
eq('check, news hover', fresh.title.split('\n'), ['Telegram оброблено', `позначив teacher · ${fmtWhen(set)}`, `нове: Останнє повідомлення ${fmtWhen('2026-12-21T08:00:00Z')}`])
eq('check, nothing new', pick(cell(tg, row(true, '2026-12-19T08:00:00Z', set)), ['text', 'cls', 'sub']), [`✓ ${dayMonth(set)}`, 'tick', ''])
eq('check, no stamp', pick(cell(tg, row(true)), ['text', 'cls']), ['✓', 'tick'])
eq('check empty: the line kept', pick(cell(tg, row(null)), ['text', 'cls', 'keep']), ['·', 'none', true])
eq('check not watching: no line kept', cell(by['f.mail'], { fields: { mail: true } }).keep, false)
eq('flip', [flip(tg, row(null)), flip(tg, row(true, '2026-12-19T08:00:00Z', set)), flip(tg, row(true, '2026-12-21T08:00:00Z', set)),
  flip(by['lab2.asked'], { labs: { 2: { mark: { asked: true } } } }), flip(by['lab2.asked'], { labs: { 2: { mark: {} } } })],
[{ value: true }, { value: null }, { value: true, touch: true }, { value: false }, { value: true }])
eq('own text: who changed it', cell(by['f.old'], { fields: { old: 'x' }, stamps: { old: { at: set, by: 'teacher' } } }).title.split('\n').at(-1), `змінив teacher · ${fmtWhen(set)}`)
eq('own text, no stamp: as it was', cell(by['f.old'], { fields: { old: 'x' } }).title, 'old\nx')

// a link by its icon, 🔗 without one; a bare day without an hour; a checkmark's own sign and colour; a quiet value
eq('link icon', [cell(by.gh, { github: 'https://g' }).text, cell(by['f.site'], { fields: { site: 'https://s' } }).text], ['🐙', '🔗'])
eq('bare day', cell(by.firstc, { repo: { first: '2026-12-20' } }).title.split('\n').at(-1), fmtWhen('2026-12-20', true))
eq('mark, tone', pick(cell(by.lost, { lost: { why: ['мовчить'] } }),['text', 'cls']), ['🧭', 'tone-orange'])
eq('dim', [cell(by.way, { way: { word: 'def', from: 'plan' } }).dim, cell(by.way, { way: { word: 'def', from: 'def', fact: true } }).dim], [true, false])

// «no» by a sign of its own, a brand's sign for a nick, a number that does not count over the bold one that does
eq('no', [cell(by.bot, { tg_linked: false }), cell(by.bot, { tg_linked: true })].map((v) => [v.text, v.cls, v.title.includes('бот не привʼязаний')]), [['🚫', 'no', true], ['✅', 'yes', false]])
const chat = cell(by.tg, { tg_username: 'a_nick_of_over_16_letters' })
eq('logo', [chat.logo, chat.link, chat.title.split('\n').at(-1), isLong(chat), cell(by.tg, {}).text], ['tg', 'https://t.me/a_nick_of_over_16_letters', '@a_nick_of_over_16_letters', false, '·'])
const cap = { title: 't', name: 't', type: 'number', get: () => 69, show: (v, r) => r.bare, moot: () => true, sub: () => ({ pre: 'зарах. 62 · стеля ', strong: '69' }) }
const capped = cell(cap, { bare: 84 })
eq('moot, bold under', [...pick(capped, ['text', 'moot', 'sub', 'subPre', 'subStrong', 'subAt']), capped.title], ['84', true, 'зарах. 62 · стеля 69', 'зарах. 62 · стеля ', '69', '', 't\nзарах. 62 · стеля 69'])
eq('moot in a composite: the number that counts', cell({ title: 'x', parts: { main: [cap] } }, { bare: 84 }).text, '69')

// ods: the points big (no points — the answers), the day handed in and «+N» days late, the defence and the notebook aside
await useSite('ods')
const ods = index(allColumns({ labs, polls: [], fields: [] }))
const v3 = (v, due = at) => ({ nick: 'a', variants: { 3: v }, labs: { 3: { due, mark: null } } })
const handed = { points: 14, ok: 2, total: 3, attempts: 1, checked_at: at, late_days: 3, way: 'live', notebook: 'https://colab/x' }
const ol = cell(ods['lab3.look'], v3(handed))
eq('ods look', pick(ol, [...LOOK, 'num']), ['14', 'some', '', at, '+3', 'orange', '🎤', 'https://colab/x', '📓', true])
eq('ods look hover', ol.title.split('\n')[1], 'Бали: 14')
eq('ods look: answers, on time', pick(cell(ods['lab3.look'], v3({ ok: 3, total: 3, attempts: 1 })), LOOK), ['✅', 'some', '', '', '', 'green', '', '', '📓'])
eq('ods look: no deadline — no colour', cell(ods['lab3.look'], v3({ ok: 3, total: 3, attempts: 1 }, null)).tone, '')
eq('ods look: empty', pick(cell(ods['lab3.look'], v3(undefined)), [...LOOK, 'title']), ['·', 'none', '', '', '', '', '', '', '📓', 'Лаба 3: огляд'])

// where a cell breaks (T510): the line under — between its parts, the sign stays with the part before it; a long text
eq('sub parts', ['комітів: 14, за добу до строку 4', 'частково 20 · нема 36', '34 з 59, частково 25', '↗ може зрости · не надіслано, бачить 85'].map(subParts),
  [['комітів: 14,', 'за добу до строку 4'], ['частково 20 ·', 'нема 36'], ['34 з 59,', 'частково 25'], ['↗ може зрости ·', 'не надіслано,', 'бачить 85']])
eq('sub parts: nothing to break by', ['з 14', '4/6', 'на 1,5 дня', 'без 🤖 🐙', 'кома в кінці,'].map((x) => subParts(x).length), [1, 1, 1, 1, 1])
const text = (value, more = {}) => cell({ title: 't', type: 'text', get: () => value, ...more }, {})
eq('long: a text over 16 letters', ['репозиторій пуст', 'репозиторій порожній', '', null].map((x) => isLong(text(x))), [false, true, false, false])
eq('long: an answer said by a word, not a row of signs', [['a', 'b'], Array(8).fill('b')].map((ids) => isLong(text(ids, { type: 'multi', options: { a: { emoji: '', text: 'на наступному тижні' }, b: { emoji: '🕒', text: '' } } }))), [true, false])
eq('long: not a date, a poll’s answers, a composite', [isLong(cell(by.last, { last_seen_at: at })), isLong({ text: 'x'.repeat(20), parts: [] }), isLong({ text: 'x'.repeat(20), look: true })], [false, false, false])
// the biggest of many totals, in their own order; the answers the filter keeps go first
const sums = [3, 9, 1, 7, 8].map((k) => ({ id: `s${k}`, n: k }))
eq('few', [few(sums).map((f) => f.n), few(sums.slice(1)).map((f) => f.n), few(sums.map((f) => ({ ...f, on: f.n === 1 }))).map((f) => f.n)], [[9, 7, 8], [9, 1, 7, 8], [9, 1, 8]])

// the picked rows
const { selection } = await import('../tableSel.js')
const s = selection()
const order = ['a', 'b', 'c', 'd', 'e']
s.toggle('b')
s.range(order, 'd')
eq('range', [...s.nicks], ['b', 'c', 'd'])
s.toggle('c')
eq('toggle off', [...s.nicks, s.has('c')], ['b', 'd', false])
eq('among the shown', [s.among('b', [{ nick: 'a' }, { nick: 'b' }, { nick: 'd' }]).map((r) => r.nick), s.among('a', [{ nick: 'a' }])], [['b', 'd'], []])
s.clear()
s.range(order, 'c')
eq('range with none before — one', [...s.nicks], ['c'])
s.all(order)
eq('all', s.nicks.size, 5)
s.clear()
eq('clear', [s.nicks.size, s.last], [0, ''])

console.log(bad ? `${bad} of ${n} failed` : `ok ${n}/${n}`)
process.exit(bad ? 1 : 0)
