<script setup>
import { computed } from 'vue'

import { plural } from '@core/plural.js'
import { COIN_NAMES, COIN_ORDER, COINS, vocab } from '../catalog.js'
import { useEd } from '../ed.js'
import { vHint } from '@core/hint.js'
import { allOf, goldOf, gradeOf, gradeText, nextWords, woodOf } from '../grade.js'
import GradeNext from './GradeNext.vue'
import GradePace from './GradePace.vue'

// a game in numbers (T284 §4). On top, side by side — one under another on a phone (T415): the wallet — a line per kind
// of coin, claimed and accepted, their sum in ☘️ under them — and the pace by the labs' deadlines, a framed block each.
// Under them what is described — a tile each, the number over its word — and the slot: the editor's controls.
// The grade the coins give, its small print and the pace (grading T394, T398) show to whom the API hands
// the scale. «Заявлено» is everything the game claims, the cards asked for too — a claim waits for the teacher's word
// either way; their line under the sums says how much of it is asked for (T386, T398).
// A tile per section that is shown (T319)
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
const mine = computed(() => allOf(props.coins))
const rows = computed(() => COIN_ORDER.filter((c) => mine.value[c] || props.coins?.accepted?.[c]))
const sum = computed(() => ({ claimed: woodOf(mine.value), accepted: woodOf(props.coins?.accepted), asked: woodOf(props.coins?.asked) }))
// the grade is the owner's business and the teacher's: on a fellow student's page a reader sees the wallet alone (T407)
const own = computed(() => ed.editable || ed.judge)
const grade = computed(() => (own.value
  ? { claimed: gradeOf(sum.value.claimed, goldOf(mine.value)), accepted: gradeOf(sum.value.accepted, goldOf(props.coins?.accepted)) }
  : { claimed: null, accepted: null }))
const next = computed(() => nextWords(sum.value.claimed, goldOf(mine.value)))
const fmt = (n) => (n ? String(+n.toFixed(1)).replace('.', ',') : '—')
</script>

<template>
  <div class="totals">
    <div v-if="rows.length || sum.asked" class="money">
    <div class="group-box">
    <div class="group-cap">Гаманець</div>
    <table class="wallet">
      <thead><tr><th>монетки</th><th title="усе, що гра заявляє, разом із картками за запитом; картка рахується не більше разів, ніж дозволяє">заявлено</th><th title="після перевірки викладачем">зараховано</th></tr></thead>
      <tbody>
        <tr v-for="c in rows" :key="c"><td>{{ COINS[c] }} {{ COIN_NAMES[c] }}</td><td>{{ fmt(mine[c]) }}</td><td class="ok">{{ fmt(coins.accepted?.[c]) }}</td></tr>
      </tbody>
      <tfoot>
        <tr title="кожна наступна монетка вдвічі дорожча: 🌳 = 2 ☘️, 🥉 = 4, 🥈 = 8, 🥇 = 16, 👑 = 32"><td>разом у ☘️</td><td>{{ fmt(sum.claimed) }}</td><td class="ok">{{ fmt(sum.accepted) }}</td></tr>
        <tr v-if="sum.asked" class="asked">
          <td v-hint="'Картки поза основою каталогу: студент пояснює реченням, що саме в грі це робить. Рахуються як заявлені; зарахує викладач — запит або картку всім'" colspan="3">з них за запитом · {{ fmt(sum.asked) }} ☘️ — чекає викладача</td>
        </tr>
        <tr v-if="grade.claimed !== null" class="grade">
          <td v-hint="'Стільки вже дають заявлені монетки за шкалою зі сторінки «Бали», якщо все підтвердиться. Далі лише росте'">оцінка зараз<span v-if="vocab.grade.draft" class="draft"> · бачиш лише ти</span></td>
          <td><span v-hint="next" class="more" :tabindex="next ? 0 : undefined">{{ gradeText(grade.claimed) }}</span></td><td class="ok">{{ gradeText(grade.accepted) }}</td>
        </tr>
      </tfoot>
    </table>
    <GradeNext v-if="grade.claimed !== null" :coins />
    </div>
    <div v-if="grade.claimed !== null && coins.trail?.length" class="group-box">
      <div class="group-cap">Темп за дедлайнами</div>
      <GradePace :coins />
    </div>
    </div>
    <div class="tiles">
      <button v-for="t in tiles" :key="t.k" type="button" class="tile" :title="t.k === 'cards' ? 'усе заявлене — деревом' : 'до секції'" @click="$emit('go', t.k)"><b>{{ t.n }}</b><span>{{ t.word }}</span></button>
    </div>
    <slot />
  </div>
</template>

<style scoped>
.totals { display: flex; flex-direction: column; gap: .6rem; }
/* the two blocks are of one height and as wide as their tables ask; a phone's width takes one a row */
.money { display: flex; flex-wrap: wrap; gap: .6rem; margin-bottom: .15rem; }
.money > .group-box { flex: 0 1 21rem; min-width: min(17rem, 100%); }
.tiles { display: flex; flex-wrap: wrap; gap: .4rem; }
.tile { display: flex; flex-direction: column; align-items: center; min-width: 4.6rem; padding: .3rem .6rem .35rem; border: 1px solid var(--bs-border-color); border-radius: .5rem;
        background: none; color: inherit; line-height: 1.15; }
.tile:hover { border-color: var(--bs-secondary-color); background: var(--bs-tertiary-bg); }
.tile b { font-size: 1.35rem; font-weight: 600; font-variant-numeric: tabular-nums; }
.tile span { font-size: .72rem; color: var(--bs-secondary-color); }
.wallet { width: 100%; font-size: .8rem; font-variant-numeric: tabular-nums; }
.wallet th { padding: 0 0 .15rem .9rem; font-size: .68rem; font-weight: 600; letter-spacing: .03em; color: var(--bs-secondary-color); text-align: end; }
.wallet th:first-child, .wallet td:first-child { padding-left: 0; text-align: start; }
.wallet td { padding: .05rem 0 .05rem .9rem; text-align: end; }
.wallet tbody tr + tr td { border-top: 1px dotted var(--bs-border-color); }
.wallet tfoot td { border-top: 1px solid var(--bs-border-color); font-weight: 600; }
.wallet .ok { color: var(--bs-success-text-emphasis); }
.wallet .grade td { border-top: 0; font-weight: 400; color: var(--bs-secondary-color); }
.wallet .grade .ok { color: var(--bs-success-text-emphasis); font-weight: 600; }
.wallet .asked td { border-top: 0; font-weight: 400; font-size: .72rem; color: var(--bs-secondary-color); text-align: start; }
.wallet .grade td { border-top: 1px dotted var(--bs-border-color); }
.wallet .more { cursor: help; border-bottom: 1px dotted var(--bs-secondary-color); font-weight: 600; color: var(--bs-body-color); }
.draft { font-size: .68rem; }
</style>
