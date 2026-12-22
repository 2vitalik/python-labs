// Smoke: the bricks of views without a screen (T474) — a look that names bricks read and written back, what the names open
// into, «this lab» inside a brick, the filter with a brick as a condition, a name written out («відвʼязати»), a part of
// the look cut out to be a brick, the change in words.
// Run: node core/ui/tests/smoke_bricks.mjs
import { pathToFileURL } from 'node:url'
import { resolve } from 'node:path'

const ui = resolve(import.meta.dirname, '..')
const u = (p) => pathToFileURL(resolve(ui, p)).href
const V = await import(u('tableViews.js'))
const W = await import(u('tableWhere.js'))
const B = await import(u('bricks.js'))
const L = await import(u('brickLook.js'))
const D = await import(u('tableDiff.js'))
const F = await import(u('fieldUses.js'))
const S = await import(u('brickWords.js'))

let n = 0, bad = 0
const eq = (name, got, want) => { n++; const a = JSON.stringify(got), b = JSON.stringify(want); if (a !== b) { bad++; console.log(`FAIL ${name}\n  got  ${a}\n  want ${b}`) } }

const mk = (key, type, short, name, more = {}) => ({ key, type, short, name, title: name, get: (r) => r[key], ...more })
const brick = (slug, kind, part, title = slug) => ({ slug, kind, part, title, about: '', section: '', archived_at: null })
const bricks = B.shelf([
  brick('contacts', 'cols', { cols: 'bot,tg' }, 'Контакти'), brick('lab-marks', 'cols', { cols: 'lab,lab.before' }, 'Лаба: стан'),
  brick('no-bot', 'filter', { 'f.bot': '0' }, 'Без бота'), brick('late', 'filter', { 'f.lab.before': '0' }, 'Нуль до строку'),
  brick('busy', 'filter', { w: 'bot=1|commits=>5' }, 'Бот або коміти'), brick('both', 'filter', { w: 'any;bot=1|commits=>5;tg=1' }, 'Двоє'),
  brick('by-way', 'group', { group: 'group,lab' }, 'За групою й станом'), brick('flat', 'group', { group: '-' }, 'Без груп'),
  brick('by-sum', 'sort', { sort: '-commits,bot' }, 'За комітами'), brick('old', 'sort', { sort: 'last' }, 'Давні', ), { ...brick('gone', 'filter', { 'f.tg': '1' }), archived_at: '2026-12-01' },
])
const cols = Object.assign([mk('name', 'text', 'Студент', 'Студент'), mk('group', 'text', 'Група', 'Група'), mk('bot', 'bool', '🤖', 'Бот'), mk('tg', 'bool', '✈', 'Telegram'),
  mk('commits', 'number', 'Σ', 'Комітів'), mk('last', 'date', '👁', 'Візит'), mk('lab1', 'lab', '📅', 'Стан', { lab: 1, options: {} }), mk('lab2', 'lab', '📅', 'Стан', { lab: 2, options: {} }),
  mk('lab1.before', 'number', '⎇←', 'До', { lab: 1 }), mk('lab2.before', 'number', '⎇←', 'До', { lab: 2 })], { bricks })
const read = (q) => V.readState({}, q, bricks)
const ids = (s) => V.shown(s, cols).map((c) => c.key)

