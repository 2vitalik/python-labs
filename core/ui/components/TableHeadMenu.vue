<script setup>
import { onMounted, onUnmounted, ref, watch } from 'vue'

import { useTable } from '../tableCtx.js'
import FilterControl from './FilterControl.vue'
import Icon from './Icon.vue'
import TableHeadOrder from './TableHeadOrder.vue'
import TableHeadShow from './TableHeadShow.vue'

// a column's menu under its header (T315 §3, T460 §4): its full name; the order — sort, group; its filter; how it stands —
// «другорядна», hide, its field, «Студент» sticking at the left. On the body and fixed to the header: the table scrolls and
// would clip it, so it follows the header as the page scrolls or the table changes; Esc or a press outside closes it
const props = defineProps({ c: { type: Object, required: true }, anchor: { type: Object, required: true } })
const emit = defineEmits(['close'])
const t = useTable()
const box = ref()
const at = ref({})
const id = props.c.id

function place() {
  const r = props.anchor.getBoundingClientRect()
  at.value = { left: `${Math.max(4, Math.min(r.left, innerWidth - 324))}px`, top: `${r.bottom + 2}px`, maxHeight: `${Math.max(220, innerHeight - r.bottom - 12)}px` }
}
const away = (e) => !box.value?.contains(e.target) && !props.anchor.contains(e.target) && emit('close')  // its header toggles it itself
const key = (e) => e.key === 'Escape' && emit('close')
function listen(f) {
  document[f]('mousedown', away)
  document[f]('keydown', key)
  window[f]('scroll', place, true)  // any scroll: the page's or the table's own
  window[f]('resize', place)
}
onMounted(() => {
  place()
  listen('addEventListener')
})
onUnmounted(() => listen('removeEventListener'))
watch(() => t.state, place, { flush: 'post' })
</script>

<template>
  <Teleport to="body">
    <div ref="box" class="hmenu card shadow" :style="at">
      <div class="ttl text-truncate" :title="c.title">{{ c.title }}</div>
      <TableHeadOrder :c />
      <div class="sec">
        <div class="cap"><Icon name="filter" /> Фільтр</div>
        <FilterControl :col="c" :spec="t.state.filters[id] || ''" :rows="t.pool(id)" @set="(s) => t.setFilter(id, s)" />
      </div>
      <TableHeadShow :c class="sec" @close="emit('close')" />
    </div>
  </Teleport>
</template>

<style scoped>
.hmenu { position: fixed; z-index: 1030; width: 20rem; padding: .35rem; overflow-y: auto; font-size: .85rem; text-align: start; white-space: normal; }
.ttl { flex-shrink: 0; padding: .15rem .5rem .35rem; font-weight: 600; }
.hmenu :deep(.it) { display: flex; align-items: center; gap: .5rem; flex: 1; width: 100%; min-width: 0; margin: 0; padding: .25rem .5rem; border: 0; border-radius: .3rem;
                    background: none; color: var(--bs-body-color); text-align: start; white-space: nowrap; cursor: pointer; }
.hmenu :deep(.it:hover) { background: var(--bs-tertiary-bg); }
.hmenu :deep(.it.on) { background: var(--bs-secondary-bg); font-weight: 500; }
.hmenu :deep(.it > .icon:first-child) { color: var(--bs-secondary-color); }
.hmenu :deep(.lv) { color: var(--bs-secondary-color); font-size: .72rem; font-weight: 400; }
.hmenu :deep(.lvl) { flex-shrink: 0; padding: .1rem .4rem; border: 0; border-radius: .3rem; background: none; color: var(--act-add); font-size: .78rem; white-space: nowrap; opacity: .75; }
.hmenu :deep(.lvl:hover) { opacity: 1; background: color-mix(in srgb, var(--act-add) 10%, transparent); }
.hmenu :deep(.lvl.off) { color: var(--bs-secondary-color); }
.hmenu :deep(.lvl.off:hover) { background: var(--bs-tertiary-bg); }
.sec { margin-top: .35rem; padding-top: .35rem; border-top: 1px solid var(--bs-border-color-translucent); }
.sec > .fc, .sec > .cap { padding: 0 .5rem; }
.cap { display: flex; align-items: center; gap: .35rem; margin-bottom: .25rem; font-size: .72rem; color: var(--bs-secondary-color); }
@media (max-width: 575px) {
  .hmenu { inset: auto .5rem .5rem .5rem !important; width: auto; max-height: 70vh !important; }
}
</style>
