import { maze, older } from './aiMockData.js'
import { approved, OUTLINE, QUESTIONS, round2, SKIPPED } from './aiMockRound.js'

// «?ai=mock» in a dev build (ai.js): the panel of «Описати словами» without the backend and the key. The list lives in
// sessionStorage, so a reload keeps it. «Розібрати» answers with the maze's outline, «Розкласти на картки» and «одразу на
// картки» with its proposals (aiMockRound.js); apply and state change them here. A text with «помилка» — the error of a
// spent limit; with «обрив» (in the text or an answer) the browser loses the answer while the «server» goes on: `busy`
// for 8 s, a reload in between included, then the draft is there. An answer with «збій» fails step 2 the server's way:
// a 502 whose words http.js drops, the outline waiting with its `cards_error`. T400: a text with «довго» is read for 14 s —
// the clock and the usual time to look at; an operation (group `op`) is applied alone, one whose words have «інакше» finds
// the game changed; `undo` brings a change back
const KEY = 'ai-mock-2'  // -2: the list of T400 — operations, timings
let db, timer = 0  // timer — of the lost answer
const keep = () => sessionStorage.setItem(KEY, JSON.stringify(db))
const copy = (x) => JSON.parse(JSON.stringify(x))
const wait = (ms) => new Promise((r) => setTimeout(r, ms))
const draft = (id) => open().drafts.find((d) => d.id === id)
const fail = (message, status) => Object.assign(new Error(message), { status })
const SECTION = { field: 'field', entity: 'entities', rule: 'rules', window: 'windows', level: 'levels', claim: 'zone-game-logic' }  // «показати →» without real ids
const ETA = { outline: { a: 5.1, b: 0.0072, c: 0.38, lo: 0.8, hi: 1.25, n: 0 }, cards: { a: 7.9, b: 0.0265, c: 0.35, lo: 0.8, hi: 1.25, n: 0 },
  direct: { a: 7.9, b: 0.0265, c: 0.35, lo: 0.8, hi: 1.25, n: 0 } }

const JOBS = {
  ask(text, mode) {
    const id = `m${++db.n}`
    db.drafts.unshift(mode === 'outline' ? { ...round2(id, text), items: [], mode, stage: 'outline', outline: OUTLINE, questions: copy(QUESTIONS),
      skipped: SKIPPED, approved: '', cards_error: '', took: { outline: 14.2 } } : { ...round2(id, text), mode: 'cards', stage: 'done', cards_error: '', took: { cards: 31 } })
    db.left_today--
    db.left_total--
    return draft(id)
  },
  cards(id, outline, answers, skips = {}) {
    const d = draft(id)
    if (Object.values(answers).some((a) => /збій/i.test(a))) return void (d.cards_error = 'ШІ-помічник тимчасово недоступний — викладач уже знає')
    for (const q of d.questions) Object.assign(q, { answer: answers[q.key] || '', skip: skips[q.key] || '' })
    return Object.assign(d, { stage: 'done', cards_error: '', items: round2(id, d.text).items, approved: approved(outline, d.questions, answers),
      took: { ...d.took, cards: 42 } })
  },
}
function finish() {
  JOBS[db.late.job](...db.late.args)
  Object.assign(db, { late: null, busy: false, since: 0 })
  timer = 0
  keep()
}
function open() {
  db ??= JSON.parse(sessionStorage.getItem(KEY) || 'null') || { mode: 'on', why: '', busy: false, left_today: 8, left_total: 52, per_day: 10,
    max_chars: 4000, direct_chars: 600, outline_chars: 6000, eta: ETA, things: 5, drafts: [maze('m1'), older()], n: 1, late: null, since: 0, step: '' }
  if (db.late && !timer) timer = setTimeout(finish, Math.max(0, db.late.until - Date.now()))
  return db
}
// one call of the «server»: busy while it lasts, then the job or the lost answer
async function call(job, args, ms, lost, step) {
  Object.assign(open(), { busy: true, since: Date.now(), step })
  keep()
  await wait(ms)
  if (lost) {
    db.late = { job, args, until: Date.now() + 8000 }
    keep()
    timer = setTimeout(finish, 8000)
    throw fail('Сайт тимчасово недоступний. Спробуй ще раз за хвилину.', 0)
  }
  Object.assign(db, { busy: false, since: 0 })
  const d = JOBS[job](...args)
  keep()
  if (!d) throw fail('Щось пішло не так на сервері. Викладач уже знає — спробуй ще раз трохи згодом.', 502)
  return copy(d)
}

export const mockApi = {
  get: async () => copy({ ...open(), late: undefined, busy_for: open().busy && db.since ? (Date.now() - db.since) / 1000 : null, busy_step: db.busy ? db.step : '' }),
  async ask(text, mode = 'cards') {
    if (/помилк/i.test(text)) {
      await wait(1500)
      throw fail('На сьогодні запити вичерпано — лишилось 0 з 10', 429)
    }
    return call('ask', [text, mode], /довго/i.test(text) ? 14000 : 1500, /обрив/i.test(text), mode === 'outline' ? 'outline' : 'direct')
  },
  async cards(id, outline, answers, skips) {
    if (draft(id)?.stage !== 'outline') throw fail('Конспект уже розкладено', 409)
    const said = Object.values(answers)
    return call('cards', [id, outline, answers, skips], said.some((a) => /довго/i.test(a)) ? 14000 : 2000, said.some((a) => /обрив/i.test(a)), 'cards')
  },
  async drop(id) {
    await wait(300)
    draft(id).stage = 'dropped'
    keep()
    return copy(draft(id))
  },
  async apply(id, keys) {  // the named ones and what they need, as the server does
    await wait(400)
    const d = draft(id), op = keys.length === 1 && d.items.find((x) => x.key === keys[0] && x.group === 'op' && x.state === 'open')
    if (op && /інакше/.test(op.quote) && op.data.was !== '4') {  // the game changed since the card was made: it shows the truth, nothing is written
      op.data.was = '4'
      keep()
      return { draft: copy(d), added: {}, skipped: [`«${op.data.title}»: у грі вже інакше — перевір картку ще раз`] }
    }
    if (op) Object.assign(op, { state: 'added', made: op.data.act === 'remove' ? '' : op.made, data: { ...op.data, back: op.data.act !== 'remove' } })
    const all = new Set(keys.flatMap((k) => [k, ...(d.items.find((x) => x.key === k)?.needs || [])]))
    for (const it of d.items) if (all.has(it.key) && it.state !== 'exists' && it.group !== 'op') Object.assign(it, { state: 'added', made: it.made || SECTION[it.group] })
    keep()
    return { draft: copy(d), added: op ? { ops: 1 } : {}, skipped: [] }
  },
  async state(id, keys, state) {
    await wait(200)
    for (const it of draft(id).items) if (keys.includes(it.key)) Object.assign(it, { state, made: it.state === 'added' ? '' : it.made })
    keep()
    return copy(draft(id))
  },
  async undo(id, keys) {
    await wait(300)
    const it = draft(id).items.find((x) => x.key === keys[0])
    if (/запізно/.test(it.quote)) throw fail('Гру після цього змінено — поверни вручну', 409)
    Object.assign(it, { state: 'open', data: { ...it.data, back: false } })
    keep()
    return copy(draft(id))
  },
}