// a brick among the columns opens as a family does; the look keeps the name
const s = read({ cols: 'group,b:contacts,commits', group: 'b:by-way', sort: 'b:by-sum', lab: '2' })
eq('cols keep the name', s.cols, ['name', 'group', 'b:contacts', 'commits'])
eq('cols open', ids(s), ['name', 'group', 'bot', 'tg', 'commits'])
eq('group and sort read', [s.group, s.sort, s.of], [['group', 'lab'], ['-commits', 'bot'], { group: 'by-way', sort: 'by-sum' }])
eq('saved keeps the names', V.toSaved(s), { cols: 'group,b:contacts,commits', group: 'b:by-way', sort: 'b:by-sum', lab: '2' })
eq('a look without bricks reads as before', V.toSaved(read({ cols: 'bot', group: 'group', sort: '-commits' })), { cols: 'bot', group: 'group', sort: '-commits' })
eq('a brick of another kind opens into nothing', [ids(read({ cols: 'b:no-bot,bot' })), read({ cols: 'bot', group: 'b:contacts' }).group, read({ cols: 'bot', sort: 'b:nope' }).of.sort], [['name', 'bot'], [], ''])
eq('no groups as a brick', [read({ cols: 'bot', group: 'b:flat' }).group, V.toSaved(read({ cols: 'bot', group: 'b:flat' })).group], [[], 'b:flat'])
eq('a column once', ids(read({ cols: 'bot,b:contacts' })), ['name', 'bot', 'tg'])
eq('hiding a brick’s column opens it', V.without(read({ cols: 'group,b:contacts' }), cols, 'tg'), ['name', 'group', 'bot'])
eq('a move into a brick opens it', V.reorder(read({ cols: 'group,b:contacts' }), cols, 'group', 'tg'), ['name', 'bot', 'group', 'tg'])
eq('a move beside a brick leaves it', V.reorder(read({ cols: 'group,commits,b:contacts' }), cols, 'commits', 'group'), ['name', 'commits', 'group', 'b:contacts'])

// «this lab» inside a brick: the view gives the lab
eq('lab inside cols', [V.usesLab(read({ cols: 'b:lab-marks' })), V.usesLab(read({ cols: 'b:contacts' })), ids(read({ cols: 'b:lab-marks', lab: '2' }))], [true, false, ['name', 'lab2', 'lab2.before']])
eq('lab inside a filter, a grouping', [V.usesLab(read({ cols: 'bot', 'f.b:late': '1' })), V.usesLab(read({ cols: 'bot', group: 'b:by-way' })), V.usesLab(read({ cols: 'bot', 'f.b:no-bot': '1' }))], [true, true, false])
eq('the lab is saved for a brick', V.toSaved(read({ cols: 'b:lab-marks', lab: '2' })).lab, '2')
eq('canon lab', [V.canon({ cols: 'b:lab-marks', lab: '2' }, cols).lab, V.canon({ cols: 'b:contacts', lab: '2' }, cols).lab], [2, 0])

// the filter: a brick is a condition; the page finds its filter (`in`) as it finds columns
const byKey = V.index(cols)
const found = (w, lab = 1, deep = true) => ({ any: w.any, rows: w.rows.map((r) => r.map((c) => {
  const b = deep && B.brickAt(c.id, bricks, 'filter')
  return b ? { ...c, brick: b, in: found(B.whereOf(b), lab, false) } : { ...c, col: V.colOf(c.id, byKey, lab) }
})) })
const rows = [{ name: 'А', bot: true, tg: true, commits: 9, 'lab1.before': 0 }, { name: 'Б', bot: false, tg: true, commits: 2, 'lab1.before': 3 }, { name: 'В', bot: false, commits: 7, 'lab1.before': 0 }]
const pass = (q) => rows.filter((r) => W.passesWhere(found(read(q).where), r)).map((r) => r.name).join('')
eq('plain key', [read({ cols: 'bot', 'f.b:no-bot': '1' }).where, V.toSaved(read({ cols: 'bot', 'f.b:no-bot': '1' }))], [{ any: false, rows: [[{ id: 'b:no-bot', spec: '1', not: false }]] }, { cols: 'bot', group: 'group', 'f.b:no-bot': '1' }])
eq('a brick filters', [pass({ 'f.b:no-bot': '1' }), pass({ w: '!b:no-bot=1' }), pass({ w: 'b:no-bot=1;commits=>5' }), pass({ w: 'b:no-bot=1|commits=>8' })], ['БВ', 'А', 'В', 'АБВ'])
eq('a brick of two levels', [pass({ 'f.b:busy': '1' }), pass({ 'f.b:both': '1' }), pass({ w: 'any;b:both=1;commits=<3' })], ['АВ', 'АБ', 'АБ'])
eq('lab inside the brick', pass({ 'f.b:late': '1', lab: '1' }), 'АВ')
eq('a brick that is not there counts for nothing', pass({ 'f.b:nope': '1' }), 'АБВ')

