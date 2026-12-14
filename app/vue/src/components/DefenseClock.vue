<script setup>
import { computed, onBeforeUnmount, ref } from 'vue'

import Icon from '@core/components/Icon.vue'
import Pop from '@core/components/Pop.vue'
import { fromInput, toInput } from '@core/labs.js'
import { clock, dayOf, mins, span } from '../defense.js'
import '../defense.css'

// the time of a defense (T327 §3). Planned — a button starts it: now, a few minutes ago, or when the page was opened (a
// start not clicked in time). Running — how long, a button to end it, now or a few minutes ago; a click on the time opens
// both to change. Past the usual length the counter turns warm; later the page asks once in a while whether it still runs
const props = defineProps({ d: Object })
const emit = defineEmits(['set'])
const USUAL = 30, ASK = 45, AGAIN = 15, AGO = [5, 10]  // minutes
const now = ref(Date.now())
const timer = setInterval(() => (now.value = Date.now()), 15000)
onBeforeUnmount(() => clearInterval(timer))
const m = computed(() => (props.d.started_at ? mins(props.d.started_at, props.d.ended_at || now.value) : 0))
const open = ref(false)
const set = (key, e) => e.target.value && emit('set', { [key]: fromInput(e.target.value) })
const ago = (n) => new Date(Date.now() - n * 60000).toISOString()
const shift = (n) => emit('set', { started_at: new Date(new Date(props.d.started_at).getTime() + n * 60000).toISOString() })
const askFrom = ref(ASK)
const asking = computed(() => props.d.started_at && !props.d.ended_at && m.value >= askFrom.value)
</script>

<template>
  <div class="drow">
    <span class="dlbl">Час</span>
    <span class="d-flex flex-wrap align-items-center gap-2">
      <button v-if="!d.started_at" type="button" class="btn btn-sm btn-add" @click="emit('set', { started_at: ago(0) })"><Icon name="play" /> Почати зараз</button>
      <Pop v-model="open" width="17rem">
        <template #trigger="{ toggle }">
          <button type="button" class="time" title="Клік — змінити початок і кінець" @click="toggle">
            <Icon name="clock" />
            <template v-if="d.started_at"> {{ dayOf(d.started_at) }}, {{ clock(d.started_at) }}<template v-if="d.ended_at"> – {{ clock(d.ended_at) }}</template></template>
            <template v-else> свій час</template>
          </button>
        </template>
        <label class="form-label small mb-1">Початок</label>
        <input type="datetime-local" class="form-control form-control-sm mb-1" :value="toInput(d.started_at)" @change="set('started_at', $event)">
        <div v-if="d.started_at" class="d-flex flex-wrap gap-1 mb-2">
          <button v-for="n in AGO" :key="n" type="button" class="dchip" @click="shift(-n)">на {{ n }} хв раніше</button>
          <button type="button" class="dchip" @click="shift(5)">на 5 пізніше</button>
        </div>
        <label class="form-label small mb-1">Кінець</label>
        <input type="datetime-local" class="form-control form-control-sm" :value="toInput(d.ended_at)" :disabled="!d.started_at" @change="set('ended_at', $event)">
        <button v-if="d.ended_at" type="button" class="more-field mt-2" @click="emit('set', { ended_at: null })">захист ще триває — прибрати кінець</button>
        <button v-else-if="d.started_at" type="button" class="more-field mt-2" @click="emit('set', { started_at: null })">ще не починався — прибрати початок</button>
      </Pop>
      <template v-if="!d.started_at">
        <span class="dhint">почався</span>
        <button v-for="n in AGO" :key="n" type="button" class="dchip" @click="emit('set', { started_at: ago(n) })">{{ n }} хв тому</button>
        <button v-if="d.opened_at" type="button" class="dchip" title="Тоді ти відкрив цю сторінку" @click="emit('set', { started_at: d.opened_at })">о {{ clock(d.opened_at) }} — відкрив сторінку</button>
      </template>
      <template v-else>
        <span class="len" :class="{ long: !d.ended_at && m > USUAL }">{{ d.ended_at ? '' : 'триває ' }}{{ span(m) }}</span>
        <span v-if="!d.ended_at" class="d-flex flex-wrap align-items-center gap-1 ms-auto">
          <button type="button" class="btn btn-sm btn-outline-secondary" @click="emit('set', { ended_at: ago(0) })"><Icon name="stop" /> Завершити</button>
          <template v-for="n in AGO" :key="n"><button v-if="m >= n" type="button" class="dchip" :title="`Завершився ${n} хв тому`" @click="emit('set', { ended_at: ago(n) })">{{ n }} хв тому</button></template>
        </span>
      </template>
    </span>
  </div>
  <div v-if="asking" class="still">
    <span>Захист ще йде? Триває вже {{ span(m) }}</span>
    <button type="button" class="dchip" @click="askFrom = m + AGAIN">так, ще йде</button>
    <button type="button" class="dchip" @click="emit('set', { ended_at: ago(0) })">щойно завершився</button>
  </div>
</template>

<style scoped>
.time { padding: 0 .3rem; border: 0; border-radius: .3rem; background: none; color: inherit; }
.time:hover { background: var(--bs-tertiary-bg); }
.len { font-variant-numeric: tabular-nums; color: var(--bs-secondary-color); }
.len.long { color: var(--bs-warning-text-emphasis); font-weight: 600; }
.still { display: flex; flex-wrap: wrap; align-items: center; gap: .4rem; margin: .3rem 0; padding: .3rem .6rem; border: 1px solid var(--bs-warning-border-subtle);
         border-radius: .45rem; background: var(--bs-warning-bg-subtle); font-size: .84rem; }
</style>
