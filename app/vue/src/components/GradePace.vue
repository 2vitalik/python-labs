<script setup>
import { computed } from 'vue'

import { fmtWhen } from '@core/labs.js'
import { vocab } from '../catalog.js'
import { goldOf, gradeText, paceOf, steps, woodFor, woodOf } from '../grade.js'

// a wallet by the labs' deadlines (grading T394): what was claimed when each one passed and the grade that pace leads to —
// by the deadline of lab k a wallet in pace for a grade holds k/4 of its coins. The row of the deadline ahead says what the
// nearest step still lacks. A pace, not a grade: the grade is all the coins together at the end of the term
const props = defineProps({ coins: Object })
const PARTS = { 4: ['¼', '½', '¾', 'усе'] }
const fmt = (n) => String(+n.toFixed(1)).replace('.', ',')
const rows = computed(() => {
  const labs = vocab.value.grade.labs, now = woodOf(props.coins.claimed)
  const ahead = props.coins.trail.find((r) => !r.past)?.lab
  return props.coins.trail.map((r) => {
    const part = r.lab / labs, row = { ...r, part: PARTS[labs]?.[r.lab - 1] || `${r.lab}/${labs}` }
    if (r.past) return { ...row, had: fmt(r.wood), pace: gradeText(paceOf(r.wood, r.gold, r.lab)) }
    if (r.lab !== ahead) return row
    const step = steps().find((g) => woodFor(g) * part > now)  // the nearest step this deadline's share does not reach yet
    const lead = gradeText(paceOf(now, goldOf(props.coins.claimed), r.lab))
    return { ...row, ahead: true, had: fmt(now), lead, step, need: step && fmt(woodFor(step) * part), lack: step && fmt(Math.ceil(woodFor(step) * part - now)) }
  })
})
</script>

<template>
  <div class="pace">
    <table>
      <thead><tr>
        <th>дедлайн</th>
        <th title="яку частку монеток семестру має гаманець «у темпі» на цей дедлайн">частка</th>
        <th title="заявлено на момент дедлайну; у рядку наступного дедлайну — зараз">було 🌱</th>
        <th title="до якої оцінки веде такий темп: стільки ж монеток за кожну наступну лабу">темп</th>
      </tr></thead>
      <tbody>
        <tr v-for="r in rows" :key="r.lab" :class="{ ahead: r.ahead, later: !r.past && !r.ahead }">
          <td>{{ r.lab }}<span v-if="r.due" class="when"> · {{ fmtWhen(r.due, true) }}</span></td>
          <td>{{ r.part }}</td>
          <td>{{ r.had }}</td>
          <td v-if="r.past" :title="`${r.had} 🌱 на ${r.part === 'усе' ? 'весь семестр' : r.part + ' семестру'}`">на {{ r.pace }}</td>
          <td v-else-if="r.ahead" :title="r.step ? `до цього дедлайну на ${r.step} треба ${r.need} 🌱; зараз темп — на ${r.lead}` : ''">
            {{ r.step ? `на ${r.step} ще ${r.lack} 🌱` : `на ${steps().at(-1)} ✓` }}</td>
          <td v-else />
        </tr>
      </tbody>
    </table>
    <div class="note">Темп — не оцінка: куди веде вже заявлене, якщо далі так само. Оцінка — за всі монетки разом наприкінці.</div>
  </div>
</template>

<style scoped>
.pace { margin-top: .45rem; padding-top: .35rem; border-top: 1px solid var(--bs-border-color); font-size: .8rem; font-variant-numeric: tabular-nums; }
table { width: 100%; }
th { padding: 0 0 .15rem .9rem; font-size: .68rem; font-weight: 600; letter-spacing: .03em; color: var(--bs-secondary-color); text-align: end; }
td { padding: .05rem 0 .05rem .9rem; text-align: end; white-space: nowrap; }
th:first-child, td:first-child { padding-left: 0; text-align: start; }
tbody tr + tr td { border-top: 1px dotted var(--bs-border-color); }
.when, .later td { color: var(--bs-secondary-color); }
.ahead td { font-weight: 600; }
.ahead .when { font-weight: 400; }
.note { max-width: 19rem; margin-top: .3rem; font-size: .68rem; line-height: 1.3; color: var(--bs-secondary-color); }
</style>
