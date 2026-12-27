<script setup>
import { computed, onMounted, ref } from 'vue'

import { listKey } from '../listKeys.js'
import { folderTree } from '../viewMove.js'
import { liveViews } from '../viewStore.js'
import { counts, pathOf, rows, within } from '../viewTree.js'
import Icon from './Icon.vue'

// where a view or a folder goes (T497): every folder as a row at its depth, the place out of them first, a new folder
// typed at the foot — one inside another by its path, «Шаблони / Лаба 3». `at` — where the thing lies now: marked, not to
// be picked; `skip` — the folder being moved: it cannot go into itself; `top` — what the place out of the folders is called;
// `clash(path)` — the place has a folder of that name already: not to be picked either, and it says so. ↑ ↓ go over the
// places from the first one on, the new folder's field after the last; Esc clears that field, an empty one leaves Esc to the owner
const p = defineProps({ at: { type: String, default: '' }, skip: String, top: { type: String, default: 'без папки' }, clash: Function })
const emit = defineEmits(['pick'])
const root = ref()
const free = (path) => !p.skip || !within(path, p.skip)
const taken = (path) => !!p.clash?.(path)
const TAKEN = 'там уже є папка з такою назвою'
const list = computed(() => rows(folderTree().folders).filter((f) => free(f.path)))
const n = computed(() => counts(liveViews()))
const name = ref('')
const fresh = computed(() => pathOf(name.value, list.value.map((f) => f.path)))
const can = computed(() => !!fresh.value && fresh.value !== p.at && free(fresh.value) && !taken(fresh.value))
function clear(e) {
  if (name.value) e.stopPropagation()
  name.value = ''
}
onMounted(() => root.value.querySelector('.fpick-row:not(:disabled), input').focus({ preventScroll: true }))
</script>

<template>
  <div ref="root" class="fpick" @keydown="listKey">
    <div class="fpick-list">
      <button type="button" class="fpick-row" :disabled="!at || taken('')" :title="taken('') ? TAKEN : null" @click="emit('pick', '')">
        <Icon name="top" /><span class="fpick-name">{{ top }}</span><small v-if="!at">тут</small><small v-else-if="taken('')">така є</small>
      </button>
      <button v-for="f in list" :key="f.path" type="button" class="fpick-row" :style="{ '--depth': f.depth }" :disabled="f.path === at || taken(f.path)"
              :title="taken(f.path) ? TAKEN : f.path"
              @click="emit('pick', f.path)">
        <Icon name="folder" /><span class="fpick-name">{{ f.name }}</span><small>{{ f.path === at ? 'тут' : taken(f.path) ? 'така є' : n[f.path] || '' }}</small>
      </button>
    </div>
    <form class="fpick-new" title="Нова папка; вкладена — шляхом: «Шаблони / Лаба 3»" @submit.prevent="can && emit('pick', fresh)">
      <input v-model="name" class="form-control form-control-sm" placeholder="нова папка" aria-label="Нова папка" @keydown.esc="clear">
      <button type="submit" class="iact add" :disabled="!can" title="Створити папку й покласти сюди"><Icon name="plus" /></button>
    </form>
  </div>
</template>

<style scoped>
.fpick-list { --depth: 0; max-height: min(22rem, var(--pop-room, 22rem) - 3rem); margin: 0 -.25rem; overflow-y: auto; overscroll-behavior: contain; }
.fpick-row { display: flex; align-items: center; gap: .4rem; width: 100%; padding: .25rem .5rem .25rem calc(.5rem + var(--depth, 0) * 1.1rem); border: 0;
             border-radius: .3rem; background: none; color: var(--bs-body-color); text-align: start; }
.fpick-row:hover:not(:disabled) { background: var(--bs-tertiary-bg); }
.fpick-row:disabled { color: var(--bs-secondary-color); }
.fpick-row:focus-visible { outline: 2px solid var(--bs-primary); outline-offset: -2px; }
.fpick-row .icon { flex: none; color: var(--bs-secondary-color); }
.fpick-name { flex: 1; min-width: 0; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
.fpick-row small { flex: none; color: var(--bs-secondary-color); font-size: .72rem; }
.fpick-new { display: flex; align-items: center; gap: .25rem; margin-top: .4rem; padding-top: .4rem; border-top: 1px solid var(--bs-border-color-translucent); }
.fpick-new .iact:disabled { opacity: .35; }
</style>
