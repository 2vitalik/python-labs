import { computed, onBeforeUnmount, reactive, watch } from 'vue'

import * as api from './api.js'
import { diff } from './tableDiff.js'
import { store, viewOf } from './viewStore.js'

// the steps of a view (T460 §5): every change of the look is written to the server as this person's step on this view —
// the look whole and the change in words. The step touched last is where the person is: a bare ?view= opens there, in any
// browser. Going to a step moves nothing else — the later ones stay; a look no step holds gets written first as a start,
// so every step has where it came from (`prev`) and «назад» is always a move, never a new step
const QUIET = 700  // ms a look must stand before it is a step: a number typed is one change
const RETRY = 4000
const unkey = (key) => Object.fromEntries(JSON.parse(key))
const later = (a, b) => Date.parse(a.on) - Date.parse(b.on) || a.n - b.n
const latest = (steps) => steps.reduce((a, s) => (!a || later(s, a) > 0 ? s : a), null)

// `look` — the look on screen as one string, `lookOf(query)` — the same of any query; `own()` — the address says a look
// of its own; `show(query)` puts a look on screen; `lab()` — the lab «this lab» is now, for a step's words
export function useTrail({ route, slug, view, look, lookOf, own, cols, show, lab = () => 0 }) {
  const tr = reactive({ at: '', steps: [], more: 0, cur: 0, fwd: [], ready: false, error: '' })
  let settled = ''  // the look the last step — or the load — left on screen
  let pend = ''  // the look that waits to become a step
  let timer = 0
  let tries = 0
  let moves = 0  // the moves by hand: a write that comes back after one does not move the place
  let chain = Promise.resolve()  // the writes go one after another
  const keyed = (s) => ({ ...s, key: lookOf(s.query) })
  const byN = (n, steps = tr.steps) => steps.find((s) => s.n === n)
  const holding = (key, steps = tr.steps) => latest(steps.filter((s) => s.key === key))
  const savedKey = (at) => lookOf(viewOf(at)?.query || {})
  const fail = (e) => { tr.error = e.message }
  const stop = () => { clearTimeout(timer); timer = 0 }
  // the tab's dot and what a bare ?view= opens: the look where the person is, while it is not a saved one
  const draft = (s) => (s.clean || s.key === savedKey(s.view) ? delete store.drafts[s.view] : (store.drafts[s.view] = s))
  const recent = (s) => (store.recent = [s, ...store.recent.filter((r) => r.view !== s.view)].slice(0, 8))

  async function open(at) {  // another view on screen: its steps, and which of them is the look
    if (timer) settle()  // a change of the view just left is still a step of it
    Object.assign(tr, { at: '', steps: [], more: 0, cur: 0, fwd: [], ready: false, error: '' })
    if (!at) return
    const r = await api.getViewSteps(at).catch((e) => (fail(e), { steps: [], more: 0 }))
    if (slug.value !== at) return
    Object.assign(tr, { at, steps: r.steps.map(keyed), more: r.more, ready: true })
    const last = latest(tr.steps)
    if (last && !own() && !route.query.v) draft(last)  // the server knows better where the person is: another browser may have moved on
    settled = look.value
    const here = holding(settled)
    if (here && here !== last) touch(here)  // a link to an older look: that is where the person is now
    else tr.cur = here?.n || 0
  }
  function touch(s) {  // a step that is there becomes the place again
    moves++
    tr.cur = s.n
    Object.assign(s, { on: new Date().toISOString(), clean: s.key === savedKey(s.view) })
    draft(s)
    recent(s)
    chain = chain.then(() => api.goViewStep(s.view, s.n, s.clean)).catch(fail)
  }
  function settle() {
    stop()
    const key = pend, from = settled, at = tr.at, steps = tr.steps, cur = tr.cur
    if (!at || key === from) return
    settled = key
    if (byN(cur)?.key === key) return
    const hit = holding(key)
    if (hit) return touch(hit)  // the look of a step that is there: back to it, by hand or by «скинути»
    const mine = ++moves
    const saved = savedKey(at)
    const put = async (body) => { const s = keyed(await api.postViewStep(at, body)); steps.push(s); return s }
    chain = chain.then(async () => {
      const base = byN(cur, steps)?.key === from ? cur
        : (holding(from, steps) || await put({ query: unkey(from), kind: 'start', clean: from === saved, text: from === saved ? `версія ${viewOf(at).version}` : '' })).n
      const s = await put({ query: unkey(key), prev: base, clean: key === saved, text: diff(unkey(from), unkey(key), cols.value, lab()).brief.join(' · ') })
      recent(s)
      if (tr.at !== at || moves !== mine) return
      draft(s)
      Object.assign(tr, { cur: s.n, fwd: [], error: '' })
      tries = 0
    }).catch((e) => {
      fail(e)
      if (tr.at !== at || moves !== mine) return
      settled = from  // not written: the next change — or the retry — tells it again
      if (tries++ < 3) timer = setTimeout(settle, RETRY)
    })
  }
  // a step's look on screen; the other steps stay where they are
  function land(s, keep = false) {
    if (timer) settle()  // a change still waiting becomes a step first: nothing is lost by going away
    if (!keep) tr.fwd = []
    settled = s.key
    touch(s)
    show(s.query)
  }
  // what ↷ leads to after a move by hand: back along the path — the steps passed wait; onto one that waits — the rest
  // of them still do; anywhere else — nothing
  function way(n) {
    const at = tr.fwd.indexOf(n)
    if (at >= 0) return tr.fwd.slice(0, at)
    const passed = []
    for (let s = byN(tr.cur); s && s.n !== n; s = byN(s.prev)) passed.push(s.n)
    return passed.length && byN(passed.at(-1)).prev === n ? [...tr.fwd, ...passed] : []
  }
  function go(n) {
    const s = byN(n)
    if (!s || (n === tr.cur && look.value === s.key)) return
    tr.fwd = way(n)
    land(s, true)
  }
  function undo() {
    const here = byN(tr.cur)
    const s = here && look.value !== here.key ? here : byN(here?.prev)  // a change not yet a step: back is where the person stood
    if (!s) return
    if (s !== here) tr.fwd.push(here.n)
    land(s, true)
  }
  const redo = () => { const s = byN(tr.fwd.pop()); if (s) land(s, true) }
  // the saved look is where the person is again — the caller puts it on screen (tableSave.js)
  function rest() {
    if (timer) settle()
    const at = tr.at, key = savedKey(at), steps = tr.steps
    if (!at) return
    delete store.drafts[at]
    tr.fwd = []
    settled = key
    const hit = holding(key)
    if (hit) return touch(hit)
    if (!steps.length) return  // nothing was changed here yet
    const mine = ++moves
    chain = chain.then(() => api.postViewStep(at, { query: unkey(key), kind: 'start', clean: true, text: `версія ${viewOf(at).version}` }))
      .then((s) => { steps.push(keyed(s)); if (tr.at === at && moves === mine) tr.cur = s.n }).catch(fail)
  }

  watch(() => (view.value ? slug.value : ''), open, { immediate: true })
  watch(look, (key) => {
    if (!tr.ready || route.query.v || slug.value !== tr.at) return  // a past version looked at is no step
    stop()
    pend = key
    timer = setTimeout(settle, QUIET)
  })
  onBeforeUnmount(() => timer && settle())
  // the step on screen and those it came from: the rest are roads not taken, drawn pale
  const path = computed(() => {
    const out = new Set()
    for (let s = byN(tr.cur); s && !out.has(s.n); s = byN(s.prev)) out.add(s.n)
    return out
  })
  return Object.assign(tr, { path, go, undo, redo, rest, canUndo: computed(() => !!byN(byN(tr.cur)?.prev)), canRedo: computed(() => !!tr.fwd.length) })
}
