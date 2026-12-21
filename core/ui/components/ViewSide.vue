<script setup>
import { computed, provide, reactive, ref, watch } from 'vue'

import { load as recall, save as remember } from '../local.js'
import { useTable } from '../tableCtx.js'
import { liveViews, store, viewOf } from '../viewStore.js'
import { chain, counts, hit, tree } from '../viewTree.js'
import Icon from './Icon.vue'
import ViewSideFolder from './ViewSideFolder.vue'
import ViewSideRecent from './ViewSideRecent.vue'
import ViewSideRow from './ViewSideRow.vue'
import ViewSideTags from './ViewSideTags.vue'

// all the views at the table's left (T460 §6): a search and the tags over them; the views in no folder, then the folders —
// a tree that folds, what is folded stays so in this browser; a search or a tag shows what it finds as one list, each view
// with its folder. Under them the latest looks and the way to the library
const t = useTable()
const FOLDED = 'table-side-folded'
const read = () => { try { return JSON.parse(recall(FOLDED) || '[]') } catch { return [] } }
const side = reactive({
  folded: read(),
  error: '',
  n: computed(() => counts(liveViews())),
  full: (list) => list.filter((f) => side.n[f.path]),  // an empty folder is the library's business
  isFolded: (path) => side.folded.includes(path),
  fold(path, on) {
    side.folded = on ? [...side.folded, path] : side.folded.filter((x) => x !== path)
    remember(FOLDED, JSON.stringify(side.folded))
  },
})
provide('viewSide', side)

const q = ref('')
const tag = ref('')
const seeking = computed(() => !!(q.value.trim() || tag.value))
const found = computed(() => liveViews().filter((v) => hit(v, q.value, tag.value)))
const all = computed(() => tree(liveViews(), store.data.prefs.folders))
const unseek = () => { q.value = ''; tag.value = '' }
// a view lit — just made or copied — is shown where it lies: its folders open, a search that would hide it let go
watch(() => t.ui.lit, (lit) => {
  const v = lit.startsWith('view:') && viewOf(lit.slice(5))
  if (!v) return
  if (!hit(v, q.value, tag.value)) unseek()
  chain(v.folder).filter(side.isFolded).forEach((p) => side.fold(p, false))
})
</script>

<template>
  <aside class="vside small" aria-label="Усі види">
    <label class="vside-q">
      <Icon name="search" />
      <input v-model="q" type="search" class="form-control form-control-sm" placeholder="Знайти вид" aria-label="Знайти вид"
             title="Шукає в назві, «для чого», тегах і папці" @keydown.esc="q = ''">
    </label>
    <ViewSideTags v-model="tag" />
    <div v-if="side.error" class="text-danger mb-1">{{ side.error }}</div>
    <ul v-if="seeking" class="vside-list">
      <ViewSideRow v-for="v in found" :key="v.slug" :view="v" where />
      <li v-if="!found.length" class="vside-none">Нічого не знайдено · <a href="#" @click.prevent="unseek">скинути</a></li>
    </ul>
    <ul v-else class="vside-list">
      <ViewSideRow v-for="v in all.root" :key="v.slug" :view="v" />
      <ViewSideFolder v-for="f in side.full(all.folders)" :key="f.path" :node="f" />
    </ul>
    <ViewSideRecent />
    <RouterLink to="/table/views" class="vside-lib" title="Усі види: впорядкувати, перейменувати, архів"><Icon name="grid" /> Бібліотека видів</RouterLink>
  </aside>
</template>

<style scoped>
/* it stays at hand while the table scrolls: stuck under the menu, scrolled inside when longer than the window */
.vside { position: sticky; top: calc(var(--nav-h, 3.5rem) + var(--stick-h, 0px) + .5rem); max-height: calc(100vh - var(--nav-h, 3.5rem) - var(--stick-h, 0px) - 1rem);
         overflow-y: auto; padding: 0 .5rem .5rem 0; border-right: 1px solid var(--bs-border-color-translucent); overscroll-behavior: contain; }
.vside-q { position: relative; display: block; margin-bottom: .4rem; }
.vside-q .icon { position: absolute; top: 50%; left: .5rem; transform: translateY(-50%); color: var(--bs-secondary-color); pointer-events: none; }
.vside-q input { padding-left: 1.7rem; }
.vside-list { margin: 0; padding: 0; list-style: none; }
.vside-none { padding: .3rem .2rem; color: var(--bs-secondary-color); }
.vside-lib { display: inline-flex; align-items: center; gap: .35rem; margin-top: .75rem; color: var(--bs-secondary-color); text-decoration: none; }
.vside-lib:hover { color: var(--bs-body-color); }
/* a narrow window puts the panel over the table: it may not eat the screen */
@media (max-width: 900px) {
  .vside { position: static; max-height: 40vh; margin-bottom: .75rem; padding: 0 .25rem .5rem 0; border-right: 0; border-bottom: 1px solid var(--bs-border-color-translucent); }
}
</style>
