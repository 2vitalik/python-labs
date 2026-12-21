<script setup>
import { computed } from 'vue'

import Icon from './Icon.vue'

// a list to tick in a filter, a line an answer with how many rows hold it: { id, label, n, quiet }. What none of the rows
// hold goes last and pale, never hidden; a ticked one stays in sight wherever it is. `keep` — the order as given
const props = defineProps({ items: { type: Array, required: true }, chosen: { type: Array, default: () => [] }, keep: Boolean })
const emit = defineEmits(['pick'])
const lines = computed(() => (props.keep ? props.items : [...props.items.filter((x) => x.n), ...props.items.filter((x) => !x.n)]))
</script>

<template>
  <div class="d-flex flex-column">
    <button v-for="x in lines" :key="x.id" type="button" class="line" :class="{ on: chosen.includes(x.id), zero: !x.n }" :aria-pressed="chosen.includes(x.id)"
            :title="x.label" @click="emit('pick', x.id)">
      <Icon :name="chosen.includes(x.id) ? 'boxcheck' : 'box'" class="line-box" />
      <span class="text-truncate" :class="{ 'text-secondary': x.quiet }">{{ x.label }}</span><i>{{ x.n }}</i></button>
  </div>
</template>

<style scoped>
.line { display: flex; align-items: center; gap: .4rem; min-width: 0; padding: .1rem .5rem; border: 1px solid transparent; border-radius: .35rem;
        background: none; color: var(--bs-body-color); text-align: start; white-space: nowrap; }
.line:hover { background: var(--bs-tertiary-bg); }
.line.on { background: var(--bs-warning-bg-subtle); border-color: var(--bs-warning-border-subtle); }
.line.zero:not(.on) { color: var(--bs-tertiary-color); }
.line-box { flex-shrink: 0; color: var(--bs-secondary-color); }
.line.on .line-box { color: var(--bs-body-color); }
i { margin-left: auto; font-style: normal; font-size: .78em; color: var(--bs-secondary-color); font-variant-numeric: tabular-nums; }
</style>
