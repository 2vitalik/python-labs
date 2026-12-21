<script setup>
import { computed, onMounted, ref, useId } from 'vue'

import { useTable } from '../tableCtx.js'

// «нова» of «Зберегти як цеглинку» (T474): a name, a line of what it is for, the section the lists group it under — and
// what is set in the panel becomes a brick the look names
const props = defineProps({ kind: { type: String, required: true } })
const emit = defineEmits(['done'])
const t = useTable()
const id = useId()
const form = ref({ title: '', about: '', section: '' })
const busy = ref(false)
const error = ref('')
const name = ref()
const sections = computed(() => [...new Set(t.ready(props.kind).map((b) => b.section).filter(Boolean))])
onMounted(() => name.value?.focus())

async function make() {
  if (busy.value || !form.value.title.trim()) return
  busy.value = true
  error.value = ''
  try {
    await t.makeBrick(props.kind, Object.fromEntries(Object.entries(form.value).map(([k, v]) => [k, v.trim()])))
    emit('done')
  } catch (e) {
    error.value = e.message
  } finally {
    busy.value = false
  }
}
</script>

<template>
  <form class="bnew" @submit.prevent="make">
    <label>Назва<input ref="name" v-model="form.title" class="form-control form-control-sm" :readonly="busy"></label>
    <label>Опис — один рядок<input v-model="form.about" class="form-control form-control-sm" placeholder="що показує або кого лишає" :readonly="busy"></label>
    <label>Розділ<input v-model="form.section" class="form-control form-control-sm" :list="id" placeholder="напр. Захист" :readonly="busy"></label>
    <datalist :id><option v-for="s in sections" :key="s" :value="s" /></datalist>
    <div class="d-flex gap-2 mt-1">
      <button type="submit" class="btn btn-sm btn-success" :disabled="busy || !form.title.trim()" :title="form.title.trim() ? null : 'Назви цеглинку'">Зберегти</button>
      <button type="button" class="btn btn-sm btn-outline-secondary" @click="emit('done')">Скасувати</button>
    </div>
    <div v-if="error" class="small text-danger">{{ error }}</div>
  </form>
</template>

<style scoped>
.bnew { display: flex; flex-direction: column; gap: .35rem; }
.bnew label { display: flex; flex-direction: column; gap: .1rem; margin: 0; color: var(--bs-secondary-color); font-size: .74rem; }
</style>