// which bricks a look names; a saved query that names one
const full = read({ cols: 'b:contacts,commits,b:lab-marks', group: 'b:by-way', sort: 'b:by-sum', w: 'b:no-bot=1;!b:late=1|commits=>5' })
eq('named', L.named(full), { cols: ['contacts', 'lab-marks'], filter: ['no-bot', 'late'], group: 'by-way', sort: 'by-sum' })
eq('has', ['contacts', 'late', 'by-way', 'by-sum', 'busy', 'old'].map((k) => L.has(full, bricks[k])), [true, true, true, true, false, false])
eq('names', [L.names({ cols: 'bot,b:contacts' }, 'contacts'), L.names({ cols: 'bot', sort: 'b:by-sum' }, 'by-sum'), L.names({ cols: 'bot', 'f.b:late': '1' }, 'late'),
  L.names({ cols: 'bot', w: 'bot=1|!b:late=1' }, 'late'), L.names({ cols: 'bot,b:contacts2' }, 'contacts'), L.names({ cols: 'bot', group: 'b:by-way' }, 'by-sum')], [true, true, true, true, false, false])

// put in, taken out
const plain = read({ cols: 'group,commits', 'f.bot': '1' })
eq('put cols beside', L.put(plain, bricks.contacts).cols, ['name', 'group', 'commits', 'b:contacts'])
eq('put cols only', [L.put(plain, bricks.contacts, true).cols, L.put(read({ cols: '-name,group' }), bricks.contacts, true).cols], [['name', 'b:contacts'], ['b:contacts']])
eq('put a filter beside', V.toSaved({ ...plain, ...L.put(plain, bricks['no-bot']) }), { cols: 'group,commits', group: 'group', 'f.bot': '1', 'f.b:no-bot': '1' })
eq('put a filter only', V.toSaved({ ...plain, ...L.put(plain, bricks['no-bot'], true) }), { cols: 'group,commits', group: 'group', 'f.b:no-bot': '1' })
eq('put a filter twice is once', L.put(full, bricks['no-bot']).where, full.where)
eq('put a grouping, a sort', [L.put(plain, bricks['by-way']), L.put(plain, bricks['by-sum'])], [{ group: ['group', 'lab'], of: { group: 'by-way' } }, { sort: ['-commits', 'bot'], of: { sort: 'by-sum' } }])
eq('drop', [L.drop(full, bricks.contacts).cols, L.drop(full, bricks.late).where.rows.map((r) => r.map((c) => c.id)), L.drop(full, bricks['by-way'])], [['name', 'commits', 'b:lab-marks'], [['b:no-bot'], ['commits']], { group: [] }])

