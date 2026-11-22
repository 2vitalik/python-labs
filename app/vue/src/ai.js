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
  cards: (id, outline, answers) => request(`${BASE}/${id}/cards`, 'POST', { outline, answers }),
  drop: (id) => request(`${BASE}/${id}/drop`, 'POST'),
  apply: (id, keys) => request(`${BASE}/${id}/apply`, 'POST', { keys }),
  state: (id, keys, state) => request(`${BASE}/${id}/state`, 'POST', { keys, state }),
}
// asked on every call: the address may gain or lose `?ai=mock` while the module stays loaded
const mocked = () => import.meta.env.DEV && new URLSearchParams(location.search).get('ai') === 'mock'
const api = Object.fromEntries(Object.keys(real).map((k) => [k, (...a) => (mocked() ? mockApi : real)[k](...a)]))

export const ai = reactive({ mode: 'off', why: 'off', busy: false, left_today: null, left_total: null, max_chars: 4000, direct_chars: 600,
  outline_chars: 6000, drafts: [] })
export const aiShown = computed(() => ai.why !== 'off')

// no answer, a 404 before the backend is there, an error — the same as «off»: no switch, nothing red. Nothing on the way
// on the server — what this browser waited for before a reload is over
export const loadAi = () => api.get().then((r) => {
  Object.assign(ai, r)
  if (!r.busy) waitFor('')
}, () => Object.assign(ai, { mode: 'off', why: 'off', drafts: [] }))
const refresh = () => api.get().then((r) => Object.assign(ai, r), () => {})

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
export const wait = reactive({ on: false, what: load('ai-wait') || '' })
const waitFor = (what) => { wait.what = what; save('ai-wait', what) }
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
async function waited(what, job, found) {
  waitFor(what)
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
  })
  if (text.value.trim() === words) text.value = ''  // the unsent text stays in the field till its draft is here
  return d
}
export const cards = (draft, outline, answers) => waited(`cards:${draft.id}`, () => api.cards(draft.id, outline, answers), () => {
  const x = ai.drafts.find((y) => y.id === draft.id)
  if (x?.stage !== 'done' && x?.cards_error) throw new Error(x.cards_error)
  return x?.stage === 'done' ? x : null
})
export const drop = (draft) => api.drop(draft.id).then(put)
export async function apply(draft, keys) {
  const r = await api.apply(draft.id, keys)
  put(r.draft)
  return r
}
export const mark = (draft, keys, state) => api.state(draft.id, keys, state).then(put)
