// Smoke: a view by a request in words (T475) — the items an answer brings laid over the base (build), which base (baseOf),
// what is already there (have), the tick at the start (pre), an item in words (say), «або» in the base (orJoined).
// Run: node core/ui/tests/smoke_view_ask.mjs
import { pathToFileURL } from 'node:url'
import { resolve } from 'node:path'

const ui = resolve(import.meta.dirname, '..')
const u = (p) => pathToFileURL(resolve(ui, p)).href
const A = await import(u('viewAsk.js'))
const V = await import(u('tableViews.js'))

let n = 0, bad = 0
const eq = (name, got, want) => { n++; const a = JSON.stringify(got), b = JSON.stringify(want); if (a !== b) { bad++; console.log(`FAIL ${name}\n  got  ${a}\n  want ${b}`) } }

// columns to play with
const opts = { ok: { emoji: '✅', text: 'вчасно' }, miss: { emoji: '❌', text: 'не вклався' } }
const ways = { def: { emoji: '🛡', text: 'захист' }, self: { emoji: '🧑', text: 'сам' } }
const mk = (key, type, short, name, more = {}) => ({ key, type, short, name, title: name, get: (r) => r[key], ...more })
const plain = [mk('name', 'text', 'Студент', 'Студент'), mk('group', 'text', '👥', 'Група'), mk('email', 'text', '📧', 'Пошта'), mk('bot', 'bool', '🤖', 'Бот'),
  mk('commits', 'number', 'Σ', 'Комітів'), mk('msg.last', 'date', '✉️', 'Останнє'), mk('way', 'enum', '🛡', 'Шлях', { options: ways }),
  mk('lab1', 'lab', '📅', 'Стан', { lab: 1, options: opts }), mk('lab2', 'lab', '📅', 'Стан', { lab: 2, options: opts }),
  mk('lab1.before', 'number', '⎇←', 'До', { lab: 1 }), mk('lab2.before', 'number', '⎇←', 'До', { lab: 2 }),
  mk('f.q.2', 'enum', '✨', 'Якість', { lab: 2, own: true, options: {} }), mk('f.z.2', 'text', 'Z', 'Зауваження', { lab: 2, own: true }),
  mk('poll.a', 'poll', 'P', 'Опит А', { poll: {}, tags: ['лаба 2'], options: {} }), mk('poll.b', 'poll', 'Q', 'Опит Б', { poll: {}, tags: ['lab2'], options: {} })]
const bricks = { core: { slug: 'core', kind: 'cols', part: { cols: 'commits,msg.last' } }, g1: { slug: 'g1', kind: 'group', part: { group: 'way,group' } } }
const cols = Object.assign(plain, { bricks })
// what a brick opens into is the engine's to know (T474): where it does not yet, those two checks wait
const opens = V.shown(V.readState({}, { cols: 'b:core' }, bricks), cols).some((c) => c.key === 'commits')

const col = (key, op = 'add', more = {}) => ({ kind: 'col', op, key, ok: true, ...more })
const flt = (op, alts) => ({ kind: 'filter', op, ok: true, alts: alts.map(([key, spec, not = false]) => ({ key, spec, not })) })
const build = (base, items, lab = 2) => A.build(base, items, cols, lab)

// «this lab» — a lab item says it; the lab of now opens the families and is not pinned into the look
eq('lab item', build({ cols: 'bot,lab' }, [{ kind: 'lab', n: 1 }]), { cols: 'bot,lab', group: 'group', lab: '1' })
eq('lab of now not pinned', build({ cols: 'bot,lab' }, []), { cols: 'bot,lab', group: 'group' })

// a column of the base's lab is not «вже є» once the lab item taken turns the view to another lab
const to1 = [{ kind: 'lab', n: 1, ok: true }]
eq('have — by the lab the items make', [A.have({ cols: 'lab', lab: '2' }, col('lab2'), cols), A.have(A.turned({ cols: 'lab', lab: '2' }, to1), col('lab2'), cols),
  A.have(A.turned({ cols: 'lab', lab: '2' }, to1), col('lab1'), cols), A.turned({ cols: 'lab' }, [])], [true, false, true, { cols: 'lab' }])
