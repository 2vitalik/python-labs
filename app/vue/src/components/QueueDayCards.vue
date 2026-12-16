<script setup>
import Icon from '@core/components/Icon.vue'
import { dateOf, hoursOf, near, weekday } from '../queue.js'

// the day of a sign-up, a card each (T448): the weekday large, the date, the teacher's hours and words, how many wait.
// «У крайньому разі» is grey until picked — then red: the student takes a risk. A closed day is seen but not taken,
// unless the student is in it already
const model = defineModel()
const props = defineProps({ days: Array, turns: Array, today: String, own: String })
const count = (d) => props.turns.filter((t) => t.day === d.id).length
const shut = (d) => d.state === 'shut' && d.id !== props.own
</script>

<template>
  <div class="days" role="radiogroup" aria-label="день захисту">
    <button v-for="d in days" :key="d.id" type="button" role="radio" class="day" :class="[d.state, { on: model === d.id }]"
            :aria-checked="model === d.id" :disabled="shut(d)" @click="model = d.id">
      <span class="wd">{{ weekday(d.date) }}</span>
      <span class="date">{{ dateOf(d.date) }}<small v-if="near(d.date, today)"> · {{ near(d.date, today) }}</small></span>
      <span v-if="hoursOf(d)" class="hours">орієнтовно {{ hoursOf(d) }}</span>
      <span v-if="d.text" class="text">{{ d.text }}</span>
      <span class="foot">
        <span>{{ count(d) ? `у черзі: ${count(d)}` : 'ще нікого' }}</span>
        <span v-if="d.state === 'hard'" class="tag"><Icon name="warn" /> у крайньому разі</span>
        <span v-else-if="d.state === 'shut'" class="tag">набір закрито</span>
      </span>
    </button>
  </div>
</template>

<style scoped>
/* the cards share the row; a phone — one under another */
.days { display: grid; grid-template-columns: repeat(auto-fit, minmax(13rem, 1fr)); gap: .5rem; }
.day { display: flex; flex-direction: column; align-items: flex-start; gap: .1rem; padding: .45rem .7rem .4rem; border: 1px solid var(--bs-border-color);
       border-radius: .45rem; background: var(--bs-body-bg); color: var(--bs-body-color); line-height: 1.25; text-align: start; }
.day:hover:not(:disabled):not(.on) { border-color: var(--bs-secondary-color); }
.day.on { outline: 2px solid var(--bs-primary); outline-offset: -1px; background: var(--bs-primary-bg-subtle); }
.wd { font-size: 1.3rem; font-weight: 700; }
.date { font-size: .9rem; }
small { font-size: .78rem; color: var(--bs-secondary-color); }
.hours { font-size: .82rem; font-variant-numeric: tabular-nums; }
.text { margin-top: .2rem; padding-left: .45rem; border-left: 2px solid var(--bs-border-color); font-size: .8rem; white-space: pre-line; }
.foot { display: flex; flex-wrap: wrap; justify-content: space-between; gap: 0 .5rem; width: 100%; margin-top: auto; padding-top: .35rem;
        font-size: .76rem; color: var(--bs-secondary-color); }
.tag { display: inline-flex; align-items: center; gap: .2rem; font-weight: 600; }
/* «у крайньому разі»: grey at rest, red once it is the pick — its text plain and clear on the pink */
.day.hard:not(.on) { border-style: dashed; background: var(--bs-tertiary-bg); color: var(--bs-secondary-color); }
.day.hard.on { outline-color: var(--bs-danger); background: var(--bs-danger-bg-subtle); }
.day.hard.on .tag { color: var(--bs-danger-text-emphasis); }
.day.shut:not(.on) { opacity: .55; }
.day:disabled { cursor: not-allowed; }
</style>
