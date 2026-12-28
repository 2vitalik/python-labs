import { computed, inject, onBeforeUnmount, provide, reactive, watch } from 'vue'
import { useRoute, useRouter } from 'vue-router'

import { brickAt, whereOf } from './bricks.js'
import { load as recall, save as remember } from './local.js'
import { matches } from './studentSearch.js'
import { lookActs } from './tableActs.js'
import { brickActs } from './tableBricks.js'
import { nearestLab } from './tableCols.js'
import { changed } from './tableDiff.js'
import { editCell } from './tableEdit.js'
import { allColumns } from './tableName.js'
import { sorter } from './tableOrder.js'
import { viewActs } from './tableSave.js'
import { inScope } from './tableScope.js'
import { NAME, colOf, index, readState, rel, shown, sortOf, toQuery, toSaved, usesLab } from './tableViews.js'
import { fromPlain, passesWhere } from './tableWhere.js'
import { homeView, liveViews, load, setQuiet, store, versionsOf, viewOf } from './viewStore.js'
import { useTrail } from './viewTrail.js'

// everything the parts of /table share (T315 §12.4, T460 §7): the page makes it once — createTable() — and each part takes
// it with useTable(). The state lives in the URL; `set` and its kin write there, and all the rest follows
const KEY = Symbol('table')
export const useTable = () => inject(KEY)
const generic = (c) => (c.lab ? rel(c.key, c.lab) : c.key)  // a column whatever the lab: «другорядна» and «скільки видів» are said of it
const STATE = ['cols', 'group', 'sort', 'lab', 'w', 'stick']
const says = (q) => STATE.some((k) => k in q) || Object.keys(q).some((k) => k.startsWith('f.'))  // the URL carries a state of its own
const keyOf = (saved) => JSON.stringify(Object.entries(saved).sort())  // a look as one string: two looks are one when these are
const SIDE = 'table-side'
const NARROW = '(max-width: 900px)'  // the side panel stands over the table there (TablePage.vue)