eq('lab turned, the column of the old lab beside', build({ cols: 'bot,lab', lab: '2' }, [...to1, col('lab2')]), { cols: 'bot,lab,lab2', group: 'group', lab: '1' })

// a lab item on a view that never says «this lab», or is of that lab already, changes nothing
const lab = (n) => ({ kind: 'lab', n, ok: true })
eq('have — a lab item', [A.have({ cols: 'bot,lab1' }, lab(2), cols), A.have({ cols: 'bot,lab', lab: '2' }, lab(2), cols), A.have({ cols: 'bot,lab', lab: '2' }, lab(1), cols),
  A.have({ cols: 'bot,lab' }, lab(1), cols), A.have({ cols: 'bot', 'f.lab.before': '>3', lab: '1' }, lab(2), cols)], [true, true, false, false, false])

// columns
eq('col add', build({ cols: 'bot' }, [col('email')]), { cols: 'bot,email', group: 'group' })
eq('col add — shown as «this lab»', build({ cols: 'bot,lab' }, [col('lab2')]), { cols: 'bot,lab', group: 'group' })
eq('col add — in a family', build({ cols: 'polls:lab' }, [col('poll.b')]), { cols: 'polls:lab', group: 'group' })
eq('col add — a family by name', build({ cols: 'bot' }, [col('fields:lab')]), { cols: 'bot,fields:lab', group: 'group' })
eq('col add — the family already', build({ cols: 'polls:lab' }, [col('polls:lab2')]), { cols: 'polls:lab', group: 'group' })
eq('col drop', build({ cols: 'bot,email' }, [col('bot', 'drop')]), { cols: 'email', group: 'group' })
eq('col drop — «Студент»', build({ cols: 'bot' }, [col('name', 'drop')]), { cols: '-name,bot', group: 'group' })
eq('col drop — out of polls', build({ cols: 'bot,polls:lab' }, [col('poll.a', 'drop')]), { cols: 'bot,poll.b', group: 'group' })
eq('col drop — out of fields', build({ cols: 'fields:lab' }, [col('f.q.2', 'drop')]), { cols: 'f.z.lab', group: 'group' })
eq('col drop — a family by name', build({ cols: 'bot,polls:lab' }, [col('polls:lab', 'drop')]), { cols: 'bot', group: 'group' })
eq('col drop — the family said absolute', build({ cols: 'bot,polls:lab' }, [col('polls:lab2', 'drop')]), { cols: 'bot', group: 'group' })
eq('col drop — not there', build({ cols: 'bot' }, [col('email', 'drop')]), { cols: 'bot', group: 'group' })

// the filter
eq('filter add — plain', build({ cols: 'bot', 'f.bot': '1' }, [flt('add', [['group', '=ПЗПІ-25-2']])]),
  { cols: 'bot', group: 'group', 'f.bot': '1', 'f.group': '=ПЗПІ-25-2' })
eq('filter add — alternatives, «не»', build({ cols: 'bot', 'f.bot': '1' }, [flt('add', [['group', '=a'], ['commits', '>3', true]])]),
  { cols: 'bot', group: 'group', w: 'bot=1;group==a|!commits=>3' })
eq('filter add — on «або» (w)', build({ cols: 'bot', w: 'any;bot=1;commits=>3' }, [flt('add', [['group', '=x']])]),
  { cols: 'bot', group: 'group', w: 'any;bot=1;commits=>3;group==x' })
eq('filter add — the same row stands', build({ cols: 'bot', 'f.group': '=a' }, [flt('add', [['group', '=a']])]), { cols: 'bot', group: 'group', 'f.group': '=a' })
eq('filter drop — out of a row', build({ cols: 'bot', w: 'bot=1|commits=>3;group==x' }, [flt('drop', [['commits', '']])]),
  { cols: 'bot', group: 'group', 'f.bot': '1', 'f.group': '=x' })
