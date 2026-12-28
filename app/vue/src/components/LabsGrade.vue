<script setup>
import { computed, onMounted, ref } from 'vue'

import { fmtWhen } from '@core/labs.js'
import { getLabsGrade } from '../api.js'
import { rowsOf, stuckOf, waysOf } from '../labsGrade.js'

// the grade for the labs, preliminary (T545): the number of the teacher's table and the rows it is counted by; no defense
// yet — what one would give. `shown` — there is a grade: the coins' own guide steps aside. Its owner's and the teacher's
const props = defineProps({ nick: String })
const emit = defineEmits(['shown'])
const g = ref(null)
const rows = computed(() => rowsOf(g.value))
const ways = computed(() => waysOf(g.value))
const stuck = computed(() => stuckOf(g.value))
onMounted(async () => {
  try {
    g.value = await getLabsGrade(props.nick)
  } catch { /* the page keeps the coins' guide */ }
  emit('shown', !!g.value)
})
</script>

<template>
  <div v-if="g" class="group-box labs-grade">
    <div class="group-cap">Оцінка за лаби — попередня<span class="when">пораховано {{ fmtWhen(g.at) }}</span></div>
    <div class="rows">
      <div v-for="r in rows" :key="r.name" class="row-line"><span>{{ r.icon }} <b>{{ r.name }}</b> <small>{{ r.say }}</small></span><span class="val">{{ r.value }}</span></div>
      <div class="row-line total"><b>Оцінка за лаби</b><span class="num">{{ g.grade }}</span></div>
    </div>
    <div v-if="ways.length" class="ways">
      <div v-for="w in ways" :key="w.say" class="row-line"><span>{{ w.say }}</span><b class="val">{{ w.grade }}</b></div>
      <small v-if="g.held">Захист уже є — викладач ще перерахує оцінку</small>
    </div>
    <p v-if="stuck">Асинхронний захист цього числа не підніме: його тримають монетки, а не стеля.</p>
    <p v-if="g.say" class="say"><b>Від викладача:</b> {{ g.say }}</p>
    <p>У заліковку лектор ставить середнє між оцінкою за лаби й тестами. Тести й підсумок називає лектор — тут лише лаби.</p>
    <p>Оцінка попередня. Бачиш помилку — напиши викладачеві в Telegram.</p>
  </div>
</template>

<style scoped>
.labs-grade { max-width: 40rem; padding: .45rem .75rem .6rem; border: 2px solid var(--bs-primary-border-subtle); font-size: .9rem; }
.when { margin-left: auto; font-weight: 400; letter-spacing: 0; text-transform: none; }
.row-line { display: flex; align-items: baseline; justify-content: space-between; gap: .8rem; padding: .2rem 0; }
.rows .row-line + .row-line { border-top: 1px dotted var(--bs-border-color); }
.labs-grade small, .labs-grade p { color: var(--bs-secondary-color); }
.val, .num { flex: none; font-variant-numeric: tabular-nums; }
.total { align-items: center; }
.num { min-width: 3.4rem; padding: .05rem .5rem; border-radius: .5rem; background: var(--bs-primary); color: var(--bs-body-bg); font-size: 1.9rem; font-weight: 700; line-height: 1.15; text-align: center; }
.ways { margin-top: .4rem; padding: .25rem .6rem; border-left: 3px solid var(--bs-primary); background: var(--bs-tertiary-bg); }
.labs-grade p { margin: .4rem 0 0; font-size: .8rem; }
.labs-grade .say { color: inherit; font-size: .9rem; white-space: pre-line; }
</style>
