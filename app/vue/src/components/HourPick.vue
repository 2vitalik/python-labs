<script setup>
import { hh } from '../queue.js'

// one question about time (T448): a row of hours, a click answers. undefined — not answered yet, null — the word `any`,
// a number — the hour. The same hour stands in the same column in every question of a form, so the word keeps both of
// its places in every row, filled or empty. Hours past `min`/`max` stay in place, pale. `from`–`to` tint the hours
// between: the row reads as a stretch of the evening
const model = defineModel()
const props = defineProps({ label: String, hint: String, hours: Array, any: String, anyFirst: Boolean,
  min: Number, max: Number, from: Number, to: Number })
const off = (h) => (props.min != null && h < props.min) || (props.max != null && h > props.max)
const inside = (h) => (props.from != null || props.to != null) && h >= (props.from ?? -Infinity) && h <= (props.to ?? Infinity)
</script>

<template>
  <div class="hpick">
    <div class="cap"><b>{{ label }}</b> <span v-if="hint" class="hint">{{ hint }}</span></div>
    <div class="answer" role="radiogroup" :aria-label="label" :style="{ '--n': hours.length }">
      <span class="slot">
        <button v-if="any && anyFirst" type="button" role="radio" class="cell word" :class="{ on: model === null }"
                :aria-checked="model === null" @click="model = null">{{ any }}</button>
      </span>
      <span class="hours">
        <button v-for="h in hours" :key="h" type="button" role="radio" class="cell" :class="{ on: model === h, in: inside(h) }"
                :disabled="off(h)" :aria-checked="model === h" :title="hh(h)" :aria-label="hh(h)" @click="model = h">{{ hh(h).slice(0, 2) }}</button>
      </span>
      <span class="slot">
        <button v-if="any && !anyFirst" type="button" role="radio" class="cell word" :class="{ on: model === null }"
                :aria-checked="model === null" @click="model = null">{{ any }}</button>
      </span>
    </div>
  </div>
</template>

<style scoped>
.hpick { display: grid; grid-template-columns: minmax(0, 1fr); gap: .2rem; padding: .3rem 0; }
.cap { line-height: 1.25; }
.cap b { font-size: .95rem; font-weight: 600; }
.hint { font-size: .76rem; color: var(--bs-secondary-color); }
.answer { display: flex; flex-direction: column; gap: .25rem; }
.slot:empty { display: none; }
/* a phone: as many hours to a line as fit, the same columns in every question */
.hours { display: grid; grid-template-columns: repeat(auto-fill, minmax(2.2rem, 1fr)); gap: .2rem; }
.cell { min-height: 2rem; padding: 0; border: 1px solid var(--bs-border-color); border-radius: .3rem; background: var(--bs-body-bg);
        color: var(--bs-body-color); font-size: .8rem; font-variant-numeric: tabular-nums; line-height: 1.1; }
.cell:hover:not(:disabled):not(.on) { border-color: var(--bs-secondary-color); }
.cell.in { border-color: color-mix(in srgb, var(--bs-success) 35%, var(--bs-border-color)); background: var(--week-ok); }
.cell.on { border-color: var(--bs-primary); background: var(--bs-primary); color: var(--bs-white); font-weight: 600; }
.cell:disabled { opacity: .35; cursor: not-allowed; }
.word { padding: 0 .75rem; font-size: .75rem; }
@media (min-width: 768px) {
  .hpick { grid-template-columns: 10.5rem minmax(0, 1fr); column-gap: .6rem; align-items: start; }
  .cap { padding-top: .15rem; }
  .hint { display: block; margin-top: .1rem; }
  .answer { flex-direction: row; align-items: flex-start; gap: .35rem; }
  .slot, .slot:empty { display: block; flex: none; width: 5.9rem; }  /* QueueSum keeps the same columns */
  .word { width: 100%; padding: 0 .2rem; }
  .hours { flex: 0 1 calc(var(--n) * 2.9rem); min-width: 0; grid-template-columns: repeat(auto-fit, minmax(1.85rem, 1fr)); gap: .15rem; }
}
</style>
