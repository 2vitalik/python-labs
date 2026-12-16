<script setup>
import { computed, onBeforeUnmount, onMounted, ref } from 'vue'

import { hoursFrom } from '../queue.js'

// the hours over a day's strips (T448): it stands in the strips' own column (QueueDay's grid), so a label is right over
// its hour in every row; where the hours crowd, every second one is left out
const props = defineProps({ axis: { type: Object, required: true } })
const el = ref()
const width = ref(0)
const ro = new ResizeObserver(([e]) => (width.value = e.contentRect.width))
onMounted(() => ro.observe(el.value))
onBeforeUnmount(() => ro.disconnect())
const step = computed(() => (width.value && width.value / (props.axis.hi - props.axis.lo) < 26 ? 2 : 1))
const marks = computed(() => hoursFrom(props.axis.lo, props.axis.hi, step.value)
  .map((h) => ({ h, left: `${((h - props.axis.lo) / (props.axis.hi - props.axis.lo)) * 100}%`, text: String(h % 24).padStart(2, '0') })))
</script>

<template>
  <div ref="el" class="qruler" aria-hidden="true">
    <span v-for="m in marks" :key="m.h" :style="{ left: m.left }">{{ m.text }}</span>
  </div>
</template>

<style scoped>
.qruler { position: relative; height: 1.05rem; }
.qruler span { position: absolute; bottom: 0; translate: -50% 0; padding-bottom: .2rem; font-size: .66rem; line-height: 1; font-variant-numeric: tabular-nums;
               color: var(--bs-secondary-color); }
.qruler span::after { content: ''; position: absolute; left: 50%; bottom: 0; width: 1px; height: .15rem; background: currentColor; opacity: .6; }
</style>
