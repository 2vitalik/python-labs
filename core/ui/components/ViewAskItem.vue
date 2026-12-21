<script setup>
import { computed } from 'vue'

import { say } from '../viewAsk.js'

// one item of a view by a request (T475): the tick · «the words it came from» → what it does. The tick is the teacher's;
// unsure or not said — no tick at the start, and a line says why. One the server turned down, one not understood and a
// column already there have no tick at all; nor has the base that is the view open — there is nothing to choose
const p = defineProps({ item: { type: Object, required: true }, on: Boolean, have: Boolean, open: { type: String, default: '' },
                        col: { type: Function, required: true } })
const emit = defineEmits(['toggle'])
const i = computed(() => p.item)
const fixed = computed(() => i.value.kind === 'base' && i.value.ok && i.value.slug === p.open)
const can = computed(() => i.value.ok && i.value.kind !== 'unknown' && !p.have && !fixed.value)
const what = computed(() => say(i.value, p.col))
// a base other than the view open says either way what the tick does: the line is there ticked or not, nothing jumps
const off = computed(() => (i.value.kind === 'unknown' ? '' : !i.value.ok ? i.value.why : p.have ? (i.value.kind === 'lab' ? 'нічого не змінить: вид не каже про «цю лабу» або вже про неї' : 'вже є') : fixed.value ? 'те, що зараз на екрані'
  : i.value.kind === 'base' && i.value.slug !== p.open ? `${p.on ? 'зніми галочку' : 'знято'} — основою буде те, що на екрані` : ''))
const warn = computed(() => (can.value ? [i.value.said ? '' : 'цих слів у запиті не було', i.value.sure ? '' : p.on ? 'був не впевнений — ти підтвердив' : 'не впевнений — постав галочку, якщо так']
  .filter(Boolean).join(' · ') : ''))
</script>

<template>
  <label class="ask-item" :class="{ dim: !can && !fixed, still: fixed }">
    <input v-if="can" type="checkbox" class="form-check-input" :checked="on" @change="emit('toggle')">
    <span v-else class="box" />
    <span class="body">
      <span v-if="i.quote" class="quote">«{{ i.quote }}» →</span>
      {{ what }}
      <small v-if="off" class="note">{{ off }}</small>
      <small v-if="warn" class="note warn">{{ warn }}</small>
    </span>
  </label>
</template>

<style scoped>
.ask-item { display: flex; align-items: flex-start; gap: .5rem; padding: .3rem .4rem; border-radius: .35rem; cursor: pointer; }
.ask-item:hover { background: var(--bs-tertiary-bg); }
.ask-item.dim { color: var(--bs-tertiary-color); }
.ask-item.dim, .ask-item.still { cursor: default; }
.ask-item.dim:hover, .ask-item.still:hover { background: none; }
.form-check-input, .box { flex-shrink: 0; width: 1em; height: 1em; margin-top: .2em; }
.body { min-width: 0; overflow-wrap: anywhere; }
.quote { color: var(--bs-secondary-color); font-style: italic; }
.dim .quote { color: inherit; }
.note { display: block; color: var(--bs-secondary-color); }
.warn { color: var(--bs-warning-text-emphasis); }
</style>
