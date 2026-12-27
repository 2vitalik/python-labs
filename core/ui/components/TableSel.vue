<script setup>
import { computed, onMounted, onUnmounted } from 'vue'

import { useTable } from '../tableCtx.js'
import Icon from './Icon.vue'

// the strip under the grid while rows are picked (T470 §5, T510): how many of the rows shown, what an edit will do, all of them,
// none; Esc lets them go too — unless a cell's editor is open, Esc is its. «записано N» — for a moment after an edit went to all,
// even when the edited rows have just left through the filter
const props = defineProps({ sel: { type: Object, required: true } })
const t = useTable()
const n = computed(() => t.rows.filter((r) => props.sel.has(r.nick)).length)
const wrote = computed(() => (t.ui.lit.startsWith('wrote:') ? t.ui.lit.slice(6) : ''))
function key(e) {
  if (e.key !== 'Escape' || !props.sel.nicks.size || document.querySelector('.tedit') || e.target.closest?.('input, textarea, select')) return
  props.sel.clear()
}
onMounted(() => document.addEventListener('keydown', key))
onUnmounted(() => document.removeEventListener('keydown', key))
</script>

<template>
  <Transition name="tsel">
    <div v-if="n || wrote" class="tsel">
      <b v-if="n">Вибрано {{ n }}</b>
      <span v-if="n" class="why">· правка клітинки у вибраному рядку запишеться всім {{ n }}</span>
      <button v-if="n && n < t.rows.length" type="button" class="sb" @click="sel.all(t.rows.map((r) => r.nick))"><Icon name="boxcheck" /> вибрати всіх показаних</button>
      <button v-if="n" type="button" class="sb" @click="sel.clear()"><Icon name="x" /> зняти</button>
      <Transition name="tsel"><span v-if="wrote" class="wrote"><Icon name="check" /> записано {{ wrote }}</span></Transition>
    </div>
  </Transition>
</template>

<style scoped>
.tsel { display: flex; align-items: center; gap: .4rem; min-width: 0; overflow: hidden; white-space: nowrap; }
.tsel b { font-weight: 600; color: var(--bs-primary-text-emphasis); }
.why { overflow: hidden; text-overflow: ellipsis; color: var(--bs-secondary-color); }
.sb { display: inline-flex; flex-shrink: 0; align-items: center; gap: .25rem; padding: 0 .35rem; border: 0; border-radius: .3rem; background: none;
      color: var(--bs-secondary-color); line-height: 1.6; }
.sb:hover { background: var(--bs-tertiary-bg); color: var(--bs-body-color); }
.wrote { display: inline-flex; flex-shrink: 0; align-items: center; gap: .2rem; color: var(--act-met); }
.tsel-enter-active, .tsel-leave-active { transition: opacity .15s; }
.tsel-enter-from, .tsel-leave-to { opacity: 0; }
@media (max-width: 767.98px) { .why { display: none; } }
</style>
