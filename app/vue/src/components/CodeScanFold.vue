<script setup>
import { ref } from 'vue'

import Icon from '@core/components/Icon.vue'
import Reveal from '@core/components/Reveal.vue'

// a part of the panel behind its count (T401): «ще нема в коді (23)» — a quiet dashed link, the rows slide out under it
defineProps({ label: String, count: Number })
const open = ref(false)
</script>

<template>
  <div v-if="count" class="sfold">
    <button type="button" class="more-field" :aria-expanded="open" @click="open = !open"><Icon :name="open ? 'down' : 'right'" /> {{ label }} ({{ count }})</button>
    <Reveal :show="open"><div class="pt-1"><slot /></div></Reveal>
  </div>
</template>

<style scoped>
.sfold { margin-top: .35rem; }
.more-field { display: inline-flex; align-items: center; gap: .25rem; }
</style>
