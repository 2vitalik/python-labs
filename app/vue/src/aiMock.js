import { maze, older } from './aiMockData.js'
import { approved, OUTLINE, QUESTIONS, round2, SKIPPED } from './aiMockRound.js'

// «?ai=mock» in a dev build (ai.js): the panel of «Описати словами» without the backend and the key. The list lives in
// sessionStorage, so a reload keeps it. «Розібрати» answers with the maze's outline, «Розкласти на картки» and «одразу на
// картки» with its proposals (aiMockRound.js); apply and state change them here. A text with «помилка» — the error of a
// spent limit; with «обрив» (in the text or an answer) the browser loses the answer while the «server» goes on: `busy`
// for 8 s, a reload in between included, then the draft is there. An answer with «збій» fails step 2 the server's way:
// a 502 whose words http.js drops, the outline waiting with its `cards_error`
const KEY = 'ai-mock'
let db, timer = 0  // timer — of the lost answer
const keep = () => sessionStorage.setItem(KEY, JSON.stringify(db))
const copy = (x) => JSON.parse(JSON.stringify(x))
const wait = (ms) => new Promise((r) => setTimeout(r, ms))
const draft = (id) => open().drafts.find((d) => d.id === id)
const fail = (message, status) => Object.assign(new Error(message), { status })
const SECTION = { field: 'field', entity: 'entities', rule: 'rules', window: 'windows', level: 'levels', claim: 'zone-game-logic' }  // «показати →» without real ids

const JOBS = {
  ask(text, mode) {
    const id = `m${++db.n}`
    db.drafts.unshift(mode === 'outline' ? { ...round2(id, text), items: [], mode, stage: 'outline', outline: OUTLINE, questions: copy(QUESTIONS),
      skipped: SKIPPED, approved: '', cards_error: '' } : { ...round2(id, text), mode: 'cards', stage: 'done', cards_error: '' })
    db.left_today--
    db.left_total--
    return draft(id)
  },
  cards(id, outline, answers) {
    const d = draft(id)
    if (Object.values(answers).some((a) => /збій/i.test(a))) return void (d.cards_error = 'ШІ-помічник тимчасово недоступний — викладач уже знає')
    for (const q of d.questions) q.answer = answers[q.key] || ''
    return Object.assign(d, { stage: 'done', cards_error: '', items: round2(id, d.text).items, approved: approved(outline, d.questions, answers) })
  },
}
function finish() {
  JOBS[db.late.job](...db.late.args)
  Object.assign(db, { late: null, busy: false })
  timer = 0
  keep()
}
function open() {
  db ??= JSON.parse(sessionStorage.getItem(KEY) || 'null') || { mode: 'on', why: '', busy: false, left_today: 8, left_total: 52, per_day: 10,
    max_chars: 4000, direct_chars: 600, outline_chars: 6000, drafts: [maze('m1'), older()], n: 1, late: null }
  if (db.late && !timer) timer = setTimeout(finish, Math.max(0, db.late.until - Date.now()))
  return db
}
// one call of the «server»: busy while it lasts, then the job or the lost answer
async function call(job, args, ms, lost) {
  open().busy = true
  await wait(ms)
  if (lost) {
    db.late = { job, args, until: Date.now() + 8000 }
    keep()
    timer = setTimeout(finish, 8000)
    throw fail('Сайт тимчасово недоступний. Спробуй ще раз за хвилину.', 0)
  }
  db.busy = false
  const d = JOBS[job](...args)
  keep()
  if (!d) throw fail('Щось пішло не так на сервері. Викладач уже знає — спробуй ще раз трохи згодом.', 502)
  return copy(d)
}

export const mockApi = {
  get: async () => copy({ ...open(), late: undefined }),
  async ask(text, mode = 'cards') {
    if (/помилк/i.test(text)) {
      await wait(1500)
      throw fail('На сьогодні запити вичерпано — лишилось 0 з 10', 429)
    }
    return call('ask', [text, mode], 1500, /обрив/i.test(text))
  },
  async cards(id, outline, answers) {
    if (draft(id)?.stage !== 'outline') throw fail('Конспект уже розкладено', 409)
    return call('cards', [id, outline, answers], 2000, Object.values(answers).some((a) => /обрив/i.test(a)))
  },
  async drop(id) {
    await wait(300)
    draft(id).stage = 'dropped'
    keep()
    return copy(draft(id))
  },
  async apply(id, keys) {  // the named ones and what they need, as the server does
    await wait(400)
    const d = draft(id)
    const all = new Set(keys.flatMap((k) => [k, ...(d.items.find((x) => x.key === k)?.needs || [])]))
    for (const it of d.items) if (all.has(it.key) && it.state !== 'exists') Object.assign(it, { state: 'added', made: it.made || SECTION[it.group] })
    keep()
    return { draft: copy(d), added: {}, skipped: [] }
  },
  async state(id, keys, state) {
    await wait(200)
    for (const it of draft(id).items) if (keys.includes(it.key)) it.state = state
    keep()
    return copy(draft(id))
  },
}
