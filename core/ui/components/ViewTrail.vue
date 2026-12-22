<script setup>
import { onBeforeUnmount, onMounted, ref } from 'vue'

import { useTable } from '../tableCtx.js'
import Icon from './Icon.vue'
import ViewSave from './ViewSave.vue'
import ViewSteps from './ViewSteps.vue'

// the row of steps over the grid (T460 §5): ↶ ↷ and ⌘Z / ⇧⌘Z, every change of the look as a chip, and on the right what
// waits unsaved. One line of a height kept whatever it holds: the first change moves nothing under it. A phone has no
// room for both: there the ways on stand under the steps, with their words (T481)
const t = useTable()
const MAC = /Mac|iPhone|iPad/.test(navigator.platform)
const KEY = MAC ? ['⌘Z', '⇧⌘Z'] : ['Ctrl+Z', 'Ctrl+Shift+Z']
const forking = ref(false)  // the form «як новий вид»: a step's card opens it too

function keys(e) {
  const z = e.key.toLowerCase() === 'z' || (e.code === 'KeyZ' && !/^[a-z]$/i.test(e.key))  // «я» of a Ukrainian layout is that key
  if (!z || !(MAC ? e.metaKey : e.ctrlKey) || e.altKey) return
  if (e.target.closest?.('input, textarea, select, [contenteditable]')) return  // a field undoes its own typing
  e.preventDefault()
  if (e.shiftKey) t.trail.redo()
  else t.trail.undo()
}
onMounted(() => addEventListener('keydown', keys))
onBeforeUnmount(() => removeEventListener('keydown', keys))
function keep(n) {
  t.trail.go(n)
  forking.value = true
}
</script>

<template>
  <div class="vtrail">
    <span v-if="!t.named" class="count" title="Скільки студентів показано з усіх: «Студента» сховано, тож лічильник тут">{{ t.rows.length }} з {{ t.data.rows.length }}</span>
    <button type="button" class="iact" :disabled="!t.trail.canUndo" :title="`Крок назад (${KEY[0]})`" @click="t.trail.undo()"><Icon name="back" /></button>
    <button type="button" class="iact" :disabled="!t.trail.canRedo" :title="`Крок уперед (${KEY[1]})`" @click="t.trail.redo()"><Icon name="fwd" /></button>
    <ViewSteps @keep="keep" />
    <span v-if="t.trail.error" class="err" :title="t.trail.error">кроки не пишуться</span>
    <ViewSave v-model:forking="forking" class="ms-auto" />
  </div>
</template>

<style scoped>
.vtrail { display: flex; align-items: center; gap: .35rem; min-height: 2.2rem; margin: .25rem 0; white-space: nowrap; }
.count { flex-shrink: 0; margin-right: .25rem; font-size: .8rem; color: var(--bs-secondary-color); font-variant-numeric: tabular-nums; }
.iact:disabled { opacity: .35; background: none; }
@media (max-width: 575px) {
  .vtrail { flex-wrap: wrap; }
  .vtrail > .vsave { flex: 1 0 100%; }
  .vtrail > .vsave:empty { display: none; }
}
.err { flex-shrink: 0; font-size: .75rem; color: var(--bs-danger); cursor: help; }
</style>
