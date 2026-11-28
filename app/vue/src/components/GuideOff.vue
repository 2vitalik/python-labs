<script setup>
import { vocab } from '../catalog.js'
import { wordItems } from '../items.js'

// the teacher's list of words put off (T419): the form and the AI do not offer them, old rules still read them
const SLOTS = [['triggers', 'КОЛИ'], ['conditions', 'ЯКЩО'], ['effects', 'ТО']]
const off = () => SLOTS.flatMap(([dic, kw]) => wordItems(dic).filter((it) => it.off).map((it) => ({ ...it, kw })))
</script>

<template>
  <details v-if="vocab.features?.free" class="goff">
    <summary>Відкладені слова ({{ off().length }}) — бачить лише викладач</summary>
    <table class="table table-sm small mt-2 mb-0">
      <tbody><tr v-for="it in off()" :key="it.kw + it.key"><td class="text-secondary">{{ it.kw }}</td><td>{{ it.title }}</td><td>{{ it.off }}</td></tr></tbody>
    </table>
  </details>
</template>

<style scoped>
.goff summary { color: var(--bs-secondary-color); font-size: .85rem; }
</style>
