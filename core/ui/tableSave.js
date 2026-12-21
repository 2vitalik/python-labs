import { watch } from 'vue'

import { toSaved } from './tableViews.js'
import { say } from './viewNotice.js'
import { DRAFTS, createView, loadVersions, saveView, store } from './viewStore.js'

// what is done with the look on screen (T315 §7, T460 §5): saved into its view, made a view of its own, put back. A look
// changed and not saved is the person's last step on the view (viewTrail.js) — it waits on the server, not in one browser
export function viewActs({ route, router, slug, view, peek, state, trail }) {
  const bare = (s) => router.replace({ query: { view: s } })
  watch(() => route.query.v, (v) => v && !store.versions && loadVersions(), { immediate: true })

  // back to the look the view keeps; the changed looks stay among the steps
  function reset() {
    trail.rest()
    return bare(slug.value)
  }
  async function save(note = '') {
    await saveView(slug.value, { query: toSaved(state.value), ...(note ? { note } : {}) })
    trail.rest()
    await bare(slug.value)
  }
  // what is on screen becomes a view of its own, made from this one — or from the version looked at; this one stays as
  // saved. The new one is not put on the tabs: it lies in the folder given, else its source's, else «Чернетки»
  async function fork(body) {
    const from = view.value
    const v = await createView({ folder: from.folder || DRAFTS, pinned: false, ...body, query: toSaved(state.value), parent: from.slug, parent_version: peek.value?.n || from.version })
    trail.rest()
    await router.push({ query: { view: v.slug } })
    if (!v.pinned) say(`«${v.title}» — ${v.folder ? `у папці «${v.folder}»` : 'без папки'}, не на вкладках`, 'на вкладки', () => saveView(v.slug, { pinned: true }))
    return v
  }
  return { reset, save, fork, open: (next) => router.push({ query: { view: next } }), unpeek: () => bare(slug.value) }
}
