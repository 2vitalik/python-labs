<script setup>
import { computed } from 'vue'

import { vHint } from '@core/hint.js'
import { fmtWhen } from '@core/labs.js'
import { vocab } from '../catalog.js'
import { bandOf, needFor, wordOf } from '../defensePlan.js'
import { allOf, goldOf, gradeText, paceOf, woodOf } from '../grade.js'

// what the deadlines want of the plan (T423, the page «Бали» #pace): by the deadline of lab k the description is in pace
// for its band's floor — k/4 of the floor's ☘️. A passed deadline shows what was claimed by it — a number, not a verdict:
// misses are not shown yet (Vitalik, 2026-11-29); the next one — the wallet now and what it lacks; under the mouse — where
// such a pace leads (grading T394, T398)
const props = defineProps({ coins: Object, plan: String })
const PARTS = { 4: ['¼', '½', '¾', 'усе'] }
const fmt = (n) => String(+n.toFixed(1)).replace('.', ',')
const rows = computed(() => {
  const labs = vocab.value.grade.labs, mine = allOf(props.coins), now = woodOf(mine), gold = goldOf(mine)
  const ahead = props.coins.trail.find((r) => !r.past)?.lab
  return props.coins.trail.map((r) => {
    const need = needFor(props.plan, r.lab), part = PARTS[labs]?.[r.lab - 1] || `${r.lab}/${labs}`
    const row = { ...r, need, part, tip: `${part} від ${fmt(needFor(props.plan, labs))} ☘️ — нижньої межі «${wordOf(props.plan)}» (${bandOf(props.plan)[0]})` }
    if (r.past) return { ...row, had: r.wood || 0, ok: (r.wood || 0) >= need, pace: r.wood ? `такий темп вів на ${gradeText(paceOf(r.wood, r.gold, r.lab))}` : '' }
    if (r.lab !== ahead) return row
    return { ...row, ahead: true, had: now, ok: now >= need, pace: now ? `такий темп веде на ${gradeText(paceOf(now, gold, r.lab))}` : '' }
  })
})
</script>

<template>
  <table class="dl">
    <thead><tr><th>дедлайн</th><th>треба ☘️</th><th>є ☘️</th></tr></thead>
    <tbody>
      <tr v-for="r in rows" :key="r.lab" :class="{ ahead: r.ahead, later: !r.past && !r.ahead }">
        <td>{{ r.lab }}<span v-if="r.due" class="when"> · {{ fmtWhen(r.due, true) }}</span></td>
        <td><span v-hint="r.tip" class="more" tabindex="0">{{ r.part }} · {{ r.need }}</span></td>
        <td>
          <template v-if="r.had !== undefined">
            <span v-hint="r.pace || null" :class="{ more: r.pace }" :tabindex="r.pace ? 0 : undefined"><span v-if="r.ahead" class="now">зараз </span><span v-else class="now">було </span>{{ fmt(r.had) }}</span>
            <span v-if="r.ok" class="ok"> ✓</span><span v-else-if="r.ahead" class="lack"> · ще {{ fmt(r.need - r.had) }}</span>
          </template>
        </td>
      </tr>
    </tbody>
  </table>
</template>

<style scoped>
.dl { width: 100%; font-size: .8rem; font-variant-numeric: tabular-nums; }
th { padding: 0 0 .15rem .9rem; font-size: .68rem; font-weight: 600; letter-spacing: .03em; color: var(--bs-secondary-color); text-align: end; }
td { padding: .05rem 0 .05rem .9rem; text-align: end; white-space: nowrap; }
th:first-child, td:first-child { padding-left: 0; text-align: start; }
tbody tr + tr td { border-top: 1px dotted var(--bs-border-color); }
.when, .now, .later td { color: var(--bs-secondary-color); }
.ahead td { font-weight: 600; }
.ahead .when, .now { font-weight: 400; }
.ok { color: var(--bs-success-text-emphasis); font-weight: 700; }
.lack { color: var(--bs-warning-text-emphasis); font-weight: 600; }
.more { cursor: help; text-decoration: underline dotted; text-underline-offset: 3px; }
</style>
