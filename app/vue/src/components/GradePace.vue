<script setup>
import { computed } from 'vue'

import { vHint } from '@core/hint.js'
import { fmtWhen } from '@core/labs.js'
import { vocab } from '../catalog.js'
import { allOf, goldOf, gradeText, nextMark, paceOf, woodOf } from '../grade.js'

// a wallet by the labs' deadlines (grading T394, T398): what was claimed when each one passed and the grade that pace
// leads to — by the deadline of lab k a wallet in pace for a grade holds k/4 of its coins. The row of the deadline ahead
// is the wallet now; under the mouse its pace says what the next five points lack by that deadline. A pace, not a grade:
// the grade is all the coins together at the end of the term
const props = defineProps({ coins: Object })
const PARTS = { 4: ['¼', '½', '¾', 'усе'] }
const fmt = (n) => String(+n.toFixed(1)).replace('.', ',')
const rows = computed(() => {
  const labs = vocab.value.grade.labs, mine = allOf(props.coins), now = woodOf(mine), gold = goldOf(mine)
  const ahead = props.coins.trail.find((r) => !r.past)?.lab
  return props.coins.trail.map((r) => {
    const part = r.lab / labs, row = { ...r, part: PARTS[labs]?.[r.lab - 1] || `${r.lab}/${labs}` }
    const share = row.part === 'усе' ? 'весь семестр' : `${row.part} семестру`
    if (r.past && !r.wood) return { ...row, had: '—', none: 'монеток ще не було' }  // the cards came to the site late — not a pace of nothing
    if (r.past) return { ...row, had: fmt(r.wood), pace: gradeText(paceOf(r.wood, r.gold, r.lab)), hint: `${fmt(r.wood)} 🌱 на ${share}` }
    if (r.lab !== ahead) return row
    const next = nextMark(now, part)
    return { ...row, ahead: true, had: fmt(now), pace: gradeText(paceOf(now, gold, r.lab)),
             hint: `${fmt(now)} 🌱 на ${share}` + (next ? `\nдо темпу на ${next.mark} ще ${next.lack} 🌱` : '') }
  })
})
</script>

<template>
  <div class="pace">
    <table>
      <thead><tr>
        <th>дедлайн</th>
        <th v-hint="'Яку частку монеток семестру має гаманець «у темпі» на цей дедлайн'">частка</th>
        <th v-hint="'Заявлено на момент дедлайну; у рядку найближчого дедлайну — зараз'">зібрано 🌱</th>
        <th v-hint="'До якої оцінки веде такий темп: стільки ж монеток за кожну наступну лабу'">темп</th>
      </tr></thead>
      <tbody>
        <tr v-for="r in rows" :key="r.lab" :class="{ ahead: r.ahead, later: !r.past && !r.ahead }">
          <td>{{ r.lab }}<span v-if="r.due" class="when"> · {{ fmtWhen(r.due, true) }}</span></td>
          <td>{{ r.part }}</td>
          <td><span v-if="r.ahead" class="now">зараз </span>{{ r.had }}</td>
          <td><span v-if="r.pace" v-hint="r.hint" class="more" tabindex="0">на {{ r.pace }}</span><span v-else-if="r.none" class="none">{{ r.none }}</span></td>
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
.when, .now, .none, .later td { color: var(--bs-secondary-color); }
.none { font-size: .72rem; }
.ahead td { font-weight: 600; }
.ahead .when, .now { font-weight: 400; }
.more { cursor: help; border-bottom: 1px dotted var(--bs-secondary-color); }
.note { max-width: 19rem; margin-top: .3rem; font-size: .68rem; line-height: 1.3; color: var(--bs-secondary-color); }
</style>
