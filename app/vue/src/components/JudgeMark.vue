<script setup>
// the teacher's word on an auto-claim, tiny, inside a pill or a label: ✓ accepted, ↩ returned (the verdict as the tooltip);
// U+FE0E keeps the arrow a text sign — macOS draws the bare one as a blue emoji button
defineProps({ claim: Object })
</script>

<template>
  <span v-if="claim?.status === 'accepted'" class="jm text-success" :title="claim.verdict || 'зараховано'">✓</span>
  <span v-else-if="claim?.status === 'returned'" class="jm text-danger" :title="claim.verdict || 'повернуто — доробити'">↩&#xFE0E;</span>
</template>

<style scoped>
.jm { margin-left: .2rem; font-size: .8em; font-weight: 700; }
</style>
