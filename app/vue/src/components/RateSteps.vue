<script setup>
import { computed } from 'vue'

import { chip } from '../defenseSeen.js'
import '../defense.css'

// one strip for a scale, a fact and an answer to a question (T327 §4 → T449): a step is a chip with its word, between two —
// a narrow «~»; a click sets it, a second click takes it back, what the chosen means stands beside. `tone` — answers: «так»
// green … «ні» red. A step the defense had not when it was filled is dashed; «лишаю» — looked with the new ones, the answer
// is the same. A «~» keeps to the chip before it: a line never starts with one
const props = defineProps({ steps: Array, value: [Number, String], field: String, since: { type: Number, default: 1 }, d: Object, tone: Boolean })
const emit = defineEmits(['set', 'keep'])
const at = computed(() => props.steps.findIndex((s) => s.value === props.value))
const words = (s) => s.hint || (s.between ? s.text : '')
// a half is green while new even in a field new as a whole: there the label's dot does not say where to click
const attrs = computed(() => props.steps.map((s, n) => chip(props.d, props.field, Math.max(s.since, props.since), n === at.value, words(s), s.between ? 1 : props.since)))
const groups = computed(() => props.steps.reduce((out, s, n) => (s.between && out.length ? out.at(-1).push({ s, n }) : out.push([{ s, n }]), out), []))
const near = (n) => props.steps[at.value]?.between && Math.abs(n - at.value) === 1
const keep = computed(() => at.value >= 0 && attrs.value.some((a) => a.class === 'dlate'))
const set = (v) => emit('set', v === props.value ? null : v)
</script>

<template>
  <span class="steps" :class="{ tone }">
    <span v-for="g in groups" :key="g[0].n" class="dgrp">
      <button v-for="{ s, n } in g" :key="n" type="button" :class="[s.between ? 'dmid' : 'dchip', { on: n === at, near: near(n) }, tone && n === at && s.value]"
              v-bind="attrs[n]" :aria-label="s.between ? words(s) : undefined" @click="set(s.value)">{{ s.between ? '~' : s.text }}</button>
    </span>
    <span v-if="at >= 0 && words(steps[at])" class="dhint say" :title="words(steps[at])">{{ words(steps[at]) }}</span>
    <button v-if="keep" type="button" class="dkeep" title="Передивився з новими варіантами — відповідь та сама" @click="emit('keep')">лишаю</button>
  </span>
</template>

<style scoped>
.steps { display: flex; flex-wrap: wrap; align-items: center; gap: .2rem .15rem; }
.dgrp { display: inline-flex; align-items: center; gap: .15rem; }
.say { flex: 1 1 5rem; min-width: 0; margin-left: .25rem; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }  /* one line: a click moves no row below */
/* answers stand at the row's right end: what is said and «лишаю» go before the steps, so the steps never move */
.tone .say { flex: none; order: -1; margin: 0 .25rem 0 0; }
.tone .dkeep { order: -2; }
.tone .dchip.near { border-color: var(--bs-secondary-color); color: var(--bs-body-color); }
</style>
