// Smoke: the columns of /table (T470) — the catalogs of both sites built from their site.js and fresh on disk, the rules
// they keep, what finish() adds: the icon and the word, a composite cell's parts, an own column's stamp and «є нове».
// Run: node core/ui/tests/smoke_cols.mjs
import { build, faults, useSite } from '../tools/catalogBuild.mjs'
import { facets } from '../table.js'
import { columns, finish, words } from '../tableCols.js'
import { allColumns } from '../tableName.js'
import { index, shown } from '../tableViews.js'

let n = 0, bad = 0
const eq = (name, got, want) => { n++; const a = JSON.stringify(got), b = JSON.stringify(want); if (a !== b) { bad++; console.log(`FAIL ${name}\n  got  ${a}\n  want ${b}`) } }
const keys = (list) => list.map((c) => c?.key)

// the catalogs: built, no rule broken, the files on disk are these
for (const name of ['python', 'ods']) {
  const c = await build(name)
  eq(`${name}: rules`, c.bad, [])
  eq(`${name}: file fresh (node core/ui/tools/catalog.mjs)`, c.fresh, true)
  eq(`${name}: every column explained`, c.cols.filter((x) => !x.about).map((x) => x.key), [])
}

// the rules catch what they are for
const mk = (key, short, more = {}) => ({ key, name: key, short, cat: 'Профіль', about: 'досить довгий опис колонки', ...more, ...words(short) })
const broken = [mk('a', '🎓 Пари', { fam: 'att' }), mk('b', '🎓 Захист'), mk('c', 'Без значка'), mk('d', '🔭 Огляд', { about: 'коротко', twin: 'zz', cell: { main: ['a', 'nope'], tone: () => 'red' } })]
eq('faults', faults(broken, [...broken, broken[0]]), ['a: ключ двічі', 'c: short «Без значка» — не «значок слово»', 'd: about коротший за 15 знаків',
  'd: twin zz — такої колонки нема', 'd: cell → nope — такої колонки нема', 'значок 🎓 — у кількох родинах: att, b'])

// the icon over the word
eq('words', [words('🏁 Вклався'), words('Студент'), words('☑️ Обовʼязкові'), words('✔/6'), words('🐢 Днів пізно')],
  [{ icon: '🏁', word: 'Вклався' }, { icon: '', word: 'Студент' }, { icon: '☑️', word: 'Обовʼязкові' }, { icon: '', word: '✔/6' }, { icon: '🐢', word: 'Днів пізно' }])

// python: the lab at a glance, said of its own lab; the own fields
await useSite('python')
const field = (key, type, more = {}) => ({ key, title: key, emoji: '', type, scope: 'student', options: [], ...more })
const fields = [field('tg-done', 'bool', { title: 'Telegram оброблено', emoji: '📭', about: 'Листування прочитано до дати галочки', watch: 'msg.last', spread: false }),
  field('mail', 'bool'), field('q', 'text', { scope: 'lab' }), field('site', 'link', { spread: true }), field('old', 'text')]
const data = { labs: [1, 2, 3, 4, 5].map((l) => ({ n: l, deadlines: [] })), polls: [], fields }
const cols = allColumns(data)
const by = index(cols)
const look = by['lab3.look']
eq('python icon, word', [by['lab3.answer'].icon, by['lab3.answer'].word, by.name.icon, by.name.word], ['🏁', 'Вклався', '', 'Студент'])
eq('python look parts', [keys(look.parts.main), look.parts.sub.key, look.parts.mark.key, look.parts.link.key, typeof look.parts.tone, 'late' in look.parts],
  [['lab3.answer', 'lab3'], 'lab3.last', 'lab3.review', 'gh', 'function', false])
eq('python look tone', [look.parts.tone({ labs: { 3: { state: 'ok', case: { answer: 'no' } } } }), look.parts.tone({ labs: { 3: { state: 'ok', case: {} } } })], ['red', 'green'])
eq('python: nothing off', cols.filter((c) => c.off).length, 0)
eq('python dim, mark, src', [by.way.dim({ way: { from: 'plan' } }), by.way.dim({ way: { from: 'def', fact: true } }), by.lost.mark, by.llm.src, by.grade.src, by.risk.src],
  [true, false, '🧭', 'ai', 'hand', 'auto'])
const ext = (until, due, base) => by['lab2.ext'].get({ labs: { 2: { mark: { until }, due, base } } })
eq('extension only in force', [ext('2026-12-20', '2026-12-20', '2026-12-10'), ext('2026-12-01', '2026-12-10', '2026-12-10')], ['until', null])
eq('a part with no column drops out', keys(finish([{ key: 'x', short: '🔭 X', cell: { main: ['lab.nope', 'y'], sub: 'nope', tone: (r) => r } }, { key: 'y', short: '🧪 Y' }])[0].parts.main), ['y'])