// «відвʼязати»: the name written out as what the brick holds
const w = (text) => W.readWhere({ w: text })
const out = (tree, i, j, slug) => { const r = L.inline(tree, i, j, B.whereOf(bricks[slug])); return r && W.writeWhere(r) }
eq('inline one condition', [out(w('b:no-bot=1;tg=1'), 0, 0, 'no-bot'), out(w('!b:no-bot=1|tg=1'), 0, 0, 'no-bot')], [{ 'f.bot': '0', 'f.tg': '1' }, { w: '!bot=0|tg=1' }])
eq('inline the only condition whole', [out(w('b:both=1'), 0, 0, 'both'), out(w('b:busy=1'), 0, 0, 'busy')], [{ w: 'any;bot=1|commits=>5;tg=1' }, { w: 'bot=1|commits=>5' }])
eq('inline rows among rows', [out(w('tg=1;b:busy=1'), 1, 0, 'busy'), out(w('any;tg=1;b:both=1'), 1, 0, 'both')], [{ w: 'tg=1;bot=1|commits=>5' }, { w: 'any;tg=1;bot=1|commits=>5;tg=1' }])
eq('inline a list into a row', [out(w('tg=1|b:busy=1'), 0, 1, 'busy'), out(w('any;tg=1;b:busy=1'), 1, 0, 'busy')], [{ w: 'tg=1|bot=1|commits=>5' }, { w: 'any;tg=1;bot=1;commits=>5' }])
eq('inline refused', [out(w('!b:busy=1;tg=1'), 0, 0, 'busy'), out(w('tg=1;b:both=1'), 1, 0, 'both'), out(w('any;tg=1|b:busy=1'), 0, 1, 'busy')], [null, null, null])
eq('loose cols', L.loose(read({ cols: 'bot,b:contacts,commits' }), bricks.contacts), { cols: ['name', 'bot', 'tg', 'commits'] })
eq('loose a grouping, a sort', [L.loose(full, bricks['by-way']), L.loose(full, bricks['by-sum'])], [{ group: ['group', 'lab'] }, { sort: ['-commits', 'bot'] }])
eq('loose a filter', [W.writeWhere(L.loose(read({ cols: 'bot', w: 'b:no-bot=1;tg=1' }), bricks['no-bot']).where), L.loose(read({ cols: 'bot', w: 'tg=1;b:both=1' }), bricks.both)], [{ 'f.bot': '0', 'f.tg': '1' }, null])

// a part of the look cut out to be a brick
const lab2 = read({ cols: 'bot,lab,lab2.before,b:contacts', group: 'lab2', sort: '-lab2.before', lab: '2', w: 'lab2.before=0;b:no-bot=1' })
eq('cut cols', L.partOf(lab2, 'cols', cols), { cols: 'bot,lab,lab.before,tg' })
eq('columns said for a lab outright stay of it', L.partOf(read({ cols: 'lab1,lab2' }), 'cols', cols), { cols: 'lab1,lab2' })
eq('cut a grouping, a sort', [L.partOf(lab2, 'group', cols), L.partOf(lab2, 'sort', cols), L.partOf(read({ cols: 'bot', group: '-' }), 'group', cols), L.partOf(plain, 'sort', cols)], [{ group: 'lab' }, { sort: '-lab.before' }, { group: '-' }, null])
eq('cut a filter', [L.partOf(lab2, 'filter', cols), L.partOf(read({ cols: 'bot', w: 'tg=1;b:both=1' }), 'filter', cols), L.partOf(read({ cols: 'bot' }), 'filter', cols)], [{ 'f.lab.before': '0', 'f.bot': '0' }, null, null])
eq('twin', [L.twin({ cols: 'bot,tg' }, 'cols', bricks)?.slug, L.twin({ 'f.tg': '1' }, 'filter', bricks), L.twin({ cols: 'tg,bot' }, 'cols', bricks), L.twin(null, 'cols', bricks)], ['contacts', undefined, undefined, undefined])
eq('the look that is one brick is its twin', L.twin(L.partOf(read({ cols: 'b:contacts' }), 'cols', cols), 'cols', bricks)?.slug, 'contacts')

// in words
const a = { cols: 'bot,tg,commits', group: 'group,lab', lab: '1' }
const d = D.diff(a, { cols: 'b:contacts,commits', group: 'b:by-way', sort: 'b:by-sum', lab: '1', 'f.b:no-bot': '1' }, cols)
eq('tied in: brief', d.brief, ['цеглинка «Контакти»', 'цеглинка «За групою й станом»', 'цеглинка «За комітами»', 'сортування Σ ↓, 🤖 ↑', 'цеглинка «Без бота»'])
eq('tied in: lines', d.lines.map((l) => `${l.what}:${l.kind}:${l.text}`), ['Цеглинки:add:«Контакти»', 'Цеглинки:add:«За групою й станом»', 'Цеглинки:add:«За комітами»',
  'Сортування:chg:без сортування → Σ ↓, 🤖 ↑', 'Фільтри:add:🧱 Без бота'])
