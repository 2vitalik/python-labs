<script setup>
import { computed, ref } from 'vue'

import { plural } from '@core/plural.js'
import { vocab } from '../catalog.js'
import { capOf, capped, needFor, usePlan } from '../defensePlan.js'
import { useEd } from '../ed.js'
import { allOf, goldOf, gradeOf, woodOf } from '../grade.js'
import GameGrade from './GameGrade.vue'
import GradeBox from './GradeBox.vue'
import GradeNotice from './GradeNotice.vue'
import LabsGrade from './LabsGrade.vue'
import PlanBox from './PlanBox.vue'
import WalletBox from './WalletBox.vue'

// a game in numbers (T284 §4, T423, T425). First the grade after a defense, once there is one (T441): the owner's and the
// teacher's. Then, the width of the page: the plan of defense — what each one wants by the deadlines, red until the
// owner picks or a defense gives a grade. Under it side by side, each as tall as itself — one under another on a phone: the
// wallet and the grade the coins give under the plan's ceiling; under both the grade's small print. The grade is the
// owner's business and the teacher's, shown to whom the API hands the scale (GRADE_SCALE); a fellow student reads none of
// it, the wallet neither (T409 Q4 «b»). The grade for the labs, once counted (T545), takes the coins' grade and the small
// print away: one number on the page. Under them what is described — a tile each — and the slot: the editor's controls
const props = defineProps({ counts: Object, coins: Object })
const ed = useEd()
defineEmits(['go'])  // a tile is the way to its section; «картки» — to everything claimed as a tree
const WORDS = {
  entities: ['сутність', 'сутності', 'сутностей'], windows: ['вікно', 'вікна', 'вікон'], rules: ['правило', 'правила', 'правил'],
  levels: ['рівень', 'рівні', 'рівнів'], cards: ['картка', 'картки', 'карток'],
}
const FEATURES = ['levels', 'cards']  // the tiles that are features of their own name
const tiles = computed(() => Object.keys(WORDS).filter((k) => !FEATURES.includes(k) || ed.has(k))
  .map((k) => ({ k, n: props.counts[k] || 0, word: plural(props.counts[k] || 0, ...WORDS[k]) })))
const own = computed(() => ed.editable || ed.judge)
const graded = computed(() => own.value && vocab.value.grade?.scale?.length > 0)
const { plan, pick, saving } = usePlan(ed)
const chosen = computed(() => ed.game?.defense || '')
const defended = ref(false)  // a grade after a defense came (GameGrade, T441): the plan no longer asks in red
const asks = computed(() => own.value && !!ed.nick && !ed.sandbox)  // the grades of a student: a request each
const labs = ref(null)  // null — not known yet: nothing to show and take away
const guide = computed(() => graded.value && (!asks.value || labs.value === false))
const mine = computed(() => allOf(props.coins))
// a base game's sample keeps its wallet — what a classic game is worth; a fellow's game comes with an empty one (T423)
const wallet = computed(() => own.value || Object.keys(mine.value).length > 0)
const g = computed(() => {
  const claimed = gradeOf(woodOf(mine.value), goldOf(mine.value)), accepted = gradeOf(woodOf(props.coins?.accepted), goldOf(props.coins?.accepted))
  return { claimed, accepted, cap: capOf(plan.value), cut: { claimed: capped(claimed, plan.value), accepted: capped(accepted, plan.value) } }
})
// what the coins alone give, whole — as the teacher's table counts it (tableEst.js `bare`); null — an empty wallet or no scale
const bare = computed(() => (g.value.claimed === null || !woodOf(mine.value) ? null : Math.floor(g.value.claimed + 1e-9)))
// the picked plan's next deadline on the grade's strip (T427): its ☘️ against the game's
const next = computed(() => (props.coins?.trail || []).find((r) => !r.past))
const due = computed(() => (plan.value && next.value ? { lab: next.value.lab, need: needFor(plan.value, next.value.lab), have: +woodOf(mine.value).toFixed(1) } : null))
</script>

<template>
  <div class="totals">
    <GameGrade v-if="asks" :nick="ed.nick" :mine="ed.editable && !ed.teacher" @graded="(v) => (defended = v)" />
    <LabsGrade v-if="asks" :nick="ed.nick" :coins="bare" @shown="(v) => (labs = v)" />
    <template v-if="wallet">
      <PlanBox v-if="graded" :coins :plan :chosen :saving :mine="ed.editable && !ed.teacher && !ed.sandbox" :teacher="ed.judge" :defended :counted="!!labs" @pick="pick" />
      <div class="money">
        <WalletBox :coins />
        <GradeBox v-if="guide" :g :plan :chosen :due :wood="woodOf(mine)" :gold="goldOf(mine)" :defended />
      </div>
      <GradeNotice v-if="guide" />
    </template>
    <div class="tiles">
      <button v-for="t in tiles" :key="t.k" type="button" class="tile" :title="t.k === 'cards' ? 'усе заявлене — деревом' : 'до секції'" @click="$emit('go', t.k)"><b>{{ t.n }}</b><span>{{ t.word }}</span></button>
    </div>
    <slot />
  </div>
</template>

<style scoped>
.totals { display: flex; flex-direction: column; gap: .6rem; }
/* the two blocks share a row, each as tall as itself (T425: no empty middle); a phone's width takes one a row */
.money { display: flex; flex-wrap: wrap; align-items: flex-start; gap: .6rem; }
.money > * { flex: 1 1 21rem; min-width: min(17rem, 100%); max-width: 30rem; }
.tiles { display: flex; flex-wrap: wrap; gap: .4rem; }
.tile { display: flex; flex-direction: column; align-items: center; min-width: 4.6rem; padding: .3rem .6rem .35rem; border: 1px solid var(--bs-border-color); border-radius: .5rem;
        background: none; color: inherit; line-height: 1.15; }
.tile:hover { border-color: var(--bs-secondary-color); background: var(--bs-tertiary-bg); }
.tile b { font-size: 1.35rem; font-weight: 600; font-variant-numeric: tabular-nums; }
.tile span { font-size: .72rem; color: var(--bs-secondary-color); }
</style>
