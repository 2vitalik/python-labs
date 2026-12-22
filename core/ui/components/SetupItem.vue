<script setup>
import { ref, watch } from 'vue'

import { draftOf } from '../fieldDraft.js'
import { useTable } from '../tableCtx.js'
import Pop from './Pop.vue'
import SetupChip from './SetupChip.vue'

// a word of the setup line with its panel (T460): t.ui.panel names the one open. The panel hangs from its word to the right,
// or to the left where the window ends — as wide as the wider side lets it, up to `rem`, so it never leaves the window.
// Taller than what is under the word it slides up and stands beside it (T481)
// Slots: `value` — what is set, in the chip; the default one — the panel
const props = defineProps({ name: String, rem: Number, icon: String, word: String, set: Boolean, bare: Boolean, title: String, clear: String, lit: Boolean })
const emit = defineEmits(['clear'])
const t = useTable()
const pop = ref()
const width = ref(`${props.rem}rem`)
function turn(on) {
  if (on) t.ui.panel = props.name
  else if (t.ui.panel === props.name) t.ui.panel = ''
  if (!on && props.name === 'cols' && !draftOf(t.ui.field)) t.ui.field = null  // a form left half-typed is there when the panel opens again
}
watch(() => t.ui.panel === props.name, (on) => {
  const r = on && pop.value?.$el.getBoundingClientRect()
  if (r) width.value = `min(${props.rem}rem, ${Math.round(Math.max(innerWidth - r.left, r.right) - 16)}px)`
})
</script>

<template>
  <Pop ref="pop" beside :model-value="t.ui.panel === name" :width @update:model-value="turn">
    <template #trigger="{ toggle, open }">
      <SetupChip :icon :word :set :bare :open :title :clear :lit @open="toggle" @clear="emit('clear')"><slot name="value" /></SetupChip>
    </template>
    <slot />
  </Pop>
</template>
