<script>
import { parseOption } from '../polls.js'

// «🧪 Назва» → { emoji: '🧪', title: 'Назва' }: an emoji typed at the start is the view's icon, never a part of its name —
// a rename (ViewHead) goes through it too, else the icon shows twice («🧪 🧪 Назва»)
export function nameOf(line) {
  let { emoji, text } = parseOption(line)
  while (parseOption(text).emoji === emoji && emoji) text = parseOption(text).text  // the same emoji typed twice
  return { emoji, title: text }
}
</script>

<script setup>
import { computed, onMounted, ref } from 'vue'

import { site } from '../site.js'

// the name of a new view, typed in a panel; an emoji at its start becomes the icon. Enter or «Створити» awaits
// `go({ title, emoji })`, its error stays here; «Скасувати» — `cancel`. `blocked` — why it cannot be made yet: the button greys.
// `start` — a name to begin with, picked whole: typing takes its place. The default slot — more fields between the name and the buttons (the folder, ViewFork)
const p = defineProps({ go: { type: Function, required: true }, blocked: { type: String, default: '' }, start: { type: String, default: '' } })
const emit = defineEmits(['cancel'])
const name = ref(p.start)
const SAMPLE = site.repos ? '🚫 Без репозиторію' : '🤖 Без бота'
const busy = ref(false)
const error = ref('')
const field = ref()
const why = computed(() => p.blocked || (nameOf(name.value).title ? '' : 'Назви вид'))
onMounted(() => field.value?.select())

async function make() {
  if (busy.value || why.value) return
  busy.value = true
  error.value = ''
  try {
    await p.go(nameOf(name.value))
  } catch (e) {
    error.value = e.message
  } finally {
    busy.value = false
  }
}
</script>

<template>
  <form class="d-flex flex-wrap gap-2" @submit.prevent="make">
    <input ref="field" v-model="name" class="form-control form-control-sm" :placeholder="SAMPLE" aria-label="Назва виду"
           title="Назва; емодзі на початку стане значком" :readonly="busy">
    <slot />
    <button type="submit" class="btn btn-sm btn-add" :disabled="busy || !!why" :title="why || null">Створити</button>
    <button type="button" class="btn btn-sm btn-outline-secondary" @click="emit('cancel')">Скасувати</button>
    <div v-if="error" class="w-100 small text-danger text-wrap">{{ error }}</div>
  </form>
</template>
