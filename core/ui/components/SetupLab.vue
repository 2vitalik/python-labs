<script>
// said where the view's «this lab» was taken for the person: on the chip of the setup line and over the labs here
export const AUTO = 'Вид каже „ця лаба“. Її ніхто не обирав, тож узято найближчу за дедлайном. Клік — обрати саме одну'
</script>

<script setup>
import { computed } from 'vue'

import { useTable } from '../tableCtx.js'
import { nearestLab } from '../tableCols.js'
import DateChip from './DateChip.vue'

// which lab «this lab» of the view is (T460 §7): a line of how it was taken, then the labs in rows with their deadline (the
// one for everyone, else the first), the one picked lit; a click turns the view to that lab. The first row gives the choice
// back: the nearest one, whichever it is on the day the view is opened
const emit = defineEmits(['done'])
const t = useTable()
const near = computed(() => nearestLab(t.data.labs))
const due = (l) => (l.deadlines.find((d) => !d.groups?.length) || l.deadlines[0])?.at
function pick(n) {
  t.set({ lab: n })
  emit('done')
}
</script>

<template>
  <div>
    <p class="sl-say">{{ t.autoLab ? AUTO : `Вид каже „ця лаба“ — зараз це лаба ${t.state.lab}. Клік — обрати іншу` }}</p>
    <button type="button" class="sl-row" :class="{ on: t.autoLab }" title="Вид сам переходитиме на лабу з найближчим дедлайном" @click="pick(0)">
      <span>Найближча</span><span class="sl-near">сама, за дедлайном · зараз лаба {{ near }}</span></button>
    <button v-for="l in t.data.labs" :key="l.n" type="button" class="sl-row" :class="{ on: !t.autoLab && l.n === t.state.lab }" @click="pick(l.n)">
      <span>Лаба {{ l.n }}</span><span v-if="l.n === near" class="sl-near" title="Найближча за дедлайном">найближча</span>
      <template v-if="due(l)"><span class="sl-due">дедлайн</span><DateChip :at="due(l)" /></template>
    </button>
  </div>
</template>

<style scoped>
.sl-say { margin: 0 0 .4rem; padding: 0 .45rem; color: var(--bs-secondary-color); font-size: .78rem; line-height: 1.35; }
.sl-row { display: flex; align-items: center; gap: .4rem; width: 100%; padding: .25rem .45rem; border: 0; border-radius: .3rem; background: none; color: inherit; text-align: start; }
.sl-row:hover { background: var(--bs-tertiary-bg); }
.sl-row.on { background: color-mix(in srgb, var(--bs-primary) 12%, transparent); font-weight: 600; }
.sl-near { color: var(--bs-secondary-color); font-size: .7rem; font-weight: 400; }
.sl-due { margin-left: auto; color: var(--bs-secondary-color); font-size: .75rem; font-weight: 400; }
</style>
