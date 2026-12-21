<script setup>
import { useTable } from '../tableCtx.js'
import { liveViews } from '../viewStore.js'

// the views as a tree at the table's left (T460 §6) — a seam: a plain list until the tree is in
const t = useTable()
</script>

<template>
  <aside class="vside small">
    <a v-for="v in liveViews()" :key="v.slug" href="#" class="d-block text-truncate" :class="{ 'fw-semibold': v.slug === t.slug }" @click.prevent="t.open(v.slug)">
      {{ v.emoji }} {{ v.title }}</a>
  </aside>
</template>
