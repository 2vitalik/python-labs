<script setup>
import { ref } from 'vue'

import ColPick from './ColPick.vue'
import Icon from './Icon.vue'
import Pop from './Pop.vue'

// «＋ …» of «Фільтри»: a column out of all, picked in a list that floats over the panel — nothing under it moves. Any
// column will do, one already filtered too: two conditions may ask the same column. `small` — the light one at a row's end
const props = defineProps({ word: { type: String, required: true }, title: { type: String, default: '' }, small: Boolean, start: Boolean })
const emit = defineEmits(['pick'])
const open = ref(props.start)
function pick(col) {
  open.value = false
  emit('pick', col)
}
</script>

<template>
  <Pop v-model="open" width="18rem" class="fadd">
    <template #trigger="{ toggle }">
      <button type="button" :class="[small ? 'fadd-small' : 'btn btn-sm btn-add py-0', { active: open }]" :aria-expanded="open" :title @click="toggle">
        <Icon name="plus" /> {{ word }}</button>
    </template>
    <ColPick @pick="pick" />
  </Pop>
</template>

<style scoped>
.fadd { flex-shrink: 0; }
.fadd-small { display: inline-flex; align-items: center; gap: .2rem; padding: .05rem .35rem; border: 0; border-radius: .3rem; background: none;
              color: var(--act-add); font-size: .78rem; white-space: nowrap; opacity: .75; }
.fadd-small:hover, .fadd-small.active { opacity: 1; background: color-mix(in srgb, var(--act-add) 10%, transparent); }
</style>
