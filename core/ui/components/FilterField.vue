<script setup>
import { ref, watch } from 'vue'

// a filter typed in: a number from–to, a text's substring. Typed values apply as they are typed (a press outside closes the
// menu before a field could report a change); a condition set elsewhere — the line of totals, «є» — comes back into the fields
const props = defineProps({ col: { type: Object, required: true }, spec: { type: String, default: '' } })
const emit = defineEmits(['set'])
const from = ref('')
const to = ref('')
const text = ref('')
const range = () => (from.value !== '' || to.value !== '' ? `${from.value}-${to.value}` : '')
watch(() => props.spec, (s) => {
  if (s === (props.col.type === 'number' ? range() : text.value)) return  // it came from these fields: leave them as typed
  const m = s.match(/^(\d*\.?\d*)-(\d*\.?\d*)$/)
  from.value = m?.[1] || ''
  to.value = m?.[2] || ''
  text.value = s === '+' || s === '-' ? '' : s
}, { immediate: true })
</script>

<template>
  <div v-if="col.type === 'number'" class="d-flex align-items-center gap-1 mb-1">
    від <input v-model="from" type="number" step="any" class="form-control form-control-sm" @input="emit('set', range())">
    до <input v-model="to" type="number" step="any" class="form-control form-control-sm" @input="emit('set', range())">
  </div>
  <input v-else v-model.trim="text" class="form-control form-control-sm mb-1" placeholder="містить…" @input="emit('set', text)">
</template>

<style scoped>
input[type=number] { width: 5rem; }
</style>
