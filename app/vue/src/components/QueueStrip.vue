<script setup>
import { computed } from 'vue'

import { vHint } from '@core/hint.js'
import Icon from '@core/components/Icon.vue'
import { timeWords } from '../queue.js'

// a turn's time on its day's scale (T448): yellow — the student can, green — what suits them; an open end fades into
// the axis' edge; the teacher's «≈» — a line across. `axis` — the day's {lo, hi}, the same for every strip of the day
const props = defineProps({ t: { type: Object, required: true }, axis: { type: Object, required: true } })
const pct = (h) => Math.min(100, Math.max(0, ((h - props.axis.lo) / (props.axis.hi - props.axis.lo)) * 100))
const bar = computed(() => {
  const { start, best, good, till } = props.t
  const from = pct(start ?? props.axis.lo), to = pct(till ?? props.axis.hi), w = Math.max(to - from, .001)
  const a = ((pct(best ?? start ?? props.axis.lo) - from) / w) * 100, b = ((pct(good ?? till ?? props.axis.hi) - from) / w) * 100
  const left = start === null ? 'transparent, #000 1.6rem' : '#000', right = till === null ? '#000 calc(100% - 1.6rem), transparent' : '#000'
  const mask = start === null || till === null ? `linear-gradient(to right, ${left}, ${right})` : 'none'
  return { left: `${from}%`, width: `${to - from}%`, maskImage: mask, WebkitMaskImage: mask,
           background: `linear-gradient(to right, var(--strip-meh) ${a}%, var(--strip-ok) ${a}% ${b}%, var(--strip-meh) ${b}%)`,
           borderRadius: `${start === null ? 0 : 99}px ${till === null ? 0 : 99}px ${till === null ? 0 : 99}px ${start === null ? 0 : 99}px` }
})
const at = computed(() => (props.t.at == null ? null : `${pct(props.t.at)}%`))
</script>

<template>
  <div v-hint="timeWords(t).join(' · ')" class="qstrip" :style="{ '--n': axis.hi - axis.lo }">
    <i class="qbar" :style="bar" />
    <Icon v-if="t.till === null" name="arrow" class="qmore" />
    <i v-if="at" class="qat" :style="{ left: at }" />
  </div>
</template>

<style scoped>
.qstrip { position: relative; height: .8rem; border-radius: 99px; background: color-mix(in srgb, var(--bs-body-color) 6%, var(--bs-body-bg)); }
/* hour lines over everything, faint enough to read the colours through */
.qstrip::after { content: ''; position: absolute; inset: 0; border-radius: inherit; pointer-events: none;
                 background: linear-gradient(to right, color-mix(in srgb, var(--bs-body-color) 16%, transparent) 1px, transparent 1px) 0 0 / calc(100% / var(--n)) 100%; }
.qbar { position: absolute; top: 0; bottom: 0; }
.qmore { position: absolute; right: .1rem; top: 50%; translate: 0 -50%; font-size: .7rem; color: var(--bs-secondary-color); }
.qat { position: absolute; z-index: 1; top: -.25rem; bottom: -.25rem; width: 2px; margin-left: -1px; border-radius: 1px; background: var(--bs-primary); }
</style>
