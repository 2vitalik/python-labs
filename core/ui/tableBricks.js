import { computed } from 'vue'

import { drop, has, loose, named, names, partOf, put, twin } from './brickLook.js'
import { createBrick, saveBrick } from './brickStore.js'
import { liveViews, store } from './viewStore.js'

// what /table does with bricks (T474): the ready ones, those the look names, one tied in, taken out, untied; a part of the
// look made a brick — or written into one that is there, which changes every view that names it. Each change of the look
// goes through `set`, so it is a step like any other
export function brickActs({ state, cols, set, ui }) {
  const all = computed(() => store.data?.bricks || [])
  const cut = (kind) => partOf(state.value, kind, cols.value)
  // the look names the brick in place of that whole part, and nothing waits to be written back
  async function whole(b) {
    ui.loose[b.kind] = ''
    await set(put(state.value, b, true))
    return b
  }
  return {
    bricks: all,
    ready: (kind) => all.value.filter((b) => b.kind === kind && !b.archived_at),
    brick: (slug) => cols.value.bricks[slug],
    tied: computed(() => named(state.value)),  // { cols: [slug], filter: [slug], group: slug, sort: slug }
    isTied: (b) => has(state.value, b),
    usesOf: (b) => liveViews().filter((v) => names(v.query, b.slug)),  // the live views that name it
    // a click on a ready brick: tied in beside what is there, again — taken out; `only` — in place of that whole part
    tie: (b, only = false) => set(!only && has(state.value, b) ? drop(state.value, b) : put(state.value, b, only)),
    // «відвʼязати»: what the brick holds stays in the look as its own; false — a filter that cannot be written out
    untie(b) {
      const patch = loose(state.value, b)
      if (patch) set(patch).then(() => (ui.loose[b.kind] = b.slug))
      return !!patch
    },
    cut,  // that part of the look as a brick would keep it; null — nothing to keep
    twin: (kind) => twin(cut(kind), kind, cols.value.bricks),  // the brick that holds just that already
    makeBrick: async (kind, body) => whole(await createBrick({ ...body, kind, part: cut(kind) })),
    rewriteBrick: async (b) => whole(await saveBrick(b.slug, { part: cut(b.kind) })),
  }
}