export function createTable() {
  const route = useRoute()
  const router = useRouter()
  const data = computed(() => store.data)
  const cols = computed(() => (data.value ? allColumns(data.value) : []))
  const byKey = computed(() => index(cols.value))
  const slug = computed(() => String(route.query.view || homeView()?.slug || 'all'))
  const view = computed(() => viewOf(slug.value))
  watch(() => view.value?.slug, (s) => s && (store.last = s), { immediate: true })
  const peek = computed(() => (route.query.v ? versionsOf(slug.value).find((x) => x.n === Number(route.query.v)) : null))  // a past version looked at
  const fill = (s) => ({ ...s, lab: s.lab || (data.value ? nearestLab(data.value.labs) : 1) })
  // a bare ?view=… opens the view where the person left it: the look of their last step, while it is not the saved one
  const left = computed(() => store.drafts[slug.value])
  const asked = computed(() => (route.query.v || says(route.query) || !left.value ? route.query : { ...left.value.query, q: route.query.q }))
  // as the address and the view say it: `lab` 0 — not said; a brick named is read as what it holds now
  const said = computed(() => readState(asked.value, (peek.value || view.value)?.query, cols.value.bricks))
  const state = computed(() => fill(said.value))
  // the state as it is said — no lab while nobody picked one: that is what the address, a step and the view keep, so a
  // view's «this lab» stays the nearest one until a lab is picked
  const told = computed(() => ({ ...state.value, lab: said.value.lab }))
  const lookOf = (query) => keyOf(toSaved(readState({}, query, cols.value.bricks)))
  const look = computed(() => keyOf(toSaved(told.value)))
  const col = (id) => colOf(id, byKey.value, state.value.lab)
  const shownCols = computed(() => shown(state.value, cols.value))
  const groupCols = computed(() => state.value.group.map(col).filter(Boolean))
  const lost = computed(() => ({ group: state.value.group.filter((id) => !col(id)), sort: state.value.sort.filter((s) => !col(sortOf(s).id)) }))  // the levels whose column is no more
  // the filter with its columns found; a condition whose column is gone keeps its place and counts for nothing; one that
  // names a brick comes with the brick and its filter found the same way (`in`)
  const found = (w, deep) => ({ any: w.any, rows: w.rows.map((r) => r.map((c) => {
    const brick = deep && brickAt(c.id, cols.value.bricks, 'filter')
    return brick ? { ...c, brick, in: found(whereOf(brick), false) } : { ...c, col: col(c.id) }
  })) })
  const where = computed(() => found(state.value.where, true))
  const inside = computed(() => (data.value?.rows || []).filter(inScope))  // the rows of the groups picked for every view (tableScope.js)
  // the rows left by the search and the filter; `skip` — but for that column's own plain condition (what its totals count
  // over); where any row is enough, a column that has one counts over everyone the search left
  function pool(skip = '') {
    const found = inside.value.filter((r) => matches(r, state.value.q))
    const own = !!skip && skip in state.value.filters
    return own && where.value.any ? found : found.filter((r) => passesWhere(where.value, r, own ? skip : ''))
  }
  const rows = computed(() => {
    const levels = state.value.sort.map(sortOf).map((s) => ({ col: col(s.id), desc: s.desc })).filter((l) => l.col)
    return levels.length ? [...pool()].sort(sorter(levels)) : pool()
  })
  const dirty = computed(() => !!view.value && changed(told.value, view.value.query, cols.value))
  const quietSet = computed(() => new Set(data.value?.prefs.quiet || []))
  const usage = computed(() => {  // in how many live views each column stands
    const n = {}
    for (const v of liveViews()) for (const k of new Set(shown(fill(readState({}, v.query, cols.value.bricks)), cols.value).map(generic))) n[k] = (n[k] || 0) + 1
    return n
  })

  // a version looked at stays in the address while the look is changed: the bar over the table keeps saying which it is.
  // A grouping or a sort set by hand is no brick's any more: its name (`of`) goes unless the patch gives one
  function set(patch) {
    const of = { ...told.value.of, ...('group' in patch ? { group: '' } : {}), ...('sort' in patch ? { sort: '' } : {}), ...patch.of }
    return router.replace({ query: { ...toQuery({ ...told.value, ...(patch.filters ? { where: fromPlain(patch.filters) } : {}), ...patch, of }, slug.value), v: route.query.v } })
  }
  // the side panel of views as this browser left it — on a narrow window shut till opened there, and that is not remembered
  const narrow = matchMedia(NARROW)
  const aside = () => !narrow.matches && recall(SIDE) === '1'
  // which panel of the setup line is open (lab · cols · filters · groups · sort) and the own field it edits; the side
  // panel of views; what is lit for a moment — 'lab', 'groups', `view:<slug>`; `loose` — by kind, the brick untied here
  // last: its panel offers to write the change back into it; `named` — the name ✨ gave the look on screen: { slug, name }
  const ui = reactive({ panel: '', field: null, side: aside(), lit: '', loose: {}, named: null })
  const resized = () => (ui.side = aside())
  narrow.addEventListener('change', resized)
  onBeforeUnmount(() => narrow.removeEventListener('change', resized))
  const trail = useTrail({ route, slug, view, look, lookOf, cols, own: () => says(route.query), lab: () => state.value.lab,
                           show: (query) => router.replace({ query: { ...query, view: slug.value, q: route.query.q } }) })
  const acts = viewActs({ route, router, slug, view, peek, state: told, trail })
  let lit = 0
  const t = reactive({
    data, cols, byKey, slug, view, peek, state, told, shown: shownCols, groupCols, lost, where, inside, rows, dirty, trail,
    filters: computed(() => Object.entries(state.value.filters).map(([id, spec]) => ({ col: col(id), spec })).filter((f) => f.col)),  // the plain ones
    usesLab: computed(() => usesLab(state.value)),
    autoLab: computed(() => usesLab(state.value) && !said.value.lab),  // «ця лаба» is the nearest one, nobody picked it
    named: computed(() => state.value.cols.includes(NAME)),  // «Студент» is among the columns
    ui, col, pool, set, edit: editCell, reload: load,
    filterOf: (id) => state.value.filters[id] || '',
    ...lookActs({ state, cols, col, set }),
    ...brickActs({ state, cols, set, ui }),
    ...acts,
    fork: (body) => acts.fork(body).then((v) => (t.flash(`view:${v.slug}`), v)),  // the new view is lit where it lies
    // a look waits on a view unsaved: on the one open — what is on screen, on another — where the person left it
    waits: (v) => (v.slug === slug.value ? dirty.value && !peek.value : !!store.drafts[v.slug] && lookOf(store.drafts[v.slug].query) !== lookOf(v.query)),
    quiet: (c) => quietSet.value.has(generic(c)),
    toggleQuiet: (c) => setQuiet(quietSet.value.has(generic(c)) ? [...quietSet.value].filter((k) => k !== generic(c)) : [...quietSet.value, generic(c)]),
    used: (c) => usage.value[generic(c)] || 0,
    toggleSide() {
      t.ui.side = !t.ui.side
      if (!narrow.matches) remember(SIDE, t.ui.side ? '1' : '')
    },
    flash(what) {
      t.ui.lit = what
      clearTimeout(lit)
      lit = setTimeout(() => t.ui.lit === what && (t.ui.lit = ''), 2500)
    },
  })
  provide(KEY, t)
  return t
}
