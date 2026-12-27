<script setup>
import { computed, provide, reactive, ref, watch } from 'vue'

import { useTable } from '../tableCtx.js'
import { fold, isFolded } from '../viewFolds.js'
import { moveView } from '../viewMove.js'
import { dragging, into } from '../viewSideDrag.js'
import { LEGEND, sideKey } from '../viewSideKeys.js'
import { liveViews, store, viewOf } from '../viewStore.js'
import { chain, counts, hit, tree } from '../viewTree.js'
import Icon from './Icon.vue'
import ViewSideFolder from './ViewSideFolder.vue'
import ViewSideRecent from './ViewSideRecent.vue'
import ViewSideRow from './ViewSideRow.vue'
import ViewSideTags from './ViewSideTags.vue'

// all the views at the table's left (T460 §6): a search and the tags over them; the views in no folder, then the folders —
// a tree that folds, what is folded stays so in this browser (viewFolds.js); a search or a tag shows what it finds as one
// list, each view with its folder. A view is dragged into a folder, or onto the list — out of the folders (T497). Under
// them the latest looks and the way to the library; at the foot — the keys (viewSideKeys.js, tableKeys.js)
const t = useTable()
const side = reactive({
  error: '',
  n: computed(() => counts(liveViews())),
  // a view dropped on a folder, '' — on the list; it lights up where it now lies
  async drop(slug, folder) {
    if (viewOf(slug)?.folder === folder) return
    side.error = ''
    try {
      await moveView(slug, folder)
      t.flash(`view:${slug}`)
    } catch (e) {
      side.error = e.message
    }
  },
})
provide('viewSide', side)

const q = ref('')
const tag = ref('')
const seeking = computed(() => !!(q.value.trim() || tag.value))
const found = computed(() => liveViews().filter((v) => hit(v, q.value, tag.value)))
const all = computed(() => tree(liveViews(), store.data.prefs.folders))
const keys = (e) => sideKey(e, q, seeking.value)
const unseek = () => { q.value = ''; tag.value = '' }
// a view lit — just made or copied — is shown where it lies: its folders open, a search that would hide it let go
watch(() => t.ui.lit, (lit) => {
  const v = lit.startsWith('view:') && viewOf(lit.slice(5))
  if (!v) return
  if (!hit(v, q.value, tag.value)) unseek()
  chain(v.folder).filter(isFolded).forEach((p) => fold(p, false))
})
</script>

<template>
  <aside class="vside small" aria-label="Усі види" @keydown="keys">
    <div class="vside-in">
      <label class="vside-q">
        <Icon name="search" />
        <input v-model="q" type="search" class="form-control form-control-sm" placeholder="Знайти вид" aria-label="Знайти вид"
               title="Шукає в назві, «для чого», тегах і папці&#10;Enter — відкрити перший знайдений, ↓ — до списку">
      </label>
      <ViewSideTags v-model="tag" />
      <div v-if="side.error" class="text-danger mb-1">{{ side.error }}</div>
      <ul v-if="seeking" class="vside-list">
        <ViewSideRow v-for="v in found" :key="v.slug" :view="v" where />
        <li v-if="!found.length" class="vside-none">Нічого не знайдено · <a href="#" @click.prevent="unseek">скинути</a></li>
      </ul>
      <ul v-else class="vside-list" v-bind="into('', side.drop)">
        <ViewSideRow v-for="v in all.root" :key="v.slug" :view="v" />
        <ViewSideFolder v-for="f in all.folders" :key="f.path" :node="f" />
        <li class="vside-out" :class="{ on: dragging() }" aria-hidden="true"><Icon name="top" /> сюди — без папки</li>
      </ul>
      <ViewSideRecent />
      <RouterLink to="/table/views" class="vside-lib" title="Усі види: впорядкувати, перейменувати, архів"><Icon name="grid" /> Бібліотека видів</RouterLink>
    </div>
    <p class="vside-keys"><span class="idle"><Icon name="keys" /> V — з клавіатури</span><span class="all">{{ LEGEND }}</span></p>
  </aside>
</template>

<style scoped>
/* it stays at hand while the table scrolls: stuck under the menu, scrolled inside when longer than the window; the line of keys
   at its foot does not scroll away — nor goes under the window's edge while the page stands at its top */
.vside { position: sticky; top: calc(var(--nav-h, 3.5rem) + var(--stick-h, 0px) + .5rem); display: flex; flex-direction: column;
         max-height: calc(100vh - var(--nav-h, 3.5rem) - var(--stick-h, 0px) - 1rem); border-right: 1px solid var(--bs-border-color-translucent); }
.vside-in { min-height: 0; overflow-y: auto; padding: 0 .5rem .5rem 0; overscroll-behavior: contain; }
.vside-q { position: relative; display: block; margin-bottom: .4rem; }
.vside-q .icon { position: absolute; top: 50%; left: .5rem; transform: translateY(-50%); color: var(--bs-secondary-color); pointer-events: none; }
.vside-q input { padding-left: 1.7rem; }
.vside-list { margin: 0; padding: 0; list-style: none; }
/* the place out of the folders: a strip under the tree keeps its room, its words show while a view is dragged */
.vside-list.drop-into { outline-offset: -2px; border-radius: .3rem; }
.vside-out { display: flex; align-items: center; gap: .3rem; height: 1.75rem; padding: 0 .3rem; color: var(--bs-secondary-color); font-size: .72rem; opacity: 0; transition: opacity .15s ease; }
.vside-out.on { opacity: 1; }
.vside-none { padding: .3rem .2rem; color: var(--bs-secondary-color); }
.vside-lib { display: inline-flex; align-items: center; gap: .35rem; margin-top: .75rem; color: var(--bs-secondary-color); text-decoration: none; }
.vside-lib:hover { color: var(--bs-body-color); }
.vside-keys { position: sticky; bottom: 0; flex-shrink: 0; margin: 0; padding: .25rem .5rem .25rem .2rem; background: var(--bs-body-bg); color: var(--bs-secondary-color); font-size: .72rem; }
.vside-in :deep(:is(.vs-row, .vs-open, .vs-head)) { scroll-margin-bottom: 4.5rem; }  /* a row brought into sight is not under that line */
.vside:focus-within .idle, .vside:not(:focus-within) .all { display: none; }
@media (hover: none) { .vside-keys { display: none; } }  /* a phone has no keys */
/* a narrow window puts the panel over the table: it may not eat the screen */
@media (max-width: 900px) {
  .vside { position: static; max-height: 40vh; margin-bottom: .75rem; padding-bottom: .25rem; border-right: 0; border-bottom: 1px solid var(--bs-border-color-translucent); }
}
</style>
