<script setup>
import { computed } from 'vue'

import { plural } from '@core/plural.js'
import { vocab } from '../catalog.js'
import { capOf, capped, usePlan } from '../defensePlan.js'
import { useEd } from '../ed.js'
import { allOf, goldOf, gradeOf, woodOf } from '../grade.js'
import GradeBox from './GradeBox.vue'
import GradeNotice from './GradeNotice.vue'
import WalletBox from './WalletBox.vue'

// a game in numbers (T284 §4, T423). On top, side by side and of one height — one under another on a phone: the wallet and
// the grade the coins give with the way the student means to defend, its ceiling and what the deadlines want; under both
// the grade's small print. The grade is the owner's business and the teacher's, shown to whom the API hands the scale
// (GRADE_SCALE); a fellow student reads none of it, the wallet neither (T409 Q4 «b»). Under them what is described — a tile each, the number
// over its word — and the slot: the editor's controls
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
const mine = computed(() => allOf(props.coins))
// a base game's sample keeps its wallet — what a classic game is worth; a fellow's game comes with an empty one (T423)
const wallet = computed(() => own.value || Object.keys(mine.value).length > 0)
const g = computed(() => {
  const claimed = gradeOf(woodOf(mine.value), goldOf(mine.value)), accepted = gradeOf(woodOf(props.coins?.accepted), goldOf(props.coins?.accepted))
  return { claimed, accepted, cap: capOf(plan.value), cut: { claimed: capped(claimed, plan.value), accepted: capped(accepted, plan.value) } }
})
</script>

<template>
  <div class="totals">
    <template v-if="wallet">
      <div class="money">
        <WalletBox :coins />
        <GradeBox v-if="graded" :coins :plan :saving :g :wood="woodOf(mine)" :gold="goldOf(mine)" :mine="ed.editable && !ed.teacher" @pick="pick" />
      </div>
      <GradeNotice v-if="graded" :grade="g.cut.claimed" />
    </template>
    <div class="tiles">
      <button v-for="t in tiles" :key="t.k" type="button" class="tile" :title="t.k === 'cards' ? 'усе заявлене — деревом' : 'до секції'" @click="$emit('go', t.k)"><b>{{ t.n }}</b><span>{{ t.word }}</span></button>
    </div>
    <slot />
  </div>
</template>

<style scoped>
.totals { display: flex; flex-direction: column; gap: .6rem; }
/* the two blocks share the row and its height; a phone's width takes one a row */
.money { display: flex; flex-wrap: wrap; gap: .6rem; }
.money > * { flex: 1 1 21rem; min-width: min(17rem, 100%); max-width: 30rem; }
.tiles { display: flex; flex-wrap: wrap; gap: .4rem; }
.tile { display: flex; flex-direction: column; align-items: center; min-width: 4.6rem; padding: .3rem .6rem .35rem; border: 1px solid var(--bs-border-color); border-radius: .5rem;
        background: none; color: inherit; line-height: 1.15; }
.tile:hover { border-color: var(--bs-secondary-color); background: var(--bs-tertiary-bg); }
.tile b { font-size: 1.35rem; font-weight: 600; font-variant-numeric: tabular-nums; }
.tile span { font-size: .72rem; color: var(--bs-secondary-color); }
</style>
