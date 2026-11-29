<script setup>
import { computed } from 'vue'

import { woodFor } from '../grade.js'

// the grade on a strip from 50 to 100 (T423, T425): checked — solid, claimed — pale, what the coins give over the defense's
// ceiling — hatched behind the red wall. A line through the strip at every ten, the grade and its ☘️ under it, and what
// each colour is — Vitalik could not tell them apart (2026-11-29)
const props = defineProps({ claimed: Number, accepted: Number, cap: Number })
const at = (g) => `${Math.max(0, Math.min(100, ((g - 50) / 50) * 100))}%`
const span = (from, to) => ({ left: at(from), width: `calc(${at(to)} - ${at(from)})` })
const bars = computed(() => {
  const ok = Math.min(props.accepted ?? 50, props.cap), mine = Math.min(props.claimed ?? 50, props.cap)
  return { ok: span(50, ok), mine: span(ok, Math.max(ok, mine)), over: props.claimed > props.cap ? span(props.cap, props.claimed) : null }
})
const wall = computed(() => (props.cap < 100 ? Math.round(props.cap) : null))
const MARKS = [50, 60, 70, 80, 90, 100]
const marks = computed(() => MARKS.map((m) => ({ m, wood: Math.round(woodFor(m)), side: m === 50 ? 'first' : m === 100 ? 'last' : '' })))
</script>

<template>
  <div class="gbar">
    <div class="track" aria-hidden="true">
      <span class="ok" :style="bars.ok" />
      <span class="mine" :style="bars.mine" />
      <span v-if="bars.over" class="over" :style="bars.over" />
      <span v-for="k in marks.slice(1, -1)" :key="k.m" class="tick" :style="{ left: at(k.m) }" />
      <span v-if="wall" class="wall" :style="{ left: at(wall) }" />
    </div>
    <div class="marks" aria-hidden="true">
      <span v-for="k in marks" :key="k.m" :class="[k.side, { hit: k.m === wall }]" :style="{ left: at(k.m) }">{{ k.m }}<small>{{ k.wood }} ☘️</small></span>
    </div>
    <div class="legend">
      <span><i class="sw ok" />перевірено</span><span><i class="sw mine" />заявлено</span>
      <span v-if="bars.over"><i class="sw over" />понад стелю</span><span v-if="wall"><i class="sw wall" />стеля захисту</span>
    </div>
  </div>
</template>

<style scoped>
.gbar { margin: .4rem 0 .1rem; }
.track { position: relative; height: .75rem; border-radius: .35rem; background: var(--bs-tertiary-bg); box-shadow: inset 0 0 0 1px var(--bs-border-color); overflow: hidden; }
.track > span { position: absolute; top: 0; bottom: 0; }
.ok { background: var(--bs-success); }
.mine { background: color-mix(in srgb, var(--bs-success) 35%, transparent); }
.over { background: repeating-linear-gradient(135deg, color-mix(in srgb, var(--bs-secondary-color) 45%, transparent) 0 3px, transparent 3px 7px); }
.tick { width: 1px; background: color-mix(in srgb, var(--bs-body-color) 30%, transparent); }
.wall { width: 3px; margin-left: -1px; background: var(--bs-danger); }
.marks { position: relative; height: 1.75rem; font-size: .66rem; color: var(--bs-secondary-color); font-variant-numeric: tabular-nums; line-height: 1.1; }
.marks span { position: absolute; top: .15rem; transform: translateX(-50%); text-align: center; white-space: nowrap; }
.marks .first { transform: none; text-align: start; }
.marks .last { transform: translateX(-100%); text-align: end; }
.marks small { display: block; font-size: .6rem; opacity: .85; }
.marks .hit { color: var(--bs-danger-text-emphasis); font-weight: 600; }
.legend { display: flex; flex-wrap: wrap; gap: .1rem .7rem; font-size: .66rem; color: var(--bs-secondary-color); }
.legend span { display: inline-flex; align-items: center; gap: .25rem; }
.sw { display: inline-block; width: .8rem; height: .55rem; border-radius: .15rem; box-shadow: inset 0 0 0 1px var(--bs-border-color); }
.sw.wall { width: 3px; border-radius: 0; box-shadow: none; }
</style>
