<script setup>
import { inject, nextTick, ref } from 'vue'

import { flash } from '../anchors.js'
import { moveView } from '../viewMove.js'
import FolderPick from './FolderPick.vue'
import Icon from './Icon.vue'
import Pop from './Pop.vue'

// «у папку» on a view's row in the library (T497): the folders in a small panel — a click puts the view there and lights it
// in its new place. What dragging the row by its grip does, without dragging
const props = defineProps({ view: { type: Object, required: true } })
const lib = inject('viewsLib')
const open = ref(false)
const go = (folder) => lib.act(async () => {
  open.value = false
  await moveView(props.view.slug, folder)
  await nextTick()
  flash(`view-${props.view.slug}`, { near: true })
})
</script>

<template>
  <Pop v-model="open" width="17rem">
    <template #trigger="{ toggle }">
      <button type="button" class="iact" :class="{ lit: open }" title="Перемістити в іншу папку" :aria-expanded="open" @click="toggle"><Icon name="folderin" /></button>
    </template>
    <div class="small text-secondary mb-1">Куди покласти «{{ view.title }}»</div>
    <FolderPick :at="view.folder" @pick="go" />
  </Pop>
</template>