eq('untied is a change', D.diff({ cols: 'b:contacts', group: 'b:by-way' }, { cols: 'bot,tg', group: 'group,lab' }, cols).brief, ['без цеглинки «Контакти»', 'без цеглинки «За групою й станом»'])
eq('a filter brick untied says so, not what it leaves', [D.diff({ 'f.b:no-bot': '1' }, { 'f.bot': '0' }, cols).brief, D.diff({ 'f.b:no-bot': '1', 'f.tg': '1' }, { 'f.bot': '0' }, cols).brief],
  [['без цеглинки «Без бота»'], ['без цеглинки «Без бота»', 'без фільтра ✈']])
eq('the same look is the same', D.diff({ cols: 'b:contacts', sort: 'b:by-sum' }, { cols: 'b:contacts', sort: 'b:by-sum' }, cols).same, true)
eq('describe', D.describe({ cols: 'b:contacts,commits', sort: 'b:by-sum', 'f.b:no-bot': '1' }, cols).map((x) => x.text), ['3 колонки', 'Група', '🧱 Без бота', 'Σ ↓, 🤖 ↑', '🧱 Контакти, За комітами'])

// how much a brick holds, before it is written over
eq('sizes', [S.sizeText('cols', bricks.contacts.part), S.sizeText('filter', bricks.both.part), S.sizeText('group', bricks['by-way'].part), S.sizeText('group', bricks.flat.part), S.sizeText('sort', null)],
  ['2 колонки', '3 умови', '2 рівні', '0 рівнів', '0 рівнів'])

// where a field of one's own is used: shown in «Свої», in a brick, a level, a condition — and in a brick of conditions
const own = Object.assign([...cols, mk('f.q', 'bool', '✨', 'Якість', { own: true, field: { key: 'q' } }), mk('f.qq', 'bool', '🧪', 'Інша', { own: true, field: { key: 'qq', spread: false } })],
  { bricks: B.shelf([...Object.values(bricks), brick('good', 'filter', { 'f.f.q': '1' }, 'Якісні'), brick('q-cols', 'cols', { cols: 'bot,f.q' }, 'З якістю')]) })
const views = Object.entries({ fam: { cols: 'fields:' }, set: { cols: 'b:q-cols' }, sort: { cols: 'bot', sort: '-f.q' }, cond: { cols: 'bot', 'f.f.q': '1' }, brick: { cols: 'bot', 'f.b:good': '1' }, other: { cols: 'f.qq', 'f.bot': '1' } })
  .map(([slug, query]) => ({ slug, title: slug, query }))
const uses = (key) => F.fieldUses(key, views, Object.values(own.bricks), own)
eq('field uses', [uses('q').views.map((v) => v.slug), uses('q').bricks.map((b) => b.slug), uses('qq').views.map((v) => v.slug)], [['fam', 'set', 'sort', 'cond', 'brick'], ['good', 'q-cols'], ['other']])
eq('uses in words', [F.usesText(uses('q')), F.usesText(uses('qq')), F.usesText(uses('none'))],
  ['ужито в 5 видах і 2 цеглинках: «fam», «set», «sort», «cond» і ще 3', 'ужито в 1 виді: «other»', 'не вжито в жодному виді'])
eq('a column that is gone is never said by its key', [S.partText('cols', { cols: 'bot,f.zzz' }, cols), S.partText('filter', { 'f.f.zzz': '1' }, cols)], ['🤖 Бот, видалена колонка', 'видалена колонка'])

console.log(bad ? `${bad} of ${n} failed` : `ok ${n}/${n}`)
process.exit(bad ? 1 : 0)
