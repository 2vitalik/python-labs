<script setup>
import { computed, ref } from 'vue'

import Icon from '@core/components/Icon.vue'
import Reveal from '@core/components/Reveal.vue'
import { FIRST, hoursFrom, LAST } from '../queue.js'
import HourPick from './HourPick.vue'
import QueueSum from './QueueSum.vue'

// «Коли можеш» of a sign-up (T448): four questions on one row of hours each, the strip and the words of the answer under
// them. The hours are the day's, widened to the answers; the ends may run two hours past the day's end. A new answer that
// clashes with an older one moves the older along instead of being refused; «добре б до» goes back to «байдуже»
const t = defineModel({ type: Object, required: true })
const props = defineProps({ day: Object })
const num = (v) => typeof v === 'number'
const more = ref(num(t.value.best))
const wide = ref(false)

const said = computed(() => [t.value.start, t.value.best, t.value.good, t.value.till].filter(num))
const axis = computed(() => {
  if (wide.value) return { lo: FIRST, top: LAST, last: LAST }
  const end = props.day?.end ?? 26
  const top = Math.max(end, ...said.value)
  const last = Math.min(Math.max(top, num(props.day?.end) ? end + 2 : end), LAST)
  return { lo: Math.min(props.day?.start ?? 15, ...said.value, last - 5), top, last }  // six hours at least
})
const hours = computed(() => hoursFrom(axis.value.lo, axis.value.last))
const both = computed(() => t.value.start !== undefined && t.value.till !== undefined)
const nice = computed(() => (num(t.value.good) ? { from: t.value.best ?? t.value.start, to: t.value.good } : {}))  // each end tints its own stretch
const whole = computed(() => (both.value && (num(t.value.start) || num(t.value.till)) ? { from: t.value.start, to: t.value.till } : {}))
const plain = computed(() => Object.fromEntries(['start', 'best', 'good', 'till'].map((k) => [k, t.value[k] ?? null])))

// start ≤ best < good ≤ till, start < till: the answer just given stays where it was put
function settle(v, key) {
  const x = v[key]
  if (!num(x)) return v
  const below = (k, y) => num(v[k]) && v[k] > y && (v[k] = y)
  const above = (k, y) => num(v[k]) && v[k] < y && (v[k] = y)
  if (key === 'start') above('best', x)
  if (key === 'best') below('start', x)
  if (key === 'start' || key === 'best') {
    above('till', x + 1)
    if (num(v.good) && v.good <= (num(v.best) ? v.best : x)) v.good = null
  }
  if (key === 'good') {
    below('best', x - 1)
    below('start', num(v.best) ? v.best : x - 1)
    above('till', x)
  }
  if (key === 'till') {
    below('start', x - 1)
    below('best', x - 1)
    if (num(v.good) && v.good > x) v.good = null
  }
  return v
}
const put = (key, x) => (t.value = settle({ ...t.value, [key]: x }, key))
const drop = () => { more.value = false; put('best', undefined) }
</script>

<template>
  <div class="times">
    <div class="dsub">Коли можеш<button type="button" class="more-field ms-auto" @click="wide = !wide">{{ wide ? 'менше годин' : 'інші години' }}</button></div>
    <HourPick label="Можу з" hint="раніше ніяк" any="будь-коли" any-first :hours :max="axis.top - 1"
              :model-value="t.start" @update:model-value="put('start', $event)" />
    <Reveal :show="!more"><button type="button" class="more-field add" @click="more = true">＋ краще почати пізніше</button></Reveal>
    <Reveal :show="more">
      <div class="best">
        <HourPick label="Краще почати о" hint="раніше можу, але так зручніше" :hours :max="axis.top - 1"
                  :model-value="t.best" @update:model-value="put('best', $event)" />
        <button type="button" class="iact drop" title="Прибрати це питання" @click="drop"><Icon name="x" /></button>
      </div>
    </Reveal>
    <HourPick :label="'Добре б закінчити\u00a0до'" hint="як було б зручно" any="байдуже" :hours :min="axis.lo + 1" v-bind="nice"
              :model-value="t.good" @update:model-value="put('good', $event)" />
    <HourPick label="Найпізніше до" hint="разом із самим захистом, далі вже ніяк" any="скільки треба" :hours :min="axis.lo + 1" v-bind="whole"
              :model-value="t.till" @update:model-value="put('till', $event)" />
    <Reveal :show="both">
      <QueueSum :t="plain" :axis="{ lo: axis.lo, hi: axis.last }" />
    </Reveal>
  </div>
</template>

<style scoped>
.dsub { display: flex; align-items: baseline; }
.dsub .more-field { letter-spacing: 0; text-transform: none; }
.add { margin: 0 0 .2rem; }
.best { position: relative; }
.drop { position: absolute; top: .3rem; right: 0; }
.best :deep(.cap) { padding-right: 1.6rem; }
@media (min-width: 768px) {
  .add { margin-left: 11.1rem; }
  .best :deep(.cap) { padding-right: 0; }
}
</style>
