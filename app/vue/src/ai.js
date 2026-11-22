import { computed, reactive, ref, watch } from 'vue'

import { request } from '@core/http.js'
import { load, save } from '@core/local.js'
import { mockApi } from './aiMock.js'

// reading a draft's proposals lives in aiItems.js; its old home still answers for the pieces that import it from here
export { addable, blocked, GROUPS, itemName, needsOf, tally } from './aiItems.js'

// «✨ Описати словами» (T289, T291 §14, T392): the student's words → an outline to read, answer and correct → proposals the
// server has checked against the vocab, the catalog and what the game has; a short text may go to proposals at once.
// Nothing lands in the game without a click. `?ai=mock` in a dev build answers from aiMock.js: no backend, no key
const BASE = '/api/my/game/ai'
const real = {
  get: () => request(BASE),
  ask: (text, mode) => request(BASE, 'POST', { text, mode }),
  cards: (id, outline, answers, skips) => request(`${BASE}/${id}/cards`, 'POST', { outline, answers, skips }),
  drop: (id) => request(`${BASE}/${id}/drop`, 'POST'),
  apply: (id, keys) => request(`${BASE}/${id}/apply`, 'POST', { keys }),
  undo: (id, keys) => request(`${BASE}/${id}/undo`, 'POST', { keys }),
  state: (id, keys, state) => request(`${BASE}/${id}/state`, 'POST', { keys, state }),
}
// asked on every call: the address may gain or lose `?ai=mock` while the module stays loaded
const mocked = () => import.meta.env.DEV && new URLSearchParams(location.search).get('ai') === 'mock'
const api = Object.fromEntries(Object.keys(real).map((k) => [k, (...a) => (mocked() ? mockApi : real)[k](...a)]))

// eta — how long a step usually takes: {outline, cards, direct}, each {a, b, c, lo, hi, n}, things — the game's parts and
// rules, counted (aiEta.js); busy_for — seconds the
// request on the way has been running, as the server counts them
export const ai = reactive({ mode: 'off', why: 'off', busy: false, busy_for: null, busy_step: '', left_today: null, left_total: null, max_chars: 4000,
  direct_chars: 600, outline_chars: 6000, eta: null, things: 0, drafts: [] })
export const aiShown = computed(() => ai.why !== 'off')

// no answer, a 404 before the backend is there, an error — the same as «off»: no switch, nothing red. Nothing on the way
// on the server — what this browser waited for before a reload is over
export const loadAi = () => api.get().then((r) => {
  took(r)
  if (!r.busy) waitFor('')
}, () => Object.assign(ai, { mode: 'off', why: 'off', drafts: [] }))
const refresh = () => api.get().then(took, () => {})

// «зі списку» | «словами», remembered in this browser; the words not yet sent wait in it too
export const tab = ref(load('add-tab') === 'words' ? 'words' : 'list')
export const setTab = (t) => { tab.value = t; save('add-tab', t) }
export const text = ref(load('ai-text') || '')
watch(text, (t) => save('ai-text', t))

const put = (d) => {
  const i = ai.drafts.findIndex((x) => x.id === d.id)
  if (i < 0) ai.drafts.unshift(d)
  else ai.drafts[i] = d
  return d
}

// a call the browser lost — no answer, a proxy's 502–504 — may still be answered on the server (`busy`): the list is read
// every 4 s till it is not. What the panel waits for (`ask` | `cards:<id>`) outlives a reload in this browser
// `since` — when it started, by this browser's clock (after a reload — by the server's `busy_for`); `step` and `size` —
// what the usual time is told by (aiEta.js): outline · direct · cards, the characters sent
export const wait = reactive({ on: false, what: load('ai-wait') || '', since: 0, step: load('ai-wait-step') || '', size: +load('ai-wait-size') || 0 })
function waitFor(what, step = '', size = 0) {
  Object.assign(wait, { what, since: what ? Date.now() : 0, step: what ? step || wait.step : '', size: what ? size || wait.size : 0 })
  save('ai-wait', what)
  save('ai-wait-step', wait.step)
  save('ai-wait-size', String(wait.size))
}
// the server's answer into the state; a request on the way sets the clock by the server's count
function took(r) {
  Object.assign(ai, r)
  if (r.busy && r.busy_for != null) Object.assign(wait, { since: Date.now() - r.busy_for * 1000, step: r.busy_step || wait.step })
}
const lost = (e) => !e.status || e.status >= 502
let timer = 0
const done = []
function settle() {
  wait.on = false
  if (wait.what === 'ask' && text.value.trim() && ai.drafts.some((d) => d.text === text.value.trim() && !d.error)) text.value = ''
  waitFor('')
  done.splice(0).forEach((r) => r())
}
async function tick() {
  await refresh()
  if (!wait.on) return
  if (ai.busy) timer = setTimeout(tick, 4000)
  else settle()
}
// the panel is back (another tab of «Додати» and back): what this browser waited for is asked about again at once
export async function resume() {
  if (!wait.what || wait.on) return
  await refresh()
  if (ai.busy) watchBusy()
  else if (!wait.on) settle()
}
export function watchBusy() {
  if (!wait.on) {
    wait.on = true
    if (!wait.what) waitFor('ask')
    timer = setTimeout(tick, 4000)
  }
  return new Promise((r) => done.push(r))
}
export const stopBusy = () => { wait.on = false; clearTimeout(timer) }

// `job` is the call; `found` — what of the list re-read answers it once the server is done (null — nothing did: the call's
// error stands). A 5xx comes with its words lost (http.js), so the reason is read from the draft: `error`, `cards_error`
async function waited(what, job, found, step, size) {
  waitFor(what, step, size)
  try {
    return put(await job())
  } catch (e) {
    if (!lost(e)) throw e
    await watchBusy()
    const d = found()
    if (!d) throw e
    return d
  } finally {
    if (!wait.on) waitFor('')
    refresh()  // the limits move after an ask, and a failed one is kept as a draft with its error
  }
}
export async function ask(words, mode = 'outline') {
  const had = new Set(ai.drafts.map((d) => d.id))
  const d = await waited('ask', () => api.ask(words, mode), () => {
    const x = ai.drafts.find((y) => !had.has(y.id))
    if (x?.error) throw new Error(x.error)  // kept with its error: the text stays for another try
    return x
  }, mode === 'outline' ? 'outline' : 'direct', words.length)
  if (text.value.trim() === words) text.value = ''  // the unsent text stays in the field till its draft is here
  return d
}
// `skips` — question key → skip · later · odd: the ones put away on purpose (T400)
export const cards = (draft, outline, answers, skips = {}) => waited(`cards:${draft.id}`, () => api.cards(draft.id, outline, answers, skips), () => {
  const x = ai.drafts.find((y) => y.id === draft.id)
  if (x?.stage !== 'done' && x?.cards_error) throw new Error(x.cards_error)
  return x?.stage === 'done' ? x : null
}, 'cards', outline.length + Object.values(answers).reduce((n, a) => n + a.length, 0))
export const drop = (draft) => api.drop(draft.id).then(put)
export async function apply(draft, keys) {
  const r = await api.apply(draft.id, keys)
  put(r.draft)
  return r
}
export const mark = (draft, keys, state) => api.state(draft.id, keys, state).then(put)
// an applied change brought back (T400): a value, a name, a replaced rule — never a removal
export const undo = (draft, key) => api.undo(draft.id, [key]).then(put)
