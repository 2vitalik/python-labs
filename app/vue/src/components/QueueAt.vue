<script setup>
import { computed, ref, watch } from 'vue'

import Icon from '@core/components/Icon.vue'
import Pop from '@core/components/Pop.vue'
import { vHint } from '@core/hint.js'
import { FIRST, hh, hoursFrom, LAST } from '../queue.js'

// a turn's «≈ 21:00» (T448): the students read it, the teacher sets it — half-hours around the day's scale in one grid,
// each in the strip's colour of that moment, so a time the student can't take is seen before the click
const props = defineProps({ t: { type: Object, required: true }, axis: { type: Object, required: true }, teacher: Boolean })
const emit = defineEmits(['at', 'hold'])
const open = ref(false)
watch(open, (v) => emit('hold', v))
const out = (h) => (props.t.start !== null && h < props.t.start) || (props.t.till !== null && h > props.t.till)
const ok = (h) => h >= (props.t.best ?? props.t.start ?? -1) && h <= (props.t.good ?? props.t.till ?? 99)
const tone = (h) => (out(h) ? 'out' : ok(h) ? 'ok' : 'meh')
const hours = computed(() => hoursFrom(Math.max(FIRST, props.axis.lo - 1), Math.min(LAST, props.axis.hi + 1), 0.5))
const warn = computed(() => {
  const { at, start, till } = props.t
  if (at == null || !out(at)) return ''
  return at < start ? `студент може з ${hh(start)}` : `студент може до ${hh(till)}`
})
function pick(h, close) {
  emit('at', h)
  close()
}
</script>

<template>
  <Pop v-if="teacher" v-model="open" width="18.5rem" class="qat-pop">
    <template #trigger="{ toggle }">
      <button v-hint="warn || 'орієнтовний час: клік — змінити'" type="button" class="qchip" :class="{ none: t.at == null, out: warn }" @click="toggle">
        ≈ {{ t.at == null ? 'час' : hh(t.at) }}</button>
    </template>
    <template #default="{ close }">
      <div class="small text-secondary mb-1">Орієнтовний час — бачить і студент</div>
      <div class="qgrid">
        <button v-for="h in hours" :key="h" type="button" class="qh" :class="[tone(h), { on: h === t.at }]" @click="pick(h, close)">{{ hh(h) }}</button>
      </div>
      <button v-if="t.at != null" type="button" class="more-field mt-2" @click="pick(null, close)"><Icon name="eraser" /> прибрати час</button>
    </template>
  </Pop>
  <span v-else-if="t.at != null" v-hint="'орієнтовний час — від викладача'" class="qchip">≈ {{ hh(t.at) }}</span>
</template>

<style scoped>
.qat-pop { justify-self: end; }
.qchip { justify-self: end; padding: .05rem .45rem; border: 1px solid var(--bs-primary-border-subtle); border-radius: .9rem; background: var(--bs-primary-bg-subtle);
         color: var(--bs-primary-text-emphasis); font-size: .82rem; font-weight: 600; line-height: 1.4rem; white-space: nowrap; font-variant-numeric: tabular-nums; }
button.qchip:hover { border-color: var(--bs-primary); }
.qchip.none { border-style: dashed; border-color: var(--bs-border-color); background: none; color: var(--bs-secondary-color); font-weight: 400; }
.qchip.out { border-color: color-mix(in srgb, var(--bs-orange) 60%, transparent); background: color-mix(in srgb, var(--bs-orange) 18%, var(--bs-body-bg));
             color: color-mix(in srgb, var(--bs-orange) 70%, var(--bs-body-color)); }
.qgrid { display: grid; grid-template-columns: repeat(auto-fill, minmax(3.2rem, 1fr)); gap: .2rem; }
.qh { padding: .1rem 0; border: 1px solid transparent; border-radius: .3rem; color: var(--bs-body-color); font-size: .8rem; font-variant-numeric: tabular-nums; }
.qh.ok { background: color-mix(in srgb, var(--strip-ok) 45%, var(--bs-body-bg)); }
.qh.meh { background: color-mix(in srgb, var(--strip-meh) 45%, var(--bs-body-bg)); }
.qh.out { background: none; color: var(--bs-secondary-color); }
.qh:hover { border-color: var(--bs-secondary-color); }
.qh.on { border-color: var(--bs-primary); box-shadow: inset 0 0 0 1px var(--bs-primary); font-weight: 600; }
</style>
