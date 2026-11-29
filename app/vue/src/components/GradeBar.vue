<script setup>
import { computed } from 'vue'

import Icon from '@core/components/Icon.vue'
import { gradeOf, woodFor } from '../grade.js'

// the grade on a strip from 50 to 100 (T423, T425): checked — solid, claimed — pale, what the coins give over the defense's
// ceiling — hatched behind the red wall. A line through the strip at every ten, the grade and its ☘️ under it, and what
// each colour is — Vitalik could not tell them apart (2026-11-29). The chosen defense's next deadline (T427, his words
// 2026-11-30): a dashed line where its ☘️ stand and over it how many the game has of them — red with a cross while short
const props = defineProps({ claimed: Number, accepted: Number, cap: Number, due: Object })
const at = (g) => `${Math.max(0, Math.min(100, ((g - 50) / 50) * 100))}%`
const span = (from, to) => ({ left: at(from), width: `calc(${at(to)} - ${at(from)})` })
const bars = computed(() => {
  const ok = Math.min(props.accepted ?? 50, props.cap), mine = Math.min(props.claimed ?? 50, props.cap)
  return { ok: span(50, ok), mine: span(ok, Math.max(ok, mine)), over: props.claimed > props.cap ? span(props.cap, props.claimed) : null }
})
const wall = computed(() => (props.cap < 100 ? Math.round(props.cap) : null))
const MARKS = [50, 60, 70, 80, 90, 100]
const marks = computed(() => MARKS.map((m) => ({ m, wood: Math.round(woodFor(m)), side: m === 50 ? 'first' : m === 100 ? 'last' : '' })))
const fmt = (n) => String(+(+n).toFixed(1)).replace('.', ',')
const due = computed(() => {
  const d = props.due, g = d ? gradeOf(d.need) : null
  if (g === null) return null
  const ok = d.have >= d.need, p = (g - 50) * 2
  return { g, ok, lab: d.lab, side: p < 25 ? 'first' : p > 75 ? 'last' : '',
           text: ok ? `дедлайн ${d.lab}: ${d.need} ☘️` : `дедлайн ${d.lab}: є лише ${fmt(d.have)} з ${d.need} ☘️` }
})
</script>

<template>
  <div class="gbar">
    <div class="lane" aria-hidden="true">
      <div v-if="due" class="due-row"><span :class="[due.side, due.ok ? 'enough' : 'short']" :style="{ left: at(due.g) }"><Icon :name="due.ok ? 'good' : 'bad'" class="sign" />{{ due.text }}</span></div>
      <div class="track">
        <span class="ok" :style="bars.ok" />
        <span class="mine" :style="bars.mine" />
        <span v-if="bars.over" class="over" :style="bars.over" />
        <span v-for="k in marks.slice(1, -1)" :key="k.m" class="tick" :style="{ left: at(k.m) }" />
        <span v-if="wall" class="wall" :style="{ left: at(wall) }" />
      </div>
      <span v-if="due" class="dueline" :style="{ left: at(due.g) }" />
    </div>
    <div class="marks" aria-hidden="true">
      <span v-for="k in marks" :key="k.m" :class="[k.side, { hit: k.m === wall }]" :style="{ left: at(k.m) }">{{ k.m }}<small>{{ k.wood }} ☘️</small></span>
    </div>
    <div class="legend">
      <span><i class="sw ok" />перевірено</span><span><i class="sw mine" />заявлено</span>
      <span v-if="bars.over"><i class="sw over" />понад стелю</span><span v-if="wall"><i class="sw wall" />стеля захисту</span>
      <span v-if="due"><i class="sw dash" />дедлайн {{ due.lab }}</span>
    </div>
  </div>
</template>

<style scoped>
.gbar { margin: .75rem 0 .15rem; }
.lane { position: relative; }
.track { position: relative; height: .75rem; border-radius: .35rem; background: var(--bs-tertiary-bg); box-shadow: inset 0 0 0 1px var(--bs-border-color); overflow: hidden; }
.track > span { position: absolute; top: 0; bottom: 0; }
.ok { background: var(--bs-success); }
.mine { background: color-mix(in srgb, var(--bs-success) 35%, transparent); }
.over { background: repeating-linear-gradient(135deg, color-mix(in srgb, var(--bs-secondary-color) 45%, transparent) 0 3px, transparent 3px 7px); }
.tick { width: 1px; background: color-mix(in srgb, var(--bs-body-color) 30%, transparent); }
.wall { width: 3px; margin-left: -1px; background: var(--bs-danger); }
/* the deadline: its words over the strip, a dashed line from them down through it */
.due-row { position: relative; height: 1.25rem; font-size: .72rem; font-weight: 600; line-height: 1.2; }
.due-row span { position: absolute; top: 0; display: flex; align-items: center; gap: .25rem; transform: translateX(-50%); white-space: nowrap; }
.sign { font-size: 1.15em; }
.due-row .first { transform: translateX(-.35rem); }
.due-row .last { transform: translateX(calc(-100% + .35rem)); }
.short { color: var(--act-miss); }
.short .sign { color: var(--bs-danger); }
.enough { color: var(--act-met); }
.enough .sign { color: var(--bs-success); }
.dueline, .sw.dash { background: repeating-linear-gradient(to bottom, var(--bs-body-color) 0 3px, transparent 3px 5px); }
.dueline { position: absolute; bottom: -.2rem; width: 2px; height: 1.2rem; margin-left: -1px; }
.marks { position: relative; height: 2.1rem; font-size: .66rem; color: var(--bs-secondary-color); font-variant-numeric: tabular-nums; line-height: 1.1; }
.marks span { position: absolute; top: .3rem; transform: translateX(-50%); text-align: center; white-space: nowrap; }
.marks .first { transform: none; text-align: start; }
.marks .last { transform: translateX(-100%); text-align: end; }
.marks small { display: block; margin-top: .15rem; font-size: .6rem; opacity: .85; }
.marks .hit { color: var(--bs-danger-text-emphasis); font-weight: 600; }
.legend { display: flex; flex-wrap: wrap; gap: .1rem .7rem; font-size: .66rem; color: var(--bs-secondary-color); }
.legend span { display: inline-flex; align-items: center; gap: .25rem; }
.sw { display: inline-block; width: .8rem; height: .55rem; border-radius: .15rem; box-shadow: inset 0 0 0 1px var(--bs-border-color); }
.sw.wall, .sw.dash { width: 3px; border-radius: 0; box-shadow: none; }
.sw.dash { width: 2px; height: .7rem; }
</style>
