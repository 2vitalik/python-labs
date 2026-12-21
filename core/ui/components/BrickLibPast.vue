<script setup>
import { computed, inject } from 'vue'

import { partText } from '../brickWords.js'
import BrickLibBack from './BrickLibBack.vue'
import DateChip from './DateChip.vue'

// what a brick held before (T474), the latest first: since when, whose it was, what it was in words — any of it can be
// the brick's content again
const props = defineProps({ brick: { type: Object, required: true }, live: { type: Array, required: true } })
const lib = inject('viewsLib')
const list = computed(() => [...props.brick.past].reverse().map((p) => ({ ...p, text: partText(props.brick.kind, p.part, lib.cols, 0) })))
</script>

<template>
  <ol class="bpast">
    <li v-for="(p, i) in list" :key="`${p.at}-${i}`" class="bpast-row">
      <DateChip :at="p.at" plain />
      <span class="bpast-by">{{ p.by || 'сайт' }}</span>
      <span class="bpast-what" :title="p.text">{{ p.text }}</span>
      <BrickLibBack :brick :part="p.part" :live />
    </li>
  </ol>
</template>

<style scoped>
.bpast { margin: 0; padding: 0 0 0 .6rem; border-left: 2px solid var(--bs-border-color-translucent); list-style: none; font-size: .78rem; }
.bpast-row { display: flex; align-items: baseline; gap: .5rem; padding: .1rem .25rem; border-radius: .3rem; }
.bpast-row:hover { background: var(--bs-tertiary-bg); }
.bpast-by { flex: none; color: var(--bs-secondary-color); }
.bpast-what { flex: 1; min-width: 0; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
</style>
