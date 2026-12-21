<script setup>
import { onBeforeUnmount, ref, watch } from 'vue'

import { useTable } from '../tableCtx.js'
import { editVersion } from '../viewStore.js'
import Icon from './Icon.vue'

// the quiet line a save leaves (T315 §7): the version it made, and a note to give it. It stays 15 s, or as long as the
// note field is open
const p = defineProps({ n: { type: Number, required: true } })
const t = useTable()
const late = ref(false)
const noting = ref(false)
const note = ref('')
const noted = ref('')
const busy = ref(false)
const error = ref('')
const field = ref()
const timer = setTimeout(() => (late.value = true), 15000)
onBeforeUnmount(() => clearTimeout(timer))
watch(noting, (on) => on && field.value?.focus(), { flush: 'post' })

// Enter or leaving the field; once closed (Esc, saved) a late blur does nothing
async function addNote() {
  const text = note.value.trim()
  if (!noting.value || busy.value) return
  if (!text) return (noting.value = false)
  busy.value = true
  error.value = ''
  try {
    noted.value = (await editVersion(t.slug, p.n, { note: text })).note
    noting.value = false
  } catch (e) {
    error.value = e.message
  } finally {
    busy.value = false
  }
}
</script>

<template>
  <span v-if="!late || noting" class="saved">
    <span class="what"><Icon name="check" class="text-success" /> збережено · версія {{ n }}</span>
    <span v-if="noted" class="what fst-italic text-truncate" :title="noted">{{ noted }}</span>
    <input v-else-if="noting" ref="field" v-model="note" class="form-control form-control-sm note" placeholder="що змінилось — Enter" aria-label="Нотатка версії"
           :readonly="busy" @keydown.enter.prevent="addNote" @keydown.esc="noting = false" @blur="addNote">
    <button v-else type="button" class="more-field" @click="noting = true">＋ нотатка</button>
    <span v-if="error" class="text-danger text-truncate" :title="error">{{ error }}</span>
  </span>
</template>

<style scoped>
.saved { display: flex; align-items: center; gap: .5rem; min-width: 0; white-space: nowrap; }
.what { min-width: 0; color: var(--bs-secondary-color); }
.note { width: 14rem; min-width: 6rem; flex-shrink: 1; }
</style>
