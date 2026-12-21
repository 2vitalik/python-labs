<script setup>
import { useTable } from '../tableCtx.js'

// the row of steps over the grid (T460 §5) — a seam: one line kept for it whatever it holds, so that nothing under it moves
const t = useTable()
</script>

<template>
  <div class="vtrail small text-secondary">{{ t.trail.steps.length ? `Кроків: ${t.trail.steps.length}` : '' }}</div>
</template>

<style scoped>
.vtrail { min-height: 2rem; display: flex; align-items: center; }
</style>
