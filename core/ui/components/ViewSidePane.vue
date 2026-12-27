<script setup>
import { computed, inject, ref } from 'vue'

import { viewOf } from '../viewStore.js'
import BackRow from './BackRow.vue'
import FolderPick from './FolderPick.vue'
import ViewFolderActs from './ViewFolderActs.vue'

// what stands in place of the tree in the side panel (T514): a folder's menu, or «куди» for a view. Not a floating panel:
// the tree scrolls in a box of its own and would cut it. Esc, or «←» as a key too, leads back to the tree (viewSideEdit.js)
const side = inject('viewSide')
const { slug, path, start } = side.pane
const view = computed(() => viewOf(slug))
const keys = ref(side.pane.keys)  // the last touch was a key: the place it stands on is ringed — WebKit does not do it by itself
function key(e) {
  keys.value = true
  if (e.key === 'ArrowLeft' && !e.metaKey && !e.target.matches('input')) e.currentTarget.querySelector('.back').click()
  else if (e.key === 'Escape') side.back()
  else return
  e.preventDefault()
  e.stopPropagation()  // Esc here must not let the picked rows of the table go (TableSel.vue)
}
</script>

<template>
  <div class="vspane" :class="{ keys }" @keydown="key" @pointerdown="keys = false">
    <template v-if="slug">
      <BackRow @click="side.back()">Куди покласти «{{ view?.title }}»</BackRow>
      <FolderPick :at="view?.folder" @pick="(folder) => side.put(slug, folder)" />
    </template>
    <ViewFolderActs v-else :path :start :run="side.run" :back="side.back" drop />
  </div>
</template>

<style scoped>
/* the list of folders scrolls by itself, the field for a new one stays at its foot */
.vspane, .vspane :deep(:is(.vfa, .fpick)) { display: flex; flex-direction: column; min-height: 0; }
.vspane { overflow-y: auto; padding: .1rem .5rem .5rem .2rem; }
.vspane :deep(.fpick-list) { max-height: none; min-height: 3.5rem; margin: 0; }
.vspane :deep(:is(button, input)) { scroll-margin-bottom: 2.5rem; }  /* not under the panel's foot */
.vspane.keys :deep(button:focus) { outline: 2px solid var(--bs-primary); outline-offset: -2px; }
</style>
