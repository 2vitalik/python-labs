<script setup>
import { computed, onBeforeUnmount, ref } from 'vue'

import Icon from '@core/components/Icon.vue'
import { wait } from '../ai.js'
import { clock, etaOf, fillOf, span } from '../aiEta.js'

// a request on the way (T400): how long it has run, ticking, against what is usual for a text this size, and a thin bar
// that fills towards the usual upper bound — slower near it, never full before the answer. Past the bound it says it still
// waits; with nothing to tell the usual time by — the clock alone. The start is ai.js `wait.since` (after a reload — the
// server's count); till that is known, when this line appeared
const start = Date.now()
const now = ref(start)
const timer = setInterval(() => (now.value = Date.now()), 1000)
onBeforeUnmount(() => clearInterval(timer))
const s = computed(() => Math.max(0, (now.value - (wait.since || start)) / 1000))
const eta = computed(() => etaOf(wait.step, wait.size))
const words = computed(() => (!eta.value ? 'це може тривати до пари хвилин'
  : s.value > eta.value.hi ? 'довше, ніж зазвичай, — ще чекаю (буває до 3 хвилин)' : `зазвичай ${span(eta.value)}`))
</script>

<template>
  <div class="ai-wait small text-secondary">
    <div class="line"><Icon name="clock" /><span class="t">{{ clock(s) }}</span><span>· {{ words }}</span></div>
    <div v-if="eta" class="bar" aria-hidden="true"><div :style="{ width: `${fillOf(s, eta.hi) * 100}%` }"></div></div>
  </div>
</template>

<style scoped>
.ai-wait { display: flex; flex-direction: column; gap: .25rem; }
.line { display: flex; flex-wrap: wrap; align-items: center; gap: .1rem .35rem; }
/* the digits keep their width: the line does not shiver every second */
.t { font-variant-numeric: tabular-nums; color: var(--bs-body-color); }
.bar { height: 3px; max-width: 22rem; border-radius: 2px; background: var(--bs-secondary-bg); overflow: hidden; }
.bar > div { height: 100%; border-radius: inherit; background: color-mix(in srgb, var(--act-add) 70%, transparent); transition: width 1s linear; }
@media (prefers-reduced-motion: reduce) { .bar > div { transition: none; } }
</style>
