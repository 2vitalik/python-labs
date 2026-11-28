<script setup>
import { computed, ref } from 'vue'

import Icon from '@core/components/Icon.vue'
import Pop from '@core/components/Pop.vue'
import { specOf } from '../rules.js'
import WordGrid from './WordGrid.vue'

// a word of the sentence (trigger · condition · effect): a button with the chosen word, the words as tiles in a wide panel
// over the page (T419)
const props = defineProps({ dic: String, placeholder: { type: String, default: 'слово…' } })
const model = defineModel({ type: String, default: '' })
const open = ref(false)
const label = computed(() => specOf(props.dic, model.value)?.label)
function pick(it) {
  model.value = it.key
  open.value = false
}
</script>

<template>
  <Pop v-model="open" width="44rem">
    <template #trigger="{ toggle }">
      <button type="button" class="btn btn-sm btn-outline-secondary word" :class="{ empty: !label }" @click="toggle">
        {{ label || placeholder }}<Icon name="down" class="chev" />
      </button>
    </template>
    <WordGrid :dic :value="model" @pick="pick" />
  </Pop>
</template>

<style scoped>
.word { --bs-btn-color: var(--bs-body-color); --bs-btn-padding-y: .1rem; white-space: nowrap; }
.word.empty { --bs-btn-color: var(--bs-secondary-color); font-style: italic; }
.chev { opacity: .55; }
</style>
