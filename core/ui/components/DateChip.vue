<script setup>
import { computed } from 'vue'

import { fmtWhen } from '../labs.js'

// a date that reads as a date (T315 §6): «27.11» — the day plain, the month smaller and grey, in a thin frame; the year only
// when it is not this one; the whole of it under the mouse. `plain` — no frame (a line under a cell), `pre` — a mark before («→»),
// `age` — how old it reads, 0 fine … 4 bad (dateAge.js)
const props = defineProps({ at: { type: String, required: true }, plain: Boolean, pre: { type: String, default: '' }, age: { type: Number, default: null } })
const p2 = (n) => String(n).padStart(2, '0')
const d = computed(() => new Date(props.at))
const year = computed(() => (d.value.getFullYear() === new Date().getFullYear() ? '' : `.${p2(d.value.getFullYear() % 100)}`))
const full = computed(() => fmtWhen(props.at, props.at.length <= 10))  // a bare day has no hour to show
</script>

<template>
  <span class="datechip" :class="[{ plain }, age !== null && `age-${age}`]" :title="full">{{ pre }}<span>{{ p2(d.getDate()) }}</span><i>.{{ p2(d.getMonth() + 1) }}{{ year }}</i></span>
</template>

<style scoped>
.datechip { display: inline-block; padding: 0 .28rem; border: 1px solid var(--bs-border-color); border-radius: .35rem; line-height: 1.35;
            font-variant-numeric: tabular-nums; white-space: nowrap; }
.datechip i { font-style: normal; font-size: .72em; color: var(--bs-secondary-color); }
.datechip.plain { padding: 0; border: 0; line-height: inherit; }
.datechip.plain i { font-size: .88em; }  /* already small where it stands */
/* the age is a faint ground: the worse — the denser, so that what is fine hardly shows */
.datechip[class*='age-'] { background: color-mix(in srgb, var(--age) var(--dense), transparent); border-color: color-mix(in srgb, var(--age) 45%, var(--bs-border-color)); }
.age-0 { --age: var(--bs-success); --dense: 12%; }
.age-1 { --age: color-mix(in srgb, var(--bs-success), var(--bs-warning)); --dense: 15%; }
.age-2 { --age: var(--bs-warning); --dense: 20%; }
.age-3 { --age: var(--bs-orange); --dense: 24%; }
.age-4 { --age: var(--bs-danger); --dense: 28%; }
</style>
