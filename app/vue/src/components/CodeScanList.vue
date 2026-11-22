<script setup>
import CodeScanRow from './CodeScanRow.vue'

// the panel's cards under their labs (T401, codeScan.js byLab): «Лаба 1» … «Лаба 5», «Інше»
defineProps({ groups: Array })
</script>

<template>
  <div v-for="g in groups" :key="g.lab" class="sgroup">
    <div class="sub">{{ g.label }}</div>
    <CodeScanRow v-for="r in g.rows" :key="r.task" :row="r" />
  </div>
</template>

<style scoped>
.sgroup + .sgroup { margin-top: .5rem; }
.sub { padding: 0 .4rem .1rem; border-bottom: 1px solid var(--bs-border-color); font-size: .74rem; font-weight: 600; color: var(--bs-secondary-color); }
</style>
