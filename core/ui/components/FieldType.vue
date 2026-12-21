<script setup>
import { nextTick, ref, watch } from 'vue'

import IconChevron from './IconChevron.vue'
import Pop from './Pop.vue'

// the type of one's own column (T240, T470 §5): a word on a button, the list in a small panel. `open` is the form's: its Esc
// shuts the list first; shut, the list hands the focus back to the button — the next Esc is the form's still. Locked — the
// column has values: grey, and `why` says so
const type = defineModel({ type: String, required: true })
const open = defineModel('open', { type: Boolean, default: false })
defineProps({ locked: Boolean, why: String })
const btn = ref()
watch(open, (on) => !on && nextTick(() => btn.value?.focus()))
const TYPES = { bool: ['галочка з датою', 'так / ні, і коли поставлено'], select: ['вибір', 'один варіант зі списку'], multi: ['кілька', 'кілька варіантів зі списку'],
                number: ['число', 'у підсумках — сума'], text: ['текст', 'нотатка'], date: ['дата', 'день'], link: ['посилання', 'адреса http(s)://…'],
                look: ['складена', 'кілька колонок в одній клітинці'] }
const pick = (k) => {
  type.value = k
  open.value = false
}
</script>

<template>
  <span :title="locked ? why : null">
    <Pop v-model="open" width="17rem">
      <template #trigger="{ toggle }">
        <button ref="btn" type="button" class="btn btn-sm btn-outline-secondary ft" :disabled="locked" :aria-expanded="open" @click="toggle">
          {{ TYPES[type]?.[0] || type }} <IconChevron :size="10" /></button>
      </template>
      <button v-for="([word, hint], k) in TYPES" :key="k" type="button" class="ft-opt" :class="{ on: type === k }" @click="pick(k)">{{ word }} <span>{{ hint }}</span></button>
    </Pop>
  </span>
</template>

<style scoped>
.ft { white-space: nowrap; }
.ft-opt { display: block; width: 100%; padding: .25rem .45rem; border: 0; border-radius: .3rem; background: none; color: inherit; text-align: start; }
.ft-opt span { margin-left: .3rem; color: var(--bs-secondary-color); font-size: .78rem; }
.ft-opt:hover { background: var(--bs-tertiary-bg); }
.ft-opt.on { background: color-mix(in srgb, var(--bs-primary) 12%, transparent); font-weight: 600; }
</style>
