<script setup>
import { computed } from 'vue'

import FilterLines from './FilterLines.vue'

// a text column of a few values (a group) ticked out of them, with how many of `rows` hold each: =a,b — exactly one of
// these; nothing ticked — no condition. A ticked value no row holds any more stays among them
const props = defineProps({ col: { type: Object, required: true }, values: { type: Array, required: true }, spec: { type: String, default: '' },
                            rows: { type: Array, default: () => [] } })
const emit = defineEmits(['set'])
const ticked = computed(() => (props.spec[0] === '=' ? props.spec.slice(1).split(',') : []))
const items = computed(() => {
  const n = {}
  for (const r of props.rows) n[props.col.get(r)] = (n[props.col.get(r)] || 0) + 1
  return [...new Set([...props.values, ...ticked.value])].map((v) => ({ id: v, label: v, n: n[v] || 0 }))
})
function tick(v) {
  const next = ticked.value.includes(v) ? ticked.value.filter((x) => x !== v) : [...ticked.value, v]
  emit('set', next.length ? `=${next.join()}` : '')
}
</script>

<template>
  <FilterLines :items :chosen="ticked" @pick="tick" />
</template>