eq('filter drop — «this lab» said absolute', build({ cols: 'bot', 'f.lab': 'ok' }, [flt('drop', [['lab2', '']])]), { cols: 'bot', group: 'group' })
eq('filter drop — the last of «або»', build({ cols: 'bot', w: 'any;bot=1' }, [flt('drop', [['bot', '']])]), { cols: 'bot', group: 'group' })

// groups and the order: replaced; a brick's name stays until its kind is replaced
eq('group set', build({ cols: 'bot' }, [{ kind: 'group', op: 'set', ok: true, keys: ['way', 'group'] }]), { cols: 'bot', group: 'way,group' })
eq('group none', build({ cols: 'bot' }, [{ kind: 'group', op: 'set', ok: true, keys: [] }]), { cols: 'bot', group: '-' })
eq('sort set', build({ cols: 'bot', sort: 'bot' }, [{ kind: 'sort', op: 'set', ok: true, keys: ['-msg.last'] }]), { cols: 'bot', group: 'group', sort: '-msg.last' })

// bricks of the base are kept as they are named
eq('brick col kept', build({ cols: 'bot,b:core' }, [col('email')]), { cols: 'bot,b:core,email', group: 'group' })
if (opens) eq('brick col — its column is there', build({ cols: 'bot,b:core' }, [col('commits')]), { cols: 'bot,b:core', group: 'group' })
eq('brick group kept by a sort', build({ cols: 'bot', group: 'b:g1' }, [{ kind: 'sort', op: 'set', ok: true, keys: ['bot'] }]), { cols: 'bot', group: 'b:g1', sort: 'bot' })
eq('brick group replaced', build({ cols: 'bot', group: 'b:g1' }, [{ kind: 'group', op: 'set', ok: true, keys: ['way'] }]), { cols: 'bot', group: 'way' })

// the whole of an answer, in order
const all = [{ kind: 'lab', n: 2 }, col('email'), col('bot', 'drop'), flt('add', [['way', 'def']]), { kind: 'group', keys: ['way'] }, { kind: 'sort', keys: ['-msg.last'] }]
eq('all kinds', build({ cols: 'bot,lab', sort: 'commits' }, all), { cols: 'lab,email', group: 'way', sort: '-msg.last', lab: '2', 'f.way': 'def' })

// the base
const items = [{ id: 'i1', kind: 'base', slug: 'due3', ok: true }, { id: 'i2', kind: 'col', op: 'add', key: 'email', ok: true }]
const open = { slug: 'all', query: { cols: 'bot' } }
const views = [{ slug: 'due3', query: { cols: 'lab', lab: '3' } }, { slug: 'all', query: { cols: 'commits' } }]
eq('base — another view, saved', A.baseOf(items, ['i1'], open, views), { slug: 'due3', query: { cols: 'lab', lab: '3' } })
eq('base — taken off: the screen', A.baseOf(items, ['i2'], open, views), open)
eq('base — not ok: the screen', A.baseOf([{ ...items[0], ok: false }], ['i1'], open, views), open)
eq('base — the view open: the screen', A.baseOf([{ ...items[0], slug: 'all' }], ['i1'], open, views), open)
eq('base — a view gone: the screen', A.baseOf([{ ...items[0], slug: 'gone' }], ['i1'], open, views), open)
eq('base — no base item', A.baseOf(items.slice(1), ['i2'], open, views), open)
const scratch = A.baseOf([{ ...items[0], slug: '' }], ['i1'], open, views)
eq('base — from scratch, on the view open', scratch, { slug: 'all', query: A.SCRATCH })
eq('from scratch + a column', build(scratch.query, [col('email')]), { cols: 'email', group: '-' })

// already there; «або» in the base
eq('have', [A.have({ cols: 'bot' }, col('bot'), cols), A.have({ cols: 'bot' }, col('email'), cols), A.have({ cols: 'lab' }, col('lab2'), cols, 2),
  A.have({ cols: 'bot' }, col('bot', 'drop'), cols), A.have({ 'f.group': '=a' }, flt('add', [['group', '=a']]), cols),
  A.have({ 'f.group': '=a' }, flt('add', [['group', '=b']]), cols)], [true, false, true, false, true, false])