// own columns: «значок назва», the field's about, src hand, a family each, a link, a stamp by the cell's name
const tg = by['f.tg-done']
eq('own words', [tg.short, tg.icon, tg.about, tg.src, tg.fam, by['f.old'].short, by['f.old'].about, by['f.site'].type],
  ['📭 Telegram оброблено', '📭', 'Листування прочитано до дати галочки', 'hand', 'f.tg-done', 'old', 'Своя колонка: текст', 'link'])
const at = '2026-12-20T10:00:00Z'
const row = (v, last, stamp) => ({ fields: { 'tg-done': v }, msg: { last }, ...(stamp ? { stamps: { 'tg-done': { at: stamp, by: 'teacher' } } } : {}) })
eq('stamp', [tg.stamp(row(true, null, at)), tg.stamp(row(true)), by['f.q.3'].stamp({ stamps: { 'q.3': { at, by: 'x' } } })], [{ at, by: 'teacher' }, null, { at, by: 'x' }])
eq('news', [tg.news(row(true, '2026-12-21T08:00:00Z', at)), tg.news(row(true, '2026-12-19T08:00:00Z', at)), tg.news(row(true, '2026-12-21T08:00:00Z')),
  tg.news(row(false, '2026-12-21T08:00:00Z', at)), tg.watch.key], [true, false, false, false, 'msg.last'])
const fresh = by['f.tg-done.new']
eq('the companion', [fresh.type, fresh.own, fresh.edit, fresh.short, fresh.fam, fresh.about, fresh.get === tg.news, 'news' in by['f.mail']],
  ['bool', undefined, undefined, '🆕 Нове: Telegram оброблено', 'f.tg-done', 'Після позначки зʼявилось нове: дата в колонці „Останнє повідомлення“ пізніша за галочку', true, false])
eq('fields: opens the spread ones, no companion', keys(shown({ cols: ['fields:'], lab: 0 }, cols)), ['f.mail', 'f.site', 'f.old'])
eq('fields:lab opens on the lab', keys(shown({ cols: ['fields:lab'], lab: 2 }, cols)), ['f.q.2'])
eq('a bare watch field — no companion without the column', keys(columns({ ...data, fields: [field('x', 'bool', { watch: 'nope' })] }).filter((c) => c.key.startsWith('f.'))), ['f.x'])

// ods: its own look and «Вчасно», the platform's lab columns that read repositories — off
await useSite('ods')
const ods = index(allColumns({ ...data, fields: [] }))
const ol = ods['lab3.look']
eq('ods look parts', [keys(ol.parts.main), ol.parts.sub.key, ol.parts.late.key, ol.parts.tone.key, ol.parts.mark.key, ol.parts.link.key],
  [['lab3.points', 'lab3.ok'], 'lab3.checked', 'lab3.late_days', 'lab3.timely', 'lab3.way', 'lab3.nb'])
const due = { due: '2026-12-10', mark: null }
const timely = (v, c = due) => ods['lab1.timely'].get({ variants: { 1: v }, labs: { 1: c } })
eq('ods timely', [timely({ late_open: true, late_days: 4 }), timely({ late_days: 2, attempts: 1 }), timely({ attempts: 1 }), timely({}), timely(undefined)], ['none', 'late', 'ok', null, null])
const open = (until) => ({ due: '2026-12-10', mark: { open: true, until } })
eq('ods timely: no deadline — nothing', [timely({ attempts: 1 }, { due: null, mark: null }), timely({ attempts: 1 }, open(null)), timely({ attempts: 1 }, open('2026-12-10'))], [null, null, 'ok'])
const card = (v) => ({ variants: { 1: { points: null, attempts: 0, ok: 0, ...v } } })
const handed = [card({ points: 14, attempts: 1, ok: 3 }), card({ attempts: 2, ok: 2 }), card({ attempts: 1 }), card({}), { variants: {} }]
eq('ods look: the points, else the answers right', handed.map(ods['lab1.look'].get), [14, 2, 0, null, null])
eq('ods look: filled, not Σ', facets(ods['lab1.look'], handed), [{ id: '', text: '', n: 3 }])
eq('ods off', ['lab1', 'lab1.answer', 'lab1.kind', 'lab1.due', 'lab1.note'].map((k) => !!ods[k].off), [true, true, true, false, false])
eq('ods dim and mark', [ods.way.dim({ way: { intent: true } }), ods.way.dim({ way: {} }), ods.lost.mark, ods.lost.tone], [true, false, '🧭', 'orange'])
eq('ods: no lab.last, no repo', [!!ods['lab1.last'], !!ods.gh], [false, false])

console.log(bad ? `${bad} of ${n} failed` : `ok ${n}/${n}`)
process.exit(bad ? 1 : 0)
