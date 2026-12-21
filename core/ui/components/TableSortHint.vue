<script setup>
import { computed, onBeforeUnmount, onMounted } from 'vue'

import { useTable } from '../tableCtx.js'

// by a header just clicked while the table stands in groups (T460 §4): the order is inside the groups — and the way to
// have everyone in one list. It floats under the whole head — the line of totals stays free to click — moves nothing, and
// goes by itself; the mouse over it keeps it
const props = defineProps({ anchor: { type: Object, required: true } })
const emit = defineEmits(['close'])
const t = useTable()
const at = computed(() => {
  const r = props.anchor.getBoundingClientRect()
  const head = props.anchor.closest('thead').getBoundingClientRect()
  return { top: `${head.bottom + 6}px`, left: `${Math.max(8, Math.min(r.left, innerWidth - 340))}px` }
})
let timer = 0
const wait = () => (timer = setTimeout(() => emit('close'), 7000))
const hold = () => clearTimeout(timer)
function flat() {
  t.set({ group: [] })
  emit('close')
}
onMounted(wait)
onBeforeUnmount(hold)
</script>

<template>
  <Teleport to="body">
    <div class="sort-hint shadow-sm" :style="at" role="status" @mouseenter="hold" @mouseleave="wait">
      <span>Порядок — усередині груп: {{ t.groupCols.map((c) => c.short).join(' → ') }}</span>
      <button type="button" class="btn btn-sm btn-outline-secondary py-0" @click="flat">Зняти групи</button>
    </div>
  </Teleport>
</template>

<style scoped>
.sort-hint { position: fixed; z-index: 1050; display: flex; align-items: center; gap: .6rem; max-width: 21rem; padding: .35rem .6rem;
             border: 1px solid var(--bs-border-color); border-radius: .5rem; background: var(--bs-body-bg); font-size: .82rem; }
.sort-hint .btn { white-space: nowrap; font-size: .8rem; }
</style>
