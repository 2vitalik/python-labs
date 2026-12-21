<script setup>
import { computed, inject, ref } from 'vue'

import { saveBrick } from '../brickStore.js'
import { plural } from '../plural.js'
import Pop from './Pop.vue'

// «Повернути цей вміст» (T474): what a brick holds is its views' look too — first it says which of them will change.
// The content it holds now has nothing to come back to: the button stays, grey, and says so
const props = defineProps({ brick: { type: Object, required: true }, part: { type: Object, required: true }, live: { type: Array, required: true } })
const lib = inject('viewsLib')
const open = ref(false)
const spell = (part) => JSON.stringify(Object.entries(part || {}).sort())
const same = computed(() => spell(props.part) === spell(props.brick.part))
const ask = computed(() => {
  const n = props.live.length
  const some = props.live.slice(0, 3).map((v) => `«${v.title}»`).join(', ')
  return n ? `Зміниться в ${n} ${plural(n, 'виді', 'видах', 'видах')}: ${some}${n > 3 ? '…' : ''}` : 'Її не називає жоден вид'
})
const back = () => lib.act(async () => {
  open.value = false
  await saveBrick(props.brick.slug, { part: props.part })
})
</script>

<template>
  <Pop v-model="open" width="19rem">
    <template #trigger="{ toggle }">
      <button type="button" class="bback" :class="{ off: same }" :aria-disabled="same"
              :title="same ? 'Саме це цеглинка й тримає зараз' : 'Цей вміст стане вмістом цеглинки — у кожному виді, що її називає'"
              @click="!same && toggle()">Повернути цей вміст</button>
    </template>
    <p class="mb-2">{{ ask }}</p>
    <div class="d-flex gap-2">
      <button type="button" class="btn btn-sm btn-success" @click="back">Повернути</button>
      <button type="button" class="btn btn-sm btn-outline-secondary" @click="open = false">Скасувати</button>
    </div>
  </Pop>
</template>

<style scoped>
.bback { padding: 0; border: 0; background: none; color: var(--bs-secondary-color); white-space: nowrap; text-decoration: underline dotted; text-underline-offset: .2em; }
.bback:hover { color: var(--bs-body-color); }
.bback.off { opacity: .45; text-decoration: none; cursor: default; }
</style>
