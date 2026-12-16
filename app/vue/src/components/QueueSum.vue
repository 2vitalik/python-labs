<script setup>
import { timeWords } from '../queue.js'
import QueueRuler from './QueueRuler.vue'
import QueueStrip from './QueueStrip.vue'

// the answer to «Коли можеш» as the queue shows it (T448). On a wide screen each hour of the ruler stands under its own
// column of the questions above: the slots and gaps of HourPick repeated, the line inset by half a cell
defineProps({ t: Object, axis: Object })
</script>

<template>
  <div class="sum" :style="{ '--n': axis.hi - axis.lo + 1 }">
    <div class="cap"><b>Разом</b> <span class="hint">так тебе видно в черзі</span></div>
    <div class="lane">
      <div class="track">
        <div class="line"><QueueRuler :axis /><QueueStrip :t="{ ...t, at: null }" :axis /></div>
        <div class="words">{{ timeWords(t).join(' · ') }}</div>
      </div>
    </div>
  </div>
</template>

<style scoped>
.sum { display: grid; grid-template-columns: minmax(0, 1fr); gap: .2rem; padding: .45rem 0 .2rem; }
.cap b { font-size: .95rem; font-weight: 600; }
.hint { font-size: .76rem; color: var(--bs-secondary-color); }
.words { margin-top: .35rem; font-size: .88rem; }
@media (min-width: 768px) {
  .sum { grid-template-columns: 10.5rem minmax(0, 1fr); column-gap: .6rem; }
  .hint { display: block; margin-top: .1rem; }
  .lane { display: flex; gap: .35rem; }
  .lane::before, .lane::after { content: ''; flex: none; width: 5.9rem; }
  .track { flex: 0 1 calc(var(--n) * 2.9rem); min-width: 0; }
  .line { margin-inline: calc(50% / var(--n)); }
}
</style>
