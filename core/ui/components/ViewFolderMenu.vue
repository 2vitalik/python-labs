<script setup>
import { inject, nextTick, ref } from 'vue'

import { flash } from '../anchors.js'
import Icon from './Icon.vue'
import Pop from './Pop.vue'
import ViewFolderActs from './ViewFolderActs.vue'

// «⋯» at a folder of the library (T497): what is done to it, in a small panel — the page under it does not move
defineProps({ path: { type: String, required: true } })
const lib = inject('viewsLib')
const open = ref(false)
// the menu shuts, the folder lights up where it now stands
const run = (work) => lib.act(async () => {
  open.value = false
  const path = await work()
  await nextTick()
  flash(`folder-${path}`, { near: true })
})
</script>

<template>
  <Pop v-model="open" width="16rem">
    <template #trigger="{ toggle }">
      <button type="button" class="iact vfm" :class="{ lit: open }" title="Дії з папкою: підпапка, назва, перемістити, вище, нижче" :aria-expanded="open" @click.stop="toggle">
        <Icon name="more" /></button>
    </template>
    <ViewFolderActs :path :run />
  </Pop>
</template>

<style scoped>
.vfm.lit { background: var(--bs-tertiary-bg); color: var(--bs-body-color); }
</style>
