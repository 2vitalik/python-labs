<script setup>
import { computed } from 'vue'

import { few } from '../tableFew.js'

// what a column adds up to in a group (table.js facets), only read: «✅18» — the sign and a small number — one by another
// while the column is wide enough, else one under another (`.flow`, TableGrid.vue); of many — the biggest and «+N», the
// hover of the cell says them all
const props = defineProps({ list: { type: Array, required: true } })
const laid = computed(() => few(props.list))
</script>

<template>
  <div v-if="list.length" class="flow">
    <span v-for="f in laid" :key="f.id" :class="{ word: f.word }"><span v-if="f.text" class="e">{{ f.text }}</span><span class="n">{{ f.n }}</span></span>
    <span v-if="list.length > laid.length">+{{ list.length - laid.length }}</span>
  </div>
</template>

<style scoped>
.flow { justify-content: center; column-gap: .3rem; font-size: .72rem; font-weight: 400; line-height: 1.25; color: var(--bs-secondary-color); }
</style>
