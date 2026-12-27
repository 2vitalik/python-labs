<script setup>
import { computed, onMounted, ref } from 'vue'

import { listKey } from '../listKeys.js'
import { plural } from '../plural.js'
import { liveViews } from '../viewStore.js'
import { counts, parentOf } from '../viewTree.js'

// a folder is about to go (T514): what becomes of its views is said before it does; `yes` · `no`
const p = defineProps({ path: { type: String, required: true } })
defineEmits(['yes', 'no'])
const yes = ref()
const fate = computed(() => {
  const n = counts(liveViews())[p.path] || 0, up = parentOf(p.path)
  return n ? `Її ${n} ${plural(n, 'вид стане', 'види стануть', 'видів стануть')} ${up ? `у «${up}»` : 'без папки'}` : 'Папка зникне'
})
onMounted(() => yes.value.focus({ preventScroll: true }))
</script>

<template>
  <div>
    <div class="mb-2">{{ fate }}</div>
    <div class="d-flex gap-2" @keydown="listKey">
      <button ref="yes" type="button" class="btn btn-sm btn-danger" @click="$emit('yes')">Прибрати</button>
      <button type="button" class="btn btn-sm btn-outline-secondary" @click="$emit('no')">Скасувати</button>
    </div>
  </div>
</template>
