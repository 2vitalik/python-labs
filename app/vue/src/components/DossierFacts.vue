<script setup>
import { vHint } from '@core/hint.js'
import { says, useSaid, why } from '../dossier.js'
import DossierCell from './DossierCell.vue'

// facts of a student (T540), each its name over its value, as many in a line as fit; a free text and a long list take the whole
// width under them: among them they would leave holes.
// Nothing to say — no block at all
const props = defineProps({ cols: { type: Array, required: true }, row: { type: Object, required: true }, title: { type: String, default: '' } })
const list = useSaid(() => props.cols, (c) => says(c, props.row), () => props.row)
const text = (c) => c.type === 'text' && c.own && !c.parts
const long = (c) => why(c, props.row).join().length > 120
</script>

<template>
  <section v-if="list.length" class="mb-4">
    <h2 v-if="title" class="h5 mb-2">{{ title }}</h2>
    <div class="facts">
      <div v-for="c in list" :key="c.key" :class="{ text: text(c), long: long(c) }">
        <div v-hint="c.about" class="nm">{{ c.icon }} {{ c.name }}</div>
        <DossierCell :col="c" :row />
      </div>
    </div>
    <slot />
  </section>
</template>

<style scoped>
.facts { display: grid; grid-template-columns: repeat(auto-fill, minmax(10.5rem, 1fr)); gap: .55rem .9rem; align-items: start; }
.facts > div { min-width: 0; }
.text, .long { grid-column: 1 / -1; order: 1; }
.text :deep(.body) { font-size: .88rem; line-height: 1.4; }
.nm { margin-bottom: .1rem; font-size: .74rem; line-height: 1.25; color: var(--bs-secondary-color); }
</style>