const grp = (keys) => ({ kind: 'group', keys, ok: true }), ord = (keys) => ({ kind: 'sort', keys, ok: true })
eq('have — the groups and the order as they are', [A.have({ cols: 'bot' }, grp(['group']), cols), A.have({ cols: 'bot', group: '-' }, grp(['group']), cols),
  A.have({ cols: 'bot', group: '-' }, grp([]), cols), A.have({ cols: 'bot', sort: '-commits' }, ord(['-commits']), cols),
  A.have({ cols: 'bot', sort: '-commits' }, ord(['commits']), cols), A.have({ cols: 'bot' }, ord([]), cols)], [true, false, true, true, false, true])
if (opens) eq('have — a column of a brick', A.have({ cols: 'b:core' }, col('msg.last'), cols), true)
eq('orJoined', [A.orJoined({ w: 'any;bot=1;commits=>3' }, [flt('add', [['group', '=a']])]), A.orJoined({ w: 'any;bot=1;commits=>3' }, [col('email')]),
  A.orJoined({ 'f.bot': '1' }, [flt('add', [['group', '=a']])])], [true, false, false])

// the tick at the start
const it = (more) => ({ kind: 'col', ok: true, said: true, sure: true, ...more })
eq('pre', [A.pre(it()), A.pre(it({ sure: false })), A.pre(it({ said: false })), A.pre(it({ ok: false })), A.pre({ kind: 'unknown', ok: false, said: true, sure: false })],
  [true, false, false, false, false])

// an item in words
const byKey = V.index(cols)
const c2 = (id) => V.colOf(id, byKey, 2)
const say = (i) => A.say(i, c2)
eq('say — a lab named by number', [say(col('lab2.before')), say(col('lab.before')), say(col('f.q.2')), say({ kind: 'sort', keys: ['-lab1'] })],
  ['＋ колонка: ⎇← До (лаба 2)', '＋ колонка: ⎇← До', '＋ колонка: ✨ Якість (лаба 2)', 'порядок: 📅 Стан (лаба 1) ↓'])
eq('say', [say({ kind: 'base', slug: 'due3', name: '🏁 Дедлайн 3' }), say({ kind: 'base', slug: '' }), say({ kind: 'lab', n: 3 }),
  say(col('email')), say(col('polls:lab', 'drop', { name: 'Опитування лаби' })), say(col('zzz', 'add', { name: 'Ззз' })),
  say(flt('add', [['group', '=ПЗПІ-25-2']])), say(flt('add', [['group', '=ПЗПІ-25-2'], ['bot', '1', true]])), say(flt('add', [['way', 'def,-'], ['msg.last', '^14']])),
  say(flt('drop', [['group', ''], ['bot', '']])), say({ kind: 'group', keys: ['way', 'group'] }), say({ kind: 'group', keys: [] }),
  say({ kind: 'sort', keys: ['-msg.last', 'lab.before'] }), say({ kind: 'sort', keys: [] }), say({ kind: 'unknown', why: 'такої колонки нема' })],
['основа: 🏁 Дедлайн 3', 'з нуля', 'ця лаба: 3', '＋ колонка: 📧 Пошта', '− колонка: Опитування лаби', '＋ колонка: Ззз',
  'фільтр: 👥 Група — ПЗПІ-25-2', 'фільтр: 👥 Група — ПЗПІ-25-2 або не 🤖 Бот — так', 'фільтр: 🛡 Шлях — 🛡 ∅ або ✉️ Останнє — давніше 14 дн.',
  'зняти фільтр: 👥 Група, 🤖 Бот', 'групи: 🛡 Шлях → 👥 Група', 'без груп', 'порядок: ✉️ Останнє ↓, ⎇← До ↑', 'без сортування', 'не зрозумів: такої колонки нема'])

console.log(`${n - bad}/${n} PASS`)
process.exit(bad ? 1 : 0)
