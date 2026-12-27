<script setup>
import { computed, inject, nextTick, ref } from 'vue'

import { flash } from '../anchors.js'
import { useDragSort } from '../dragSort.js'
import { isFolded } from '../viewFolds.js'
import { addFolder } from '../viewMove.js'
import { liveViews, load, orderViews, saveView, store, viewOf } from '../viewStore.js'
import { counts, pathOf, tree } from '../viewTree.js'
import Icon from './Icon.vue'
import InlineText from './InlineText.vue'
import ViewFolder from './ViewFolder.vue'

// the library in folders (T315 §8): the views in no folder first, then the folders in their order — a folder inside a
// folder (T460 §6) stands under it, a step in, after its views. A view is dragged within a folder and between them; its new
// place is told for all the live views at once (the tabs of /table keep the same order). A search hides the folders it
// finds nothing in, but keeps the ones over a find; «＋ папка» — a new folder is named right where it will stand. A folder
// folded (T497) keeps its head only — what is inside it is not listed; a search unfolds all it finds in
const props = defineProps({ views: { type: Array, required: true }, filtering: Boolean, canDrag: Boolean })
const lib = inject('viewsLib')
const all = computed(() => counts(liveViews()))
const found = computed(() => counts(props.views))
// one flat list, each folder at its depth: a drop zone inside another would take its drops
const sections = computed(() => {
  const t = tree(props.views, [...store.data.prefs.folders, ...liveViews().map((v) => v.folder)])
  const out = []
  const walk = (list, depth) => list.forEach((f) => {
    if (props.filtering && !found.value[f.path]) return
    const shut = !props.filtering && isFolded(f.path)
    out.push({ name: f.path, label: f.name, depth, list: f.views, total: all.value[f.path] || 0, inner: f.kids.length, shut, fixed: props.filtering })
    if (!shut) walk(f.kids, depth + 1)
  })
  walk(t.folders, 0)
  // «no folder» stays, empty, as a place to drop on
  if (t.root.length || (!props.filtering && out.length)) out.unshift({ name: '', list: t.root, total: liveViews().filter((v) => !v.folder).length })
  return out
})

function move(from, to) {
  const zone = (name) => sections.value.find((s) => s.name === name)?.list || []
  const v = zone(from.zone)[from.i]
  const before = zone(to.zone)[to.i]
  const rest = zone(to.zone).filter((x) => x !== v)
  const order = liveViews().map((x) => x.slug).filter((s) => s !== v.slug)
  // before a row · after the folder's last one · at the very end (an empty folder)
  const at = before ? order.indexOf(before.slug) : rest.length ? order.indexOf(rest.at(-1).slug) + 1 : order.length
  order.splice(at, 0, v.slug)
  if (to.zone === from.zone) return lib.act(() => orderViews(order))
  // the row lands at once, in its folder and place; the server hears the folder first, so the order's answer has it
  v.folder = to.zone
  order.forEach((s, i) => (viewOf(s).order = i))
  store.data.views.sort((a, b) => a.order - b.order)
  lib.act(async () => {
    try {
      await saveView(v.slug, { folder: to.zone })
      await orderViews(order)
    } catch (e) {
      load()
      throw e
    }
  })
}
const drag = useDragSort(move)

const adding = ref(false)
async function add(name) {
  const path = pathOf(name)  // «a/b» — a folder inside a folder
  await addFolder(path)
  adding.value = false
  await nextTick()
  flash(`folder-${path}`, { near: true })
}
</script>

<template>
  <div class="vfolders">
    <TransitionGroup tag="div" name="vsec">
      <ViewFolder v-for="s in sections" :key="s.name" v-bind="s" :drag :can-drag />
    </TransitionGroup>
    <div class="vfolders-add">
      <h2 v-if="adding" class="vfolders-new"><Icon name="folder" /><InlineText :save="add" can fresh required placeholder="Назва папки" @drop="adding = false" /></h2>
      <button v-else type="button" class="btn btn-sm btn-add" :disabled="filtering" :title="filtering ? 'Спершу скинь пошук — нова папка порожня, її не буде видно' : 'Нова папка'"
              @click="adding = true"><Icon name="plus" /> папка</button>
    </div>
  </div>
</template>

<style scoped>
.vfolders-add { margin-top: .75rem; }
/* a folder inside comes with its parent unfolding, and goes at once */
.vsec-enter-active { transition: opacity .22s ease; }
.vsec-enter-from { opacity: 0; }
.vsec-leave-active { display: none; }
@media (prefers-reduced-motion: reduce) { .vsec-enter-active { transition: none; } }
.vfolders-new { display: flex; align-items: center; gap: .4rem; margin: 0; font-size: 1rem; font-weight: 600; }
.vfolders-new .icon { color: var(--bs-secondary-color); }
</style>
